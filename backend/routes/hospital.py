
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from math import radians, sin, cos, sqrt, atan2
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from datetime import datetime
from zoneinfo import ZoneInfo
from threading import Lock
import json
import heapq
import time
import re

router = APIRouter(
    prefix="/api/hospitals",
    tags=["Hospital Finder"]
)

# =========================================
# REQUEST MODELS
# =========================================

class HospitalAddressRequest(BaseModel):
    address: str
    radius_km: int = Field(default=5, ge=1, le=50)


class HospitalRequest(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    radius_km: int = Field(default=5, ge=1, le=50)


class SpecialistSearchRequest(BaseModel):
    address: str
    specialty: str
    radius_km: int = Field(default=5, ge=1, le=50)


class SpecialistLocationRequest(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    specialty: str
    radius_km: int = Field(default=5, ge=1, le=50)


# =========================================
# SPECIALIST CATEGORIES
# =========================================

SPECIALTIES = {
    "gynecologist": {
        "label": "Gynecologist / Obstetrician",
        "terms": [
            "gynaecology", "gynecology", "obstetrics",
            "obstetric", "gynecologist", "gynaecologist"
        ]
    },
    "dentist": {
        "label": "Dentist",
        "terms": ["dentist", "dental"]
    },
    "cardiologist": {
        "label": "Cardiologist",
        "terms": ["cardiology", "cardiologist"]
    },
    "dermatologist": {
        "label": "Dermatologist",
        "terms": ["dermatology", "dermatologist"]
    },
    "neurologist": {
        "label": "Neurologist",
        "terms": ["neurology", "neurologist"]
    },
    "orthopedic": {
        "label": "Orthopedic",
        "terms": [
            "orthopaedics", "orthopedics",
            "orthopedic", "orthopaedic"
        ]
    },
    "pediatrician": {
        "label": "Pediatrician",
        "terms": [
            "paediatrics", "pediatrics",
            "pediatric", "paediatric"
        ]
    },
    "ophthalmologist": {
        "label": "Ophthalmologist",
        "terms": ["ophthalmology", "ophthalmologist"]
    },
    "ent": {
        "label": "ENT Specialist",
        "terms": [
            "otolaryngology",
            "otorhinolaryngology",
            "ent"
        ]
    },
    "general_physician": {
        "label": "General Physician",
        "terms": [
            "general practice",
            "general physician",
            "primary care"
        ]
    }
}


# =========================================
# GEOCODING - INDIA
# =========================================

geocode_cache = {}
last_geocode_request = 0
geocode_lock = Lock()


def geocode_address(address):

    global last_geocode_request

    address = address.strip()

    if len(address) < 3:
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid Indian location."
        )

    key = address.lower()

    if key in geocode_cache:
        return geocode_cache[key]

    search_address = address

    if "india" not in address.lower():
        search_address = f"{address}, India"

    with geocode_lock:

        wait_time = 1 - (time.time() - last_geocode_request)

        if wait_time > 0:
            time.sleep(wait_time)

        last_geocode_request = time.time()

        url = "https://nominatim.openstreetmap.org/search"

        params = urlencode({
            "q": search_address,
            "format": "jsonv2",
            "limit": 5,
            "countrycodes": "in",
            "addressdetails": 1
        })

        request = Request(
            f"{url}?{params}",
            headers={
                "User-Agent": "MedAssistAI/2.0 (Healthcare Assistance Project)",
                "Accept": "application/json"
            }
        )

        try:

            with urlopen(request, timeout=30) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

        except Exception as e:

            print("GEOCODING ERROR:", repr(e))

            raise HTTPException(
                status_code=503,
                detail="Location service is temporarily unavailable. Please try again."
            )

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Location not found in India. Try entering the area, city or PIN code."
        )

    result_data = None

    for item in data:

        country_code = (
            item.get("address", {}).get("country_code", "")
        ).lower()

        if country_code == "in":
            result_data = item
            break

    if result_data is None:
        raise HTTPException(
            status_code=404,
            detail="Could not identify this as an Indian location."
        )

    result = {
        "latitude": float(result_data["lat"]),
        "longitude": float(result_data["lon"]),
        "display_name": result_data["display_name"]
    }

    geocode_cache[key] = result

    return result


