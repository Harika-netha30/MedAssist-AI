
"use client";

import { useEffect } from "react";
import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup,
  useMap,
} from "react-leaflet";

interface MapPlace {
  name: string;
  location: string;
  latitude?: number;
  longitude?: number;
  distance_km?: number;
  phone?: string;
}

interface HospitalMapProps {
  hospitals: MapPlace[];
  specialists: MapPlace[];
  userLocation: {
    latitude: number;
    longitude: number;
  } | null;
}

function MapUpdater({
  center,
}: {
  center: [number, number];
}) {
  const map = useMap();

  useEffect(() => {
    map.setView(center, 13);
  }, [center, map]);

  return null;
}

export default function HospitalMap({
  hospitals,
  specialists,
  userLocation,
}: HospitalMapProps) {
  const places = [...hospitals, ...specialists].filter(
    (place) =>
      typeof place.latitude === "number" &&
      typeof place.longitude === "number"
  );

  const center: [number, number] = userLocation
    ? [userLocation.latitude, userLocation.longitude]
    : places.length
      ? [places[0].latitude!, places[0].longitude!]
      : [20.5937, 78.9629];

  return (
    <div className="mt-8 overflow-hidden rounded-2xl border border-green-100 bg-white p-3 shadow-sm">
      <h2 className="mb-3 text-lg font-bold text-[#176b55]">
        🗺️ Healthcare Locations Map
      </h2>

      <div className="h-[400px] w-full overflow-hidden rounded-xl">
        <MapContainer
          center={center}
          zoom={13}
          scrollWheelZoom={true}
          className="h-full w-full"
        >
          <MapUpdater center={center} />

          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />

          {userLocation && (
            <CircleMarker
              center={[
                userLocation.latitude,
                userLocation.longitude,
              ]}
              radius={10}
              pathOptions={{
                color: "#2563eb",
                fillColor: "#3b82f6",
                fillOpacity: 1,
              }}
            >
              <Popup>Your Current Location</Popup>
            </CircleMarker>
          )}

          {places.map((place, index) => (
            <CircleMarker
              key={`${place.name}-${index}`}
              center={[
                place.latitude!,
                place.longitude!,
              ]}
              radius={8}
              pathOptions={{
                color: "#166534",
                fillColor: "#22c55e",
                fillOpacity: 0.9,
              }}
            >
              <Popup>
                <div className="min-w-[180px]">
                  <strong>{place.name}</strong>
                  <p>{place.location}</p>

                  {place.distance_km !== undefined && (
                    <p>
                      Distance: {place.distance_km} km
                    </p>
                  )}

                  {place.phone &&
                    place.phone !== "Not available" && (
                      <p>Phone: {place.phone}</p>
                    )}
                </div>
              </Popup>
            </CircleMarker>
          ))}
        </MapContainer>
      </div>

      <p className="mt-3 text-xs text-gray-500">
        Blue marker: Your location | Green markers: Healthcare providers.
        Map data © OpenStreetMap contributors.
      </p>

      {places.length === 0 && (
        <p className="mt-2 text-xs text-gray-500">
          No provider coordinates are available to display yet.
        </p>
      )}
    </div>
  );
}