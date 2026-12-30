
"use client";

import { useState } from "react";
import { API_URL } from "../../lib/api";

export default function LoginPage() {
  const [isRegister, setIsRegister] = useState(false);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");
  const [success, setSuccess] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!username.trim() || !password.trim()) {
      setSuccess(false);
      setMessage("Please enter username and password.");
      return;
    }

    setLoading(true);
    setMessage("");

    try {
      const endpoint = isRegister
        ? `${API_URL}/api/auth/register`
        : `${API_URL}/api/auth/login`;

      const response = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          username,
          password,
        }),
      });

      const data = await response.json();

      if (!response.ok || !data.success) {
        setSuccess(false);
        setMessage(data.message || "Something went wrong.");
        return;
      }

      setSuccess(true);
      setMessage(data.message);

      if (!isRegister) {
        // Store logged-in user details
        localStorage.setItem(
          "medassist_user",
          JSON.stringify(data.user)
        );

        // Store secure session token
        if (!data.token) {
          setSuccess(false);
          setMessage("Login token missing. Please try again.");
          localStorage.removeItem("medassist_user");
          return;
        }

        localStorage.setItem(
          "medassist_token",
          data.token
        );

        setTimeout(() => {
          window.location.href = "/";
        }, 800);

      } else {
        setUsername("");
        setPassword("");

        setTimeout(() => {
          setIsRegister(false);
          setMessage("");
        }, 1200);
      }

    } catch (error) {
      setSuccess(false);
      setMessage(
        "Unable to connect to MedAssist AI backend."
      );

    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-emerald-50 via-white to-teal-50 px-4 py-8">

      <div className="mx-auto flex min-h-[90vh] max-w-5xl items-center justify-center">

        <div className="grid w-full overflow-hidden rounded-[2rem] bg-white shadow-2xl ring-1 ring-emerald-100 md:grid-cols-2">

          {/* Left Side */}
          <div className="hidden bg-gradient-to-br from-emerald-600 to-teal-500 p-10 text-white md:flex md:flex-col md:justify-between">

            <div>
              <div className="mb-6 flex h-16 w-16 items-center justify-center rounded-2xl bg-white/20 text-4xl backdrop-blur">
                🩺
              </div>

              <h1 className="text-4xl font-bold">
                MedAssist AI
              </h1>

              <p className="mt-4 leading-7 text-emerald-50">
                Your intelligent healthcare assistance platform
                combining AI-powered symptom analysis, medical
                report analysis and personalized health guidance.
              </p>
            </div>

            <div className="space-y-4">
              <Feature text="AI Symptom Checker" />
              <Feature text="Medical Report Analyzer" />
              <Feature text="AI Healthcare Chatbot" />
              <Feature text="Multimodal Health Assistance" />
            </div>

          </div>

          {/* Right Side */}
          <div className="p-7 sm:p-10">

            <div className="mb-8">

              <div className="mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-emerald-100 text-3xl md:hidden">
                🩺
              </div>

              <h2 className="text-3xl font-bold text-slate-800">
                {isRegister ? "Create Account" : "Welcome Back"}
              </h2>

              <p className="mt-2 text-slate-500">
                {isRegister
                  ? "Create your MedAssist AI account"
                  : "Sign in to continue to MedAssist AI"}
              </p>

            </div>

            {/* Username */}
            <div className="mb-5">

              <label className="mb-2 block text-sm font-semibold text-slate-700">
                Username
              </label>

              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Enter your username"
                className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3.5 text-slate-800 outline-none transition focus:border-emerald-400 focus:bg-white focus:ring-4 focus:ring-emerald-100"
              />

            </div>

            {/* Password */}
            <div className="mb-5">

              <label className="mb-2 block text-sm font-semibold text-slate-700">
                Password
              </label>

              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === "Enter") {
                    handleSubmit();
                  }
                }}
                placeholder="Enter your password"
                className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3.5 text-slate-800 outline-none transition focus:border-emerald-400 focus:bg-white focus:ring-4 focus:ring-emerald-100"
              />

            </div>

            {/* Message */}
            {message && (
              <div
                className={`mb-5 rounded-2xl p-4 text-sm font-medium ${
                  success
                    ? "border border-emerald-200 bg-emerald-50 text-emerald-700"
                    : "border border-red-200 bg-red-50 text-red-700"
                }`}
              >
                {success ? "✓ " : "⚠️ "}
                {message}
              </div>
            )}

            {/* Button */}
            <button
              onClick={handleSubmit}
              disabled={loading}
              className="w-full rounded-2xl bg-emerald-600 py-3.5 font-semibold text-white shadow-lg transition hover:bg-emerald-700 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading
                ? "Please wait..."
                : isRegister
                ? "Create Account"
                : "Sign In"}
            </button>

            {/* Switch */}
            <div className="mt-7 text-center">

              <p className="text-sm text-slate-500">
                {isRegister
                  ? "Already have an account?"
                  : "Don't have an account?"}
              </p>

              <button
                onClick={() => {
                  setIsRegister(!isRegister);
                  setMessage("");
                  setUsername("");
                  setPassword("");
                }}
                className="mt-2 font-semibold text-emerald-600 hover:text-emerald-800"
              >
                {isRegister
                  ? "Sign in instead"
                  : "Create an account"}
              </button>

            </div>

            {/* Back */}
            <div className="mt-7 text-center">
              <a
                href="/"
                className="text-sm text-slate-400 hover:text-slate-600"
              >
                ← Back to Home
              </a>
            </div>

          </div>
        </div>
      </div>

    </main>
  );
}

function Feature({ text }: { text: string }) {
  return (
    <div className="flex items-center gap-3">
      <span className="flex h-7 w-7 items-center justify-center rounded-full bg-white/20 text-sm">
        ✓
      </span>

      <span className="text-sm text-emerald-50">
        {text}
      </span>
    </div>
  );
}