# =========================================
# HAVERSINE DISTANCE
# =========================================

def calculate_distance(lat1, lon1, lat2, lon2):

    earth_radius = 6371

    lat1, lon1, lat2, lon2 = map(
        radians,
        [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a)
    )

    return round(earth_radius * c, 2)


# =========================================
# OVERPASS API - IMPROVED FALLBACK
# =========================================

OVERPASS_SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter"
]


def get_overpass_data(query):

    last_error = None

    for server in OVERPASS_SERVERS:

        try:

            request_data = urlencode({
                "data": query
            }).encode("utf-8")

            request = Request(
                server,
                data=request_data,
                headers={
                    "User-Agent": "MedAssistAI/2.0 (Healthcare Finder)",
                    "Accept": "application/json",
                    "Content-Type": "application/x-www-form-urlencoded"
                },
                method="POST"
            )

            print("\nOVERPASS REQUEST:", server)

            with urlopen(request, timeout=60) as response:

                status_code = response.status
                content_type = response.headers.get(
                    "Content-Type", ""
                )

                raw_data = response.read().decode(
                    "utf-8",
                    errors="replace"
                )

            print("OVERPASS STATUS:", status_code)
            print("OVERPASS CONTENT TYPE:", content_type)
            print("OVERPASS RESPONSE:", raw_data[:300])

            if not raw_data.strip():
                raise ValueError("Empty response from Overpass server")

            try:
                data = json.loads(raw_data)

            except json.JSONDecodeError:
                raise ValueError(
                    "Server returned non-JSON response: "
                    + raw_data[:200]
                )

            if not isinstance(data, dict):
                raise ValueError("Invalid Overpass response format")

            if "elements" not in data:
                raise ValueError(
                    "Missing elements in Overpass response"
                )

            print(
                "OVERPASS SUCCESS:",
                server,
                "RESULTS:",
                len(data["elements"])
            )

            return data

        except HTTPError as e:

            last_error = e

            try:
                error_body = e.read().decode(
                    "utf-8",
                    errors="replace"
                )[:300]
            except Exception:
                error_body = "No error body"

            print(
                "OVERPASS HTTP ERROR:",
                server,
                "STATUS:",
                e.code,
                "BODY:",
                error_body
            )

        except URLError as e:

            last_error = e

            print(
                "OVERPASS CONNECTION ERROR:",
                server,
                repr(e.reason)
            )

        except Exception as e:

            last_error = e

            print(
                "OVERPASS ERROR:",
                server,
                repr(e)
            )

        time.sleep(1)

    print("ALL OVERPASS SERVERS FAILED:", repr(last_error))

    raise HTTPException(
        status_code=503,
        detail="Healthcare data services are temporarily unavailable. Please try again shortly."
    )


# =========================================
# ADDRESS EXTRACTION
# =========================================

def extract_address(tags):

    full_address = (
        tags.get("addr:full")
        or tags.get("contact:address")
    )

    if full_address:
        return full_address

    address_fields = [
        "addr:housenumber",
        "addr:building",
        "addr:street",
        "addr:place",
        "addr:neighbourhood",
        "addr:suburb",
        "addr:city",
        "addr:district",
        "addr:state",
        "addr:postcode"
    ]

    parts = []

    for field in address_fields:

        value = tags.get(field)

        if value and value not in parts:
            parts.append(value)

    if parts:
        return ", ".join(parts)

    return "Address not available"


# =========================================
# CONTACT EXTRACTION
# =========================================

def extract_phone(tags):

    phone_fields = [
        "phone",
        "contact:phone",
        "mobile",
        "contact:mobile"
    ]

    for field in phone_fields:

        value = tags.get(field)

        if value:
            return value

    return "Not available"


def extract_website(tags):

    website_fields = [
        "website",
        "contact:website",
        "url",
        "contact:url"
    ]

    for field in website_fields:

        value = tags.get(field)

        if value:
            return value

    return "Not available"


def extract_doctor_name(tags):

    doctor_fields = [
        "doctor:name",
        "healthcare:doctor:name",
        "contact:doctor"
    ]

    for field in doctor_fields:

        value = tags.get(field)

        if value:
            return value

    return "Doctor name not listed"


