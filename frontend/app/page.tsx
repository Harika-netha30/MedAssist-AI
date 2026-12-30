
"use client";

import { useEffect, useState } from "react";
import { API_URL } from "../lib/api";

export default function Home() {
  const [backendStatus, setBackendStatus] = useState("Checking...");
  const [username, setUsername] = useState("");

  useEffect(() => {
    fetch(`${API_URL}/api/health`)
      .then((res) => res.json())
      .then((data) => {
        setBackendStatus(data.status === "healthy" ? "Connected" : "Offline");
      })
      .catch(() => setBackendStatus("Offline"));

    const savedUser = localStorage.getItem("medassist_user");

    if (savedUser) {
      try {
        const user = JSON.parse(savedUser);
        setUsername(user.username || "");
      } catch {
        setUsername("");
      }
    }
  }, []);

  const logout = async () => {
    const token = localStorage.getItem("medassist_token");
    if (token) {
      try {
        await fetch(`${API_URL}/api/auth/logout`, {
          method: "POST",
          headers: { Authorization: `Bearer ${token}` },
        });
      } catch {
        // Ignore network errors on logout cleanup
      }
    }
    localStorage.removeItem("medassist_user");
    localStorage.removeItem("medassist_token");
    setUsername("");
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-emerald-50 via-white to-teal-50 text-slate-800">
      {/* Navbar */}
      <nav className="sticky top-0 z-50 border-b border-emerald-100 bg-white/80 px-6 py-4 backdrop-blur-xl sm:px-8">
        <div className="mx-auto flex max-w-7xl items-center justify-between">
          <a href="/" className="group">
            <h1 className="text-2xl font-bold text-emerald-700">MedAssist AI</h1>
            <p className="text-xs text-slate-500">Intelligent Healthcare Assistance</p>
          </a>

          <div className="flex items-center gap-3">
            {username ? (
              <>
                <div className="hidden rounded-full bg-emerald-50 px-4 py-2 text-sm font-medium text-emerald-700 sm:block">
                  👋 Welcome, {username}
                </div>
                <button
                  onClick={logout}
                  className="rounded-full border border-slate-200 bg-white px-4 py-2 text-sm font-medium text-slate-600 transition hover:bg-slate-50"
                >
                  Logout
                </button>
              </>
            ) : (
              <>
                <a href="/login" className="rounded-full px-5 py-2 text-sm font-medium text-emerald-700 transition hover:bg-emerald-50">
                  Login
                </a>
                <a href="/login" className="rounded-full bg-emerald-600 px-5 py-2 text-sm font-semibold text-white shadow-md transition hover:bg-emerald-700">
                  Register
                </a>
              </>
            )}
          </div>
        </div>
      </nav>

      {/* Hero */}
      <section className="mx-auto max-w-7xl px-6 py-14 sm:px-8 sm:py-20">
        <div className="grid items-center gap-12 lg:grid-cols-2">
          <div>
            <div className="mb-6 inline-flex items-center gap-2 rounded-full bg-emerald-100 px-4 py-2 text-sm font-medium text-emerald-700">
              <span>✨</span> AI-Powered Healthcare Assistant
            </div>

            <h2 className="text-4xl font-bold leading-tight sm:text-5xl lg:text-6xl">
              Understand your health.
              <span className="block text-emerald-600">Make informed decisions.</span>
            </h2>

            <p className="mt-6 max-w-2xl text-lg leading-relaxed text-slate-600">
              MedAssist AI combines symptom assessment, medical report analysis,
              AI conversation and intelligent healthcare assistance into one unified platform.
            </p>

            <div className="mt-8 flex flex-wrap gap-4">
              <a href="/symptoms" className="rounded-2xl bg-emerald-600 px-7 py-3.5 font-semibold text-white shadow-lg transition hover:-translate-y-0.5 hover:bg-emerald-700">
                Start Health Assessment →
              </a>
              <a href="/chatbot" className="rounded-2xl border border-emerald-200 bg-white px-7 py-3.5 font-semibold text-emerald-700 shadow-sm transition hover:bg-emerald-50">
                🤖 AI Assistant
              </a>
            </div>

            <div className="mt-7 flex flex-wrap gap-4 text-sm text-slate-500">
              <span>✓ AI-assisted</span>
              <span>✓ Multimodal ready</span>
              <span>✓ Explainable guidance</span>
            </div>
          </div>

          {/* System Card */}
          <div className="rounded-[2rem] border border-emerald-100 bg-white/80 p-6 shadow-2xl backdrop-blur-xl sm:p-8">
            <div className="mb-7 flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-slate-500">Platform</p>
                <h3 className="text-2xl font-bold text-slate-800">MedAssist System</h3>
              </div>

              <span className={`rounded-full px-4 py-2 text-sm font-semibold ${
                backendStatus === "Connected"
                  ? "bg-emerald-100 text-emerald-700"
                  : backendStatus === "Offline"
                  ? "bg-red-100 text-red-700"
                  : "bg-amber-100 text-amber-700"
              }`}>
                ● {backendStatus}
              </span>
            </div>

            <div className="grid grid-cols-2 gap-4">
              <Feature href="/symptoms" icon="🩺" title="Symptom Checker" text="AI-assisted preliminary assessment" />
              <Feature href="/report" icon="📄" title="Report Analyzer" text="Understand medical report values" />
              <Feature href="/chatbot" icon="🤖" title="AI Chatbot" text="Ask healthcare questions" />
              <Feature href="/chatbot" icon="🎤" title="Voice Assistant" text="Interact through voice and spoken responses" />
              <Feature href="/chatbot" icon="🌐" title="Multilingual" text="Healthcare assistance in English, Telugu and Hindi" />
              <Feature href="/emotion" icon="😊" title="Emotion Aware" text="Analyze facial expressions using AI" />
              <Feature href="/hospitals" icon="🏥" title="Hospital Finder" text="Find nearby hospitals using distance-based search" />

              {/* Health History - Now Connected */}
              <Feature
                href="/history"
                icon="📊"
                title="Health History"
                text="Track previous assessments and activities"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Quick Access */}
      <section className="mx-auto max-w-7xl px-6 pb-16 sm:px-8">
        <div className="mb-8">
          <h2 className="text-3xl font-bold">Quick Access</h2>
          <p className="mt-2 text-slate-500">Choose the assistance you need.</p>
        </div>

        <div className="grid gap-5 md:grid-cols-3">
          <QuickCard href="/symptoms" icon="🩺" title="Check Symptoms" text="Describe your symptoms and receive a preliminary AI-assisted assessment." />
          <QuickCard href="/report" icon="📄" title="Analyze Report" text="Enter medical report information and identify recognized health parameters." />
          <QuickCard href="/chatbot" icon="🤖" title="Talk to AI" text="Ask MedAssist AI general healthcare questions through the conversational assistant." />
        </div>
      </section>

      {/* How It Works */}
      <section className="border-y border-emerald-100 bg-white/70 px-6 py-16 sm:px-8">
        <div className="mx-auto max-w-7xl">
          <h2 className="text-center text-3xl font-bold">One Platform. Complete Assistance.</h2>
          <p className="mx-auto mt-3 max-w-2xl text-center text-slate-500">
            Designed to make healthcare information easier to understand through a simple AI-powered workflow.
          </p>

          <div className="mt-10 grid gap-5 md:grid-cols-4">
            <Stat number="01" title="Assess" text="Describe symptoms and health concerns." />
            <Stat number="02" title="Analyze" text="AI analyzes the available information." />
            <Stat number="03" title="Explain" text="Receive understandable health guidance." />
            <Stat number="04" title="Act" text="Know when professional care may be needed." />
          </div>
        </div>
      </section>

      {/* Disclaimer */}
      <footer className="bg-white px-6 py-8 text-center sm:px-8">
        <p className="mx-auto max-w-4xl text-sm leading-6 text-slate-500">
          <strong className="text-slate-700">Important:</strong>{" "}
          MedAssist AI provides informational and preliminary health assistance.
          It does not replace professional medical diagnosis, treatment, or emergency medical care.
        </p>
        <p className="mt-3 text-xs text-slate-400">© 2026 MedAssist AI</p>
      </footer>
    </main>
  );
}

