
"use client";

import { useState } from "react";
import dynamic from "next/dynamic";
import "leaflet/dist/leaflet.css";
import { API_URL } from "../../lib/api";

const HospitalMap = dynamic(() => import("./HospitalMap"), {
  ssr: false,
});

interface Hospital {
  name: string;
  location: string;
  distance_km: number;
  phone?: string;
  website?: string;
  latitude?: number;
  longitude?: number;
  opening_hours?: string;
  open_status?: string;
}

interface Specialist {
  doctor_or_clinic_name: string;
  doctor_name?: string;
  specialty: string;
  provider_type: string;
  location: string;
  distance_km: number;
  phone?: string;
  website?: string;
  opening_hours: string;
  open_status: string;
  latitude: number;
  longitude: number;
}

type SearchMode = "hospital" | "specialist";

interface Coordinates {
  latitude: number;
  longitude: number;
}

const specialties = [
  { value: "gynecologist", label: "Gynecologist / Obstetrician", icon: "👩‍⚕️" },
  { value: "dentist", label: "Dentist", icon: "🦷" },
  { value: "cardiologist", label: "Cardiologist", icon: "❤️" },
  { value: "dermatologist", label: "Dermatologist", icon: "🩺" },
  { value: "neurologist", label: "Neurologist", icon: "🧠" },
  { value: "orthopedic", label: "Orthopedic", icon: "🦴" },
  { value: "pediatrician", label: "Pediatrician", icon: "👶" },
  { value: "ophthalmologist", label: "Ophthalmologist", icon: "👁️" },
  { value: "ent", label: "ENT Specialist", icon: "👂" },
  { value: "general_physician", label: "General Physician", icon: "🩺" },
];