# =========================================
# LOCATION EXTRACTION
# =========================================

def get_coordinates(element):

    if "lat" in element and "lon" in element:

        return (
            float(element["lat"]),
            float(element["lon"])
        )

    if "center" in element:

        return (
            float(element["center"]["lat"]),
            float(element["center"]["lon"])
        )

    return None


# =========================================
# OPENING HOURS
# =========================================

DAY_MAP = {
    "Mo": 0,
    "Tu": 1,
    "We": 2,
    "Th": 3,
    "Fr": 4,
    "Sa": 5,
    "Su": 6
}


def expand_days(day_expression):

    days = set()

    for item in day_expression.split(","):

        item = item.strip()

        if "-" in item:

            parts = item.split("-")

            if len(parts) != 2:
                return None

            start_day, end_day = parts

            if start_day not in DAY_MAP or end_day not in DAY_MAP:
                return None

            current = DAY_MAP[start_day]
            end = DAY_MAP[end_day]

            while True:

                days.add(current)

                if current == end:
                    break

                current = (current + 1) % 7

        else:

            if item not in DAY_MAP:
                return None

            days.add(DAY_MAP[item])

    return days


def get_open_status(opening_hours):

    if not opening_hours:
        return "Hours unavailable"

    hours = opening_hours.strip()

    if hours == "24/7":
        return "Open now"

    try:

        now = datetime.now(
            ZoneInfo("Asia/Kolkata")
        )

        current_day = now.weekday()

        current_time = now.hour * 60 + now.minute

        found_valid_rule = False
        applicable_rule = False

        for section in hours.split(";"):

            section = section.strip()

            if not section:
                continue

            match = re.fullmatch(
                r"((?:Mo|Tu|We|Th|Fr|Sa|Su)"
                r"(?:-(?:Mo|Tu|We|Th|Fr|Sa|Su))?"
                r"(?:,(?:Mo|Tu|We|Th|Fr|Sa|Su)"
                r"(?:-(?:Mo|Tu|We|Th|Fr|Sa|Su))?)*)"
                r"\s+(.+)",
                section
            )

            if not match:
                return "Check schedule"

            days = expand_days(match.group(1))

            if days is None:
                return "Check schedule"

            schedule = match.group(2).strip()

            found_valid_rule = True

            if current_day not in days:
                continue

            applicable_rule = True

            if schedule.lower() == "off":
                continue

            intervals = schedule.split(",")

            for interval in intervals:

                time_match = re.fullmatch(
                    r"\s*(\d{1,2}):(\d{2})-(\d{1,2}):(\d{2})\s*",
                    interval
                )

                if not time_match:
                    return "Check schedule"

                start_hour = int(time_match.group(1))
                start_minute = int(time_match.group(2))
                end_hour = int(time_match.group(3))
                end_minute = int(time_match.group(4))

                if (
                    start_hour > 23
                    or end_hour > 24
                    or start_minute > 59
                    or end_minute > 59
                    or (end_hour == 24 and end_minute != 0)
                ):
                    return "Check schedule"

                start = start_hour * 60 + start_minute
                end = end_hour * 60 + end_minute

                if end <= start:
                    return "Check schedule"

                if start <= current_time < end:
                    return "Open now"

        if not found_valid_rule:
            return "Check schedule"

        if applicable_rule:
            return "Closed now"

        return "Closed now"

    except Exception as e:

        print("OPENING HOURS ERROR:", repr(e))

        return "Check schedule"


# =========================================
# FETCH HOSPITALS
# =========================================