/* Feature Card */
function Feature({
  href,
  icon,
  title,
  text,
}: {
  href: string;
  icon: string;
  title: string;
  text: string;
}) {
  return (
    <a href={href} className="block">
      <div className="h-full rounded-2xl border border-emerald-100 bg-emerald-50/70 p-4 transition hover:-translate-y-1 hover:bg-emerald-50 hover:shadow-md">
        <div className="mb-2 text-2xl">{icon}</div>
        <h4 className="font-semibold text-slate-800">{title}</h4>
        <p className="mt-1 text-xs leading-5 text-slate-500">{text}</p>
        <p className="mt-3 text-xs font-semibold text-emerald-700">Open →</p>
      </div>
    </a>
  );
}

/* Quick Access Card */
function QuickCard({
  href,
  icon,
  title,
  text,
}: {
  href: string;
  icon: string;
  title: string;
  text: string;
}) {
  return (
    <a href={href} className="group rounded-3xl border border-slate-100 bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-xl">
      <div className="mb-4 flex h-12 w-12 items-center justify-center rounded-2xl bg-emerald-100 text-2xl">{icon}</div>
      <h3 className="text-xl font-bold text-slate-800">{title}</h3>
      <p className="mt-2 text-sm leading-6 text-slate-500">{text}</p>
      <p className="mt-4 text-sm font-semibold text-emerald-600 transition group-hover:translate-x-1">Open →</p>
    </a>
  );
}

/* Workflow Stat */
function Stat({
  number,
  title,
  text,
}: {
  number: string;
  title: string;
  text: string;
}) {
  return (
    <div className="rounded-2xl border border-slate-100 bg-white p-6 shadow-sm">
      <span className="text-sm font-bold text-emerald-600">{number}</span>
      <h3 className="mt-2 text-xl font-semibold">{title}</h3>
      <p className="mt-2 text-sm leading-6 text-slate-500">{text}</p>
    </div>
  );
}