export default function HospitalFinder() {
  const [address, setAddress] = useState("");
  const [mode, setMode] = useState<SearchMode>("hospital");
  const [specialty, setSpecialty] = useState("gynecologist");
  const [radius, setRadius] = useState("10");

  const [hospitals, setHospitals] = useState<Hospital[]>([]);
  const [specialistsList, setSpecialistsList] = useState<Specialist[]>([]);

  const [matchedAddress, setMatchedAddress] = useState("");
  const [coordinates, setCoordinates] = useState<Coordinates | null>(null);
  const [usingGPS, setUsingGPS] = useState(false);

  const [loading, setLoading] = useState(false);
  const [locating, setLocating] = useState(false);
  const [error, setError] = useState("");
  const [status, setStatus] = useState("");

  // Check whether a field contains useful information.
  const hasValue = (value?: string | null): value is string => {
    const cleaned = value?.trim().toLowerCase();

    return !!cleaned &&
      !["not available", "none", "null", "unknown", "n/a"].includes(cleaned);
  };

  const resetResults = () => {
    setHospitals([]);
    setSpecialistsList([]);
    setMatchedAddress("");
    setError("");
    setStatus("");
  };

  const getWebsiteUrl = (website?: string) => {
    if (!hasValue(website)) return "";

    return website!.startsWith("http")
      ? website!
      : `https://${website}`;
  };

  const getMapsUrl = (
    name: string,
    location: string,
    latitude?: number,
    longitude?: number
  ) => {
    if (
      typeof latitude === "number" &&
      typeof longitude === "number"
    ) {
      return `https://www.openstreetmap.org/directions?to=${latitude},${longitude}`;
    }

    return `https://www.openstreetmap.org/search?query=${encodeURIComponent(
      `${name} ${location || ""}`
    )}`;
  };

  const getStatusStyle = (value?: string) => {
    if (value === "Open now") return "bg-green-100 text-green-800";
    if (value === "Closed now") return "bg-red-100 text-red-700";
    return "bg-yellow-100 text-yellow-800";
  };

  const getStatusLabel = (value?: string) => {
    if (value === "Open now") return "● Open Now";
    if (value === "Closed now") return "● Closed Now";
    return "● Hours Unavailable";
  };

  const performSearch = async (gpsCoordinates?: Coordinates) => {
    if (!gpsCoordinates && address.trim().length < 3) {
      setError("Please enter a valid Indian area, city or PIN code.");
      return;
    }

    setLoading(true);
    resetResults();

    setStatus(
      mode === "hospital"
        ? "Searching for nearby hospitals..."
        : "Searching for nearby specialists..."
    );

    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 240000);

    try {
      const endpoint = gpsCoordinates
        ? mode === "hospital"
          ? `${API_URL}/api/hospitals/nearest`
          : `${API_URL}/api/hospitals/specialists/nearest`
        : mode === "hospital"
          ? `${API_URL}/api/hospitals/search`
          : `${API_URL}/api/hospitals/specialists/search`;

      const requestBody = gpsCoordinates
        ? {
            ...gpsCoordinates,
            radius_km: Number(radius),
            ...(mode === "specialist" ? { specialty } : {}),
          }
        : {
            address: address.trim(),
            radius_km: Number(radius),
            ...(mode === "specialist" ? { specialty } : {}),
          };

      const response = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify(requestBody),
        signal: controller.signal,
      });

      const data = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(data.detail || "Unable to complete the search.");
      }

      setMatchedAddress(
        data.matched_address ||
          (gpsCoordinates ? "Current GPS location" : address)
      );

      if (
        data.search_center &&
        typeof data.search_center.latitude === "number" &&
        typeof data.search_center.longitude === "number"
      ) {
        setCoordinates({
          latitude: data.search_center.latitude,
          longitude: data.search_center.longitude,
        });
      }

      if (mode === "hospital") {
        const results: Hospital[] = data.nearest_hospitals || [];
        setHospitals(results);

        setStatus(
          results.length
            ? `${results.length} hospitals found within ${radius} km.`
            : `No hospitals found within ${radius} km. Try increasing the search radius.`
        );
      } else {
        const results: Specialist[] = data.specialists || [];
        setSpecialistsList(results);

        setStatus(
          results.length
            ? `${results.length} matching specialist locations found within ${radius} km.`
            : `No matching specialists found within ${radius} km. Try increasing the search radius.`
        );
      }
    } catch (err) {
      if (err instanceof Error && err.name === "AbortError") {
        setError("The search took too long. Please try again.");
      } else {
        setError(
          err instanceof Error
            ? err.message
            : "Something went wrong. Please try again."
        );
      }

      setStatus("");
    } finally {
      clearTimeout(timeout);
      setLoading(false);
    }
  };

  const findHospitals = () => {
    setUsingGPS(false);
    setCoordinates(null);
    performSearch();
  };

  const useCurrentLocation = () => {
    resetResults();

    if (!navigator.geolocation) {
      setError("Your browser does not support location detection.");
      return;
    }

    setLocating(true);
    setStatus("Requesting your current location...");

    navigator.geolocation.getCurrentPosition(
      async (position) => {
        const currentCoordinates = {
          latitude: position.coords.latitude,
          longitude: position.coords.longitude,
        };

        setCoordinates(currentCoordinates);
        setUsingGPS(true);
        setLocating(false);

        await performSearch(currentCoordinates);
      },
      (geoError) => {
        setLocating(false);
        setStatus("");

        if (geoError.code === geoError.PERMISSION_DENIED) {
          setError(
            "Location permission denied. Please allow location access in your browser settings."
          );
        } else if (geoError.code === geoError.POSITION_UNAVAILABLE) {
          setError("Your current location could not be identified.");
        } else {
          setError("Location request timed out. Please try again.");
        }
      },
      {
        enableHighAccuracy: true,
        timeout: 20000,
        maximumAge: 60000,
      }
    );
  };

  const renderTimings = (
    openingHours?: string,
    openStatus?: string,
    heading = "Hospital Timings"
  ) => {
    // Hide the entire timings section when no hours/status are available.
    if (!hasValue(openingHours) && !hasValue(openStatus)) return null;

    return (
      <div className="mt-4 rounded-lg bg-gray-50 p-3">
        <p className="text-sm font-semibold text-gray-800">
          🕒 {heading}
        </p>

        {hasValue(openingHours) && (
          <p className="mt-2 text-sm text-gray-600">
            {openingHours}
          </p>
        )}

        {hasValue(openStatus) && (
          <span
            className={`mt-3 inline-flex rounded-full px-3 py-1.5 text-xs font-semibold ${getStatusStyle(
              openStatus
            )}`}
          >
            {getStatusLabel(openStatus)}
          </span>
        )}
      </div>
    );
  };

  return (
    <main className="min-h-screen bg-[#f0faf6] px-4 py-10 sm:px-6 sm:py-12">
      <div className="mx-auto max-w-4xl">

        {/* HEADER */}
        <div className="mb-10 text-center">
          <div className="mb-3 text-5xl">🏥</div>

          <h1 className="text-3xl font-bold text-[#176b55] sm:text-4xl">
            Hospital & Specialist Finder
          </h1>

          <p className="mt-3 text-gray-600">
            Find hospitals, doctors and healthcare specialists anywhere in India.
          </p>
        </div>

        {/* SEARCH SECTION */}
        <div className="rounded-2xl bg-white p-5 shadow-sm sm:p-8">
          <h2 className="mb-5 text-xl font-semibold text-gray-800">
            Find Healthcare Near You
          </h2>

          {/* SEARCH MODE */}
          <div className="mb-6 grid grid-cols-2 gap-3">
            <button
              type="button"
              onClick={() => {
                setMode("hospital");
                resetResults();
              }}
              disabled={loading || locating}
              className={`rounded-xl border p-4 text-center font-semibold transition ${
                mode === "hospital"
                  ? "border-[#176b55] bg-[#176b55] text-white"
                  : "border-gray-200 bg-white text-gray-700 hover:border-[#176b55]"
              }`}
            >
              <span className="block text-2xl">🏥</span>
              <span className="mt-2 block">Hospital Search</span>
            </button>

            <button
              type="button"
              onClick={() => {
                setMode("specialist");
                resetResults();
              }}
              disabled={loading || locating}
              className={`rounded-xl border p-4 text-center font-semibold transition ${
                mode === "specialist"
                  ? "border-[#176b55] bg-[#176b55] text-white"
                  : "border-gray-200 bg-white text-gray-700 hover:border-[#176b55]"
              }`}
            >
              <span className="block text-2xl">👩‍⚕️</span>
              <span className="mt-2 block">Specialist Search</span>
            </button>
          </div>

          {/* CURRENT LOCATION */}
          <button
            type="button"
            onClick={useCurrentLocation}
            disabled={loading || locating}
            className="mb-5 flex w-full items-center justify-center gap-3 rounded-xl border-2 border-[#176b55] bg-green-50 p-4 font-semibold text-[#176b55] transition hover:bg-green-100 disabled:opacity-60"
          >
            <span className="text-xl">📍</span>
            {locating ? "Detecting your location..." : "Use My Current Location"}
          </button>

          <p className="mb-5 text-center text-xs text-gray-500">
            Allow browser location permission to find nearby healthcare providers.
          </p>

          {/* MANUAL LOCATION */}
          <label className="mb-2 block text-sm font-semibold text-gray-700">
            Or Enter Your Location
          </label>

          <input
            type="text"
            placeholder="Area, city, district or PIN code (e.g. Kukatpally, Hyderabad)"
            value={address}
            disabled={loading || locating}
            onChange={(e) => {
              setAddress(e.target.value);
              setUsingGPS(false);
              setCoordinates(null);
            }}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !loading && !locating) {
                findHospitals();
              }
            }}
            className="w-full rounded-lg border border-gray-200 p-4 text-gray-800 outline-none transition focus:border-[#19866a] focus:ring-2 focus:ring-green-100 disabled:bg-gray-100"
          />

          {/* SEARCH RADIUS */}
          <div className="mt-5">
            <label className="mb-2 block text-sm font-semibold text-gray-700">
              Search Radius
            </label>

            <select
              value={radius}
              disabled={loading || locating}
              onChange={(e) => setRadius(e.target.value)}
              className="w-full rounded-lg border border-gray-200 bg-white p-4 text-gray-800 outline-none focus:border-[#19866a]"
            >
              <option value="5">Within 5 km</option>
              <option value="10">Within 10 km</option>
              <option value="25">Within 25 km</option>
              <option value="50">Within 50 km</option>
            </select>

            <p className="mt-2 text-xs text-gray-500">
              Larger search radii may take longer to load.
            </p>
          </div>

          {/* SPECIALIST DROPDOWN */}
          {mode === "specialist" && (
            <div className="mt-5">
              <label className="mb-2 block text-sm font-semibold text-gray-700">
                Select Medical Specialist
              </label>

              <select
                value={specialty}
                disabled={loading || locating}
                onChange={(e) => setSpecialty(e.target.value)}
                className="w-full rounded-lg border border-gray-200 bg-white p-4 text-gray-800 outline-none focus:border-[#19866a]"
              >
                {specialties.map((item) => (
                  <option key={item.value} value={item.value}>
                    {item.icon} {item.label}
                  </option>
                ))}
              </select>
            </div>
          )}

          {/* SEARCH BUTTON */}
          <button
            onClick={findHospitals}
            disabled={loading || locating}
            className="mt-6 w-full rounded-lg bg-[#176b55] py-3.5 font-semibold text-white transition hover:bg-[#105440] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading
              ? "Searching..."
              : mode === "hospital"
                ? "Find Hospitals"
                : "Find Specialists"}
          </button>

          {/* LOADING */}
          {(loading || locating) && (
            <div className="mt-6 rounded-xl bg-green-50 p-5 text-center">
              <div className="mx-auto mb-3 h-8 w-8 animate-spin rounded-full border-4 border-green-200 border-t-[#176b55]" />

              <p className="font-medium text-[#176b55]">
                {status || "Finding nearby healthcare providers..."}
              </p>

              <p className="mt-2 text-xs text-gray-500">
                Please keep this page open while the search completes.
              </p>
            </div>
          )}

          {!loading && !locating && status && (
            <p className="mt-4 rounded-lg bg-green-50 p-3 text-sm text-green-800">
              {status}
            </p>
          )}

          {error && (
            <p className="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">
              {error}
            </p>
          )}

          {/* ATTRIBUTION */}
          <p className="mt-5 text-center text-xs text-gray-500">
            Map data powered by{" "}
            <a
              href="https://www.openstreetmap.org/copyright"
              target="_blank"
              rel="noreferrer"
              className="font-medium text-[#19866a] underline"
            >
              OpenStreetMap
            </a>
          </p>
        </div>

        {/* INTERACTIVE MAP */}
        {(hospitals.length > 0 ||
          specialistsList.length > 0 ||
          coordinates !== null) && (
          <HospitalMap
            hospitals={hospitals}
            specialists={specialistsList.map((doctor) => ({
              name: doctor.doctor_or_clinic_name,
              location: doctor.location,
              latitude: doctor.latitude,
              longitude: doctor.longitude,
              distance_km: doctor.distance_km,
              phone: doctor.phone,
            }))}
            userLocation={coordinates}
          />
        )}

        {/* MATCHED LOCATION */}
        {matchedAddress && (
          <div className="mt-8 rounded-xl border border-green-100 bg-white p-5">
            <p className="text-sm font-semibold text-[#176b55]">
              📍 Location identified
            </p>

            <p className="mt-2 break-words text-sm text-gray-600">
              {matchedAddress}
            </p>

            {coordinates && (
              <p className="mt-2 text-xs text-gray-500">
                {usingGPS ? "GPS" : "Search coordinates"}:{" "}
                {coordinates.latitude.toFixed(5)},{" "}
                {coordinates.longitude.toFixed(5)}
              </p>
            )}
          </div>
        )}

        {/* HOSPITAL RESULTS */}
        {mode === "hospital" && hospitals.length > 0 && (
          <div className="mt-10">
            <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
              <h2 className="text-2xl font-bold text-[#176b55]">
                Nearby Hospitals
              </h2>

              <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-800">
                {hospitals.length} hospitals found
              </span>
            </div>

            <div className="space-y-4">
              {hospitals.map((hospital, index) => (
                <div
                  key={`${hospital.name}-${hospital.distance_km}-${index}`}
                  className="rounded-xl border border-green-100 bg-white p-6 shadow-sm"
                >
                  <div className="flex flex-wrap items-start justify-between gap-3">
                    <div className="min-w-0 flex-1">
                      <h3 className="text-lg font-semibold text-gray-800">
                        {hospital.name}
                      </h3>

                      {hasValue(hospital.location) && (
                        <p className="mt-2 text-sm text-gray-500">
                          📍 {hospital.location}
                        </p>
                      )}

                      {hasValue(hospital.phone) && (
                        <div className="mt-3">
                          <a
                            href={`tel:${hospital.phone!.split(";")[0].trim()}`}
                            className="text-sm font-medium text-[#19866a] underline"
                          >
                            📞 {hospital.phone} — Call Hospital
                          </a>
                        </div>
                      )}

                      {hasValue(hospital.website) && (
                        <a
                          href={getWebsiteUrl(hospital.website)}
                          target="_blank"
                          rel="noreferrer"
                          className="mt-2 inline-block text-sm text-[#19866a] underline"
                        >
                          Visit Website
                        </a>
                      )}

                      {renderTimings(
                        hospital.opening_hours,
                        hospital.open_status,
                        "Hospital Timings"
                      )}

                      <a
                        href={getMapsUrl(
                          hospital.name,
                          hospital.location,
                          hospital.latitude,
                          hospital.longitude
                        )}
                        target="_blank"
                        rel="noreferrer"
                        className="mt-4 block text-sm font-semibold text-[#176b55] underline"
                      >
                        📍 Get Directions
                      </a>
                    </div>

                    <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-800">
                      {hospital.distance_km} km
                    </span>
                  </div>

                  {index === 0 && (
                    <p className="mt-3 text-sm font-semibold text-[#19866a]">
                      ✓ Nearest Hospital
                    </p>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* SPECIALIST RESULTS */}
        {mode === "specialist" && specialistsList.length > 0 && (
          <div className="mt-10">
            <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="text-2xl font-bold text-[#176b55]">
                  Nearby Specialists
                </h2>

                <p className="mt-1 text-sm text-gray-500">
                  {specialties.find(
                    (item) => item.value === specialty
                  )?.label}
                </p>
              </div>

              <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-semibold text-green-800">
                {specialistsList.length} found
              </span>
            </div>

            <div className="space-y-5">
              {specialistsList.map((doctor, index) => (
                <div
                  key={`${doctor.doctor_or_clinic_name}-${doctor.distance_km}-${index}`}
                  className="rounded-2xl border border-green-100 bg-white p-5 shadow-sm transition hover:shadow-md sm:p-6"
                >
                  <div className="flex flex-wrap items-start justify-between gap-3">
                    <div className="min-w-0 flex-1">
                      <h3 className="text-lg font-bold text-gray-800">
                        {doctor.doctor_or_clinic_name}
                      </h3>

                      {hasValue(doctor.specialty) && (
                        <p className="mt-1 text-sm font-medium text-[#19866a]">
                          {doctor.specialty}
                        </p>
                      )}

                      {hasValue(doctor.provider_type) && (
                        <span className="mt-2 inline-block rounded-full bg-blue-50 px-3 py-1 text-xs font-medium text-blue-700">
                          {doctor.provider_type}
                        </span>
                      )}

                      {hasValue(doctor.doctor_name) &&
                        doctor.doctor_name !== "Doctor name not listed" && (
                          <p className="mt-3 text-sm text-gray-700">
                            👨‍⚕️ Doctor: {doctor.doctor_name}
                          </p>
                        )}
                    </div>

                    <span className="rounded-full bg-green-100 px-4 py-2 text-sm font-bold text-green-800">
                      {doctor.distance_km} km
                    </span>
                  </div>

                  <div className="mt-5 space-y-3 border-t border-gray-100 pt-4">
                    {hasValue(doctor.location) && (
                      <div className="flex items-start gap-2 text-sm text-gray-600">
                        <span>📍</span>
                        <span>{doctor.location}</span>
                      </div>
                    )}

                    {hasValue(doctor.phone) && (
                      <div className="flex items-start gap-2 text-sm text-gray-600">
                        <span>📞</span>
                        <a
                          href={`tel:${doctor.phone.split(";")[0].trim()}`}
                          className="font-medium text-[#19866a] underline"
                        >
                          {doctor.phone}
                        </a>
                      </div>
                    )}

                    {hasValue(doctor.website) && (
                      <div className="flex items-start gap-2 text-sm text-gray-600">
                        <span>🌐</span>
                        <a
                          href={getWebsiteUrl(doctor.website)}
                          target="_blank"
                          rel="noreferrer"
                          className="break-all font-medium text-[#19866a] underline"
                        >
                          Visit Clinic Website
                        </a>
                      </div>
                    )}
                  </div>

                  {renderTimings(
                    doctor.opening_hours,
                    doctor.open_status,
                    "Clinic Timings"
                  )}

                  <div className="mt-5 flex flex-wrap gap-3">
                    <a
                      href={getMapsUrl(
                        doctor.doctor_or_clinic_name,
                        doctor.location,
                        doctor.latitude,
                        doctor.longitude
                      )}
                      target="_blank"
                      rel="noreferrer"
                      className="flex-1 rounded-lg bg-[#176b55] px-4 py-3 text-center text-sm font-semibold text-white transition hover:bg-[#105440]"
                    >
                      📍 Get Directions
                    </a>

                    {hasValue(doctor.phone) && (
                      <a
                        href={`tel:${doctor.phone.split(";")[0].trim()}`}
                        className="flex-1 rounded-lg border border-[#176b55] px-4 py-3 text-center text-sm font-semibold text-[#176b55] transition hover:bg-green-50"
                      >
                        📞 Call Clinic
                      </a>
                    )}
                  </div>

                  {index === 0 && (
                    <p className="mt-4 text-sm font-semibold text-[#19866a]">
                      ✓ Nearest matching result
                    </p>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* INFORMATION */}
        {(hospitals.length > 0 || specialistsList.length > 0) && (
          <div className="mt-6 rounded-xl border border-yellow-100 bg-yellow-50 p-4">
            <p className="text-xs leading-6 text-gray-600">
              Results are based on OpenStreetMap data and may be incomplete
              or outdated. Individual doctor names, contact numbers and
              consultation schedules are shown only when available in the
              source data. Please contact the clinic to confirm details
              before visiting. Distances are approximate straight-line
              distances, not road travel distances.
            </p>
          </div>
        )}
      </div>
    </main>
  );
}