def fetch_nearby_hospitals(
    latitude,
    longitude,
    radius_km=5
):

    radius = radius_km * 1000

    query = f"""
    [out:json][timeout:45];
    (
      nwr["amenity"="hospital"]
        (around:{radius},{latitude},{longitude});

      nwr["healthcare"="hospital"]
        (around:{radius},{latitude},{longitude});
    );
    out center tags;
    """

    data = get_overpass_data(query)

    hospitals = []
    seen = set()

    for element in data.get("elements", []):

        tags = element.get("tags", {})

        name = tags.get(
            "name",
            "Unnamed Hospital"
        )

        coordinates = get_coordinates(element)

        if not coordinates:
            continue

        hospital_lat, hospital_lon = coordinates

        distance = calculate_distance(
            latitude,
            longitude,
            hospital_lat,
            hospital_lon
        )

        if distance > radius_km:
            continue

        unique_key = (
            round(hospital_lat, 6),
            round(hospital_lon, 6),
            name.lower()
        )

        if unique_key in seen:
            continue

        seen.add(unique_key)

        opening_hours = tags.get(
            "opening_hours",
            ""
        )

        hospitals.append({

            "name": name,

            "location": extract_address(tags),

            "latitude": hospital_lat,

            "longitude": hospital_lon,

            "distance_km": distance,

            "phone": extract_phone(tags),

            "website": extract_website(tags),

            "opening_hours": opening_hours or "Not available",

            "open_status": get_open_status(opening_hours)

        })

    return hospitals


# =========================================
# SPECIALIST MATCHING
# =========================================

def matches_specialty(tags, specialty):

    config = SPECIALTIES[specialty]

    terms = config["terms"]

    healthcare = tags.get(
        "healthcare", ""
    ).lower()

    amenity = tags.get(
        "amenity", ""
    ).lower()

    if specialty == "dentist":

        if (
            healthcare == "dentist"
            or amenity == "dentist"
        ):
            return True

    values = [
        tags.get("healthcare:speciality", ""),
        tags.get("healthcare:specialty", ""),
        tags.get("speciality", ""),
        tags.get("specialty", ""),
        tags.get("doctor", "")
    ]

    searchable = " ".join(values).lower()

    return any(
        term in searchable
        for term in terms
    )


# =========================================
# FETCH SPECIALISTS
# =========================================

def fetch_nearby_specialists(
    latitude,
    longitude,
    specialty,
    radius_km=5
):

    radius = radius_km * 1000

    terms = SPECIALTIES[specialty]["terms"]

    pattern = "|".join(
        re.escape(term)
        for term in terms
    )

    query = f"""
    [out:json][timeout:45];
    (
      nwr["healthcare:speciality"~"{pattern}",i]
        (around:{radius},{latitude},{longitude});

      nwr["healthcare:specialty"~"{pattern}",i]
        (around:{radius},{latitude},{longitude});

      nwr["speciality"~"{pattern}",i]
        (around:{radius},{latitude},{longitude});

      nwr["specialty"~"{pattern}",i]
        (around:{radius},{latitude},{longitude});

      nwr["healthcare"="doctor"]
        (around:{radius},{latitude},{longitude});

      nwr["amenity"="doctors"]
        (around:{radius},{latitude},{longitude});

      nwr["healthcare"="dentist"]
        (around:{radius},{latitude},{longitude});

      nwr["amenity"="dentist"]
        (around:{radius},{latitude},{longitude});
    );
    out center tags;
    """

    data = get_overpass_data(query)

    specialists = []
    seen = set()

    for element in data.get("elements", []):

        tags = element.get("tags", {})

        if not matches_specialty(tags, specialty):
            continue

        coordinates = get_coordinates(element)

        if not coordinates:
            continue

        doctor_lat, doctor_lon = coordinates

        distance = calculate_distance(
            latitude,
            longitude,
            doctor_lat,
            doctor_lon
        )

        if distance > radius_km:
            continue

        name = tags.get(
            "name",
            "Clinic name unavailable"
        )

        unique_key = (
            round(doctor_lat, 6),
            round(doctor_lon, 6),
            name.lower()
        )

        if unique_key in seen:
            continue

        seen.add(unique_key)

        healthcare = tags.get(
            "healthcare", ""
        ).lower()

        amenity = tags.get(
            "amenity", ""
        ).lower()

        if (
            healthcare == "dentist"
            or amenity == "dentist"
        ):
            provider_type = "Dental Clinic"

        elif (
            healthcare == "hospital"
            or amenity == "hospital"
        ):
            provider_type = "Hospital"

        elif (
            healthcare == "clinic"
            or amenity == "clinic"
        ):
            provider_type = "Clinic"

        else:
            provider_type = "Doctor / Clinic"

        opening_hours = tags.get(
            "opening_hours",
            ""
        )

        doctor_name = extract_doctor_name(tags)

        specialists.append({

            "doctor_or_clinic_name": name,

            "doctor_name": doctor_name,

            "specialty": SPECIALTIES[specialty]["label"],

            "provider_type": provider_type,

            "location": extract_address(tags),

            "distance_km": distance,

            "phone": extract_phone(tags),

            "website": extract_website(tags),

            "opening_hours": opening_hours or "Not available",

            "open_status": get_open_status(opening_hours),

            "latitude": doctor_lat,

            "longitude": doctor_lon

        })

    return specialists


