
"use client";

import { useState } from "react";
import { API_URL } from "../../lib/api";

type Assessment = {
  condition: string;
  risk: string;
  description: string;
  possible_causes: string[];
  common_symptoms: string[];
  self_care: string[];
  nutrition: string[];
  avoid: string[];
  warning_signs: string[];
  when_to_consult: string;
  medication_information: string;
};

type ApiResponse = {
  success: boolean;
  emergency?: boolean;
  symptoms?: string;
  recognized_symptoms?: string[];
  cold_mentioned?: boolean;
  unsupported_symptoms?: string[];
  condition?: string;
  risk?: string;
  message?: string;
  assessment?: Assessment;
  disclaimer?: string;
};

export default function SymptomsPage() {
  const [symptoms, setSymptoms] = useState("");
  const [assessment, setAssessment] = useState<Assessment | null>(null);
  const [recognized, setRecognized] = useState<string[]>([]);
  const [coldMentioned, setColdMentioned] = useState(false);
  const [emergency, setEmergency] = useState(false);
  const [emergencyMessage, setEmergencyMessage] = useState("");
  const [confidence, setConfidence] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeSymptoms = async () => {
    if (!symptoms.trim()) {
      setError("Please enter your symptoms.");
      return;
    }

    setLoading(true);
    setError("");
    setAssessment(null);
    setRecognized([]);
    setColdMentioned(false);
    setEmergency(false);
    setEmergencyMessage("");
    setConfidence("");

    try {
      let username = "";
      try {
        const savedUser = localStorage.getItem("medassist_user");
        if (savedUser) {
          username = JSON.parse(savedUser).username || "";
        }
      } catch {
        username = "";
      }

      const response = await fetch(
        `${API_URL}/api/symptoms/analyze`,
        {
          method: "POST",
          headers: {
            Accept: "*/*",
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            symptoms: symptoms.trim(),
            username,
          }),
        }
      );

      const data: ApiResponse = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(data.message || "Unable to analyze symptoms.");
      }

      // Emergency response
      if (data.emergency) {
        setEmergency(true);
        setEmergencyMessage(
          data.message || "Please seek immediate medical attention."
        );
        return;
      }

      // Normal symptom assessment
      setRecognized(data.recognized_symptoms || []);
      setColdMentioned(data.cold_mentioned || false);
      setAssessment(data.assessment || null);
      setConfidence(data.risk || "");

      if (!data.assessment) {
        setError("Assessment details were not returned by the server.");
      }
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong while analyzing symptoms."
      );
    } finally {
      setLoading(false);
    }
  };

  const confidenceClass =
    confidence.toLowerCase() === "low"
      ? "bg-emerald-100 text-emerald-700"
      : confidence.toLowerCase() === "moderate"
      ? "bg-amber-100 text-amber-700"
      : "bg-orange-100 text-orange-700";

  return (
    <main className="min-h-screen bg-gradient-to-br from-emerald-50 via-white to-teal-50 px-4 py-8">
      <div className="mx-auto max-w-6xl">

        {/* Header */}
        <div className="mb-8">
          <a
            href="/"
            className="mb-4 inline-block text-sm font-medium text-emerald-700 hover:text-emerald-900"
          >
            ← Back to Home
          </a>

          <div className="rounded-3xl bg-white/80 p-8 shadow-xl ring-1 ring-emerald-100 backdrop-blur">
            <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
              <div>
                <div className="mb-2 flex items-center gap-3">
                  <span className="text-4xl">🩺</span>
                  <h1 className="text-3xl font-bold text-slate-800">
                    AI Symptom Checker
                  </h1>
                </div>

                <p className="max-w-2xl text-slate-600">
                  Describe your symptoms in natural language. MedAssist AI
                  identifies symptoms and provides a preliminary assessment
                  with possible causes, self-care guidance and warning signs.
                </p>
              </div>

              <div className="rounded-2xl bg-emerald-50 px-5 py-4 text-center">
                <p className="text-xs font-semibold uppercase tracking-wide text-emerald-600">
                  AI Status
                </p>
                <p className="mt-1 font-bold text-emerald-700">
                  ● Online
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Input Section */}
        <section className="mb-8 rounded-3xl bg-white p-6 shadow-lg ring-1 ring-slate-100">
          <label
            htmlFor="symptoms"
            className="mb-3 block text-lg font-bold text-slate-800"
          >
            Describe your symptoms
          </label>

          <textarea
            id="symptoms"
            value={symptoms}
            onChange={(e) => setSymptoms(e.target.value)}
            placeholder="Example: I have fever, headache, body pain and sneezing..."
            rows={5}
            className="w-full resize-none rounded-2xl border border-slate-200 bg-slate-50 p-4 text-slate-800 outline-none transition focus:border-emerald-400 focus:ring-4 focus:ring-emerald-100"
          />

          <div className="mt-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <p className="text-sm text-slate-500">
              Describe your symptoms using ordinary sentences.
            </p>

            <button
              onClick={analyzeSymptoms}
              disabled={loading}
              className="rounded-2xl bg-emerald-600 px-7 py-3 font-semibold text-white shadow-md transition hover:bg-emerald-700 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading ? "Analyzing..." : "Analyze Symptoms →"}
            </button>
          </div>

          {error && (
            <div className="mt-4 rounded-2xl border border-red-200 bg-red-50 p-4 text-sm font-medium text-red-700">
              ⚠️ {error}
            </div>
          )}
        </section>

        {/* Loading */}
        {loading && (
          <div className="mb-8 rounded-3xl bg-white p-10 text-center shadow-lg">
            <div className="mx-auto mb-4 h-10 w-10 animate-spin rounded-full border-4 border-emerald-100 border-t-emerald-600" />
            <h2 className="font-bold text-slate-800">
              MedAssist AI is analyzing your symptoms...
            </h2>
            <p className="mt-2 text-sm text-slate-500">
              Please wait while your preliminary assessment is generated.
            </p>
          </div>
        )}

        {/* Emergency Alert */}
        {emergency && !loading && (
          <section className="mb-8 rounded-3xl border-2 border-red-300 bg-red-50 p-8 shadow-lg">
            <div className="flex items-start gap-4">
              <span className="text-4xl">🚨</span>
              <div>
                <p className="mb-2 text-sm font-bold uppercase tracking-wider text-red-700">
                  Urgent Medical Attention
                </p>
                <h2 className="text-2xl font-bold text-red-900">
                  Emergency Symptoms Detected
                </h2>
                <p className="mt-4 leading-7 text-red-800">
                  {emergencyMessage}
                </p>
                <div className="mt-5 rounded-2xl bg-white p-4 text-sm leading-6 text-red-800">
                  <strong>Important:</strong> Do not rely on this application
                  to assess an emergency. Seek immediate medical help.
                  In India, call 112 for emergency assistance.
                </div>
              </div>
            </div>
          </section>
        )}

        {/* Recognized Symptoms and Cold Detection */}
        {(recognized.length > 0 || coldMentioned) &&
          !loading && !emergency && (
            <section className="mb-6 rounded-3xl bg-white p-6 shadow-lg ring-1 ring-emerald-100">
              <h2 className="mb-4 text-xl font-bold text-slate-800">
                ✓ Recognized Symptoms
              </h2>

              <div className="flex flex-wrap gap-3">
                {recognized.map((item) => (
                  <span
                    key={item}
                    className="rounded-full bg-emerald-100 px-4 py-2 text-sm font-semibold text-emerald-800"
                  >
                    {item}
                  </span>
                ))}

                {coldMentioned && (
                  <span className="rounded-full bg-blue-100 px-4 py-2 text-sm font-semibold text-blue-800">
                    Cold-related wording detected
                  </span>
                )}
              </div>
            </section>
          )}

        {/* Assessment Results */}
        {assessment && !loading && !emergency && (
          <section className="space-y-6">

            {/* Main Result */}
            <div className="rounded-3xl bg-white p-6 shadow-xl ring-1 ring-emerald-100">
              <div className="flex flex-col gap-5 md:flex-row md:items-center md:justify-between">
                <div>
                  <p className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                    Possible Model Prediction
                  </p>

                  <h2 className="mt-1 text-3xl font-bold text-slate-800">
                    {assessment.condition}
                  </h2>
                </div>

                <div className={`rounded-2xl px-6 py-4 text-center ${confidenceClass}`}>
                  <p className="text-xs font-semibold uppercase tracking-wide">
                    Model Confidence Category
                  </p>
                  <p className="mt-1 text-xl font-bold">
                    {confidence || "Not available"}
                  </p>
                </div>
              </div>

              <div className="mt-6 rounded-2xl bg-slate-50 p-5">
                <h3 className="mb-2 font-bold text-slate-800">
                  About this assessment
                </h3>
                <p className="leading-7 text-slate-600">
                  {assessment.description}
                </p>
              </div>
            </div>

            {/* Information Cards */}
            <div className="grid gap-6 md:grid-cols-2">
              <InfoCard icon="🔎" title="Possible Causes" items={assessment.possible_causes} />
              <InfoCard icon="📋" title="Common Symptoms" items={assessment.common_symptoms} />
              <InfoCard icon="💚" title="Self-Care Guidance" items={assessment.self_care} />
              <InfoCard icon="🥗" title="Nutrition & Hydration" items={assessment.nutrition} />
              <InfoCard icon="⚠️" title="What to Avoid" items={assessment.avoid} />
              <InfoCard icon="🚨" title="Warning Signs" items={assessment.warning_signs} danger />
            </div>

            {/* Consultation */}
            <div className="rounded-3xl bg-blue-50 p-6 ring-1 ring-blue-100">
              <h3 className="mb-2 text-xl font-bold text-blue-900">
                👨‍⚕️ When to Consult a Doctor
              </h3>
              <p className="leading-7 text-blue-800">
                {assessment.when_to_consult}
              </p>
            </div>

            {/* Medication */}
            <div className="rounded-3xl bg-purple-50 p-6 ring-1 ring-purple-100">
              <h3 className="mb-2 text-xl font-bold text-purple-900">
                💊 Medication Information
              </h3>
              <p className="leading-7 text-purple-800">
                {assessment.medication_information}
              </p>
            </div>

            {/* Disclaimer */}
            <div className="rounded-3xl border border-amber-200 bg-amber-50 p-5 text-sm leading-6 text-amber-800">
              <strong>Important:</strong> This is an experimental AI-generated
              preliminary assessment, not a medical diagnosis. Model
              predictions and confidence categories are not clinically
              validated. Consult a qualified healthcare professional for
              medical advice.
            </div>
          </section>
        )}
      </div>
    </main>
  );
}

function InfoCard({
  icon,
  title,
  items,
  danger = false,
}: {
  icon: string;
  title: string;
  items: string[];
  danger?: boolean;
}) {
  return (
    <div
      className={`rounded-3xl bg-white p-6 shadow-lg ring-1 ${
        danger ? "ring-red-100" : "ring-slate-100"
      }`}
    >
      <div className="mb-4 flex items-center gap-3">
        <span className="text-2xl">{icon}</span>
        <h3 className="text-xl font-bold text-slate-800">{title}</h3>
      </div>

      <ul className="space-y-3">
        {items.map((item, index) => (
          <li
            key={index}
            className="flex gap-3 text-sm leading-6 text-slate-600"
          >
            <span
              className={`mt-2 h-2 w-2 shrink-0 rounded-full ${
                danger ? "bg-red-500" : "bg-emerald-500"
              }`}
            />
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