# =========================================
# MIN HEAP RANKING
# =========================================

def rank_by_distance(results):

    min_heap = []

    for index, item in enumerate(results):

        heapq.heappush(
            min_heap,
            (
                item["distance_km"],
                index,
                item
            )
        )

    ranked = []

    while min_heap:

        distance, index, item = heapq.heappop(min_heap)

        ranked.append(item)

    return ranked


def rank_specialists(
    latitude,
    longitude,
    specialty,
    radius_km=5
):

    specialists = fetch_nearby_specialists(
        latitude,
        longitude,
        specialty,
        radius_km
    )

    return rank_by_distance(specialists)


# =========================================
# SPECIALIST ADDRESS SEARCH
# =========================================

@router.post("/specialists/search")
def find_specialists(request: SpecialistSearchRequest):

    address = request.address.strip()

    specialty = request.specialty.strip().lower()

    if specialty not in SPECIALTIES:
        raise HTTPException(
            status_code=400,
            detail="Invalid specialist category."
        )

    location = geocode_address(address)

    results = rank_specialists(
        location["latitude"],
        location["longitude"],
        specialty,
        request.radius_km
    )

    return {
        "success": True,
        "searched_address": address,
        "matched_address": location["display_name"],
        "search_center": {
            "latitude": location["latitude"],
            "longitude": location["longitude"]
        },
        "specialty": SPECIALTIES[specialty]["label"],
        "search_radius_km": request.radius_km,
        "total_specialists": len(results),
        "specialists": results
    }


# =========================================
# SPECIALIST CURRENT LOCATION SEARCH
# =========================================

@router.post("/specialists/nearest")
def find_specialists_by_coordinates(
    request: SpecialistLocationRequest
):

    specialty = request.specialty.strip().lower()

    if specialty not in SPECIALTIES:
        raise HTTPException(
            status_code=400,
            detail="Invalid specialist category."
        )

    results = rank_specialists(
        request.latitude,
        request.longitude,
        specialty,
        request.radius_km
    )

    return {
        "success": True,
        "matched_address": "Current GPS location",
        "search_center": {
            "latitude": request.latitude,
            "longitude": request.longitude
        },
        "specialty": SPECIALTIES[specialty]["label"],
        "search_radius_km": request.radius_km,
        "total_specialists": len(results),
        "specialists": results
    }


# =========================================
# HOSPITAL ADDRESS SEARCH
# =========================================

@router.post("/search")
def find_hospitals_by_address(
    request: HospitalAddressRequest
):

    address = request.address.strip()

    location = geocode_address(address)

    results = fetch_nearby_hospitals(
        location["latitude"],
        location["longitude"],
        request.radius_km
    )

    ranked = rank_by_distance(results)

    return {
        "success": True,
        "searched_address": address,
        "matched_address": location["display_name"],
        "search_center": {
            "latitude": location["latitude"],
            "longitude": location["longitude"]
        },
        "search_radius_km": request.radius_km,
        "total_hospitals": len(ranked),
        "nearest_hospitals": ranked
    }


# =========================================
# HOSPITAL CURRENT LOCATION SEARCH
# =========================================

@router.post("/nearest")
def find_nearest_hospitals(
    request: HospitalRequest
):

    results = fetch_nearby_hospitals(
        request.latitude,
        request.longitude,
        request.radius_km
    )

    ranked = rank_by_distance(results)

    return {
        "success": True,
        "matched_address": "Current GPS location",
        "search_center": {
            "latitude": request.latitude,
            "longitude": request.longitude
        },
        "search_radius_km": request.radius_km,
        "total_hospitals": len(ranked),
        "nearest_hospitals": ranked
    }
