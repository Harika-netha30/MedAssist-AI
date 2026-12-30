
"use client";

import { useEffect, useMemo, useState } from "react";
import { API_URL } from "../../lib/api";

type HistoryRecord = {
  id: string;
  type: string;
  details: string;
  result: string;
  date: string;
};

type HistoryResponse = {
  success: boolean;
  username: string;
  total_activities: number;
  history: HistoryRecord[];
};

export default function HistoryPage() {
  const [records, setRecords] = useState<HistoryRecord[]>([]);
  const [username, setUsername] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("All");

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      const token = localStorage.getItem("medassist_token");

      if (!token) {
        setError("Please log in to view your health history.");
        setLoading(false);
        return;
      }

      const response = await fetch(
        `${API_URL}/api/history/me`,
        {
          method: "GET",
          headers: {
            Authorization: `Bearer ${token}`,
            Accept: "application/json",
          },
          cache: "no-store",
        }
      );

      const data = await response.json();

      if (!response.ok) {
        if (response.status === 401) {
          setError("Your session has expired. Please log in again.");
        } else {
          setError(data.detail || "Unable to load health history.");
        }
        setLoading(false);
        return;
      }

      setRecords(data.history || []);
      setUsername(data.username || "");
    } catch {
      setError("Unable to connect to MedAssist AI backend.");
    } finally {
      setLoading(false);
    }
  };

  const filteredRecords = useMemo(() => {
    return records.filter((record) => {
      const matchesFilter =
        filter === "All" || record.type === filter;

      const searchText = [
        record.type,
        record.details,
        record.result,
        record.date,
      ]
        .join(" ")
        .toLowerCase();

      return (
        matchesFilter &&
        searchText.includes(search.toLowerCase())
      );
    });
  }, [records, filter, search]);

  const symptomCount = records.filter(
    (r) => r.type === "Symptom Analysis"
  ).length;

  const loginCount = records.filter(
    (r) => r.type === "Login"
  ).length;

  const activityCount = records.length - symptomCount - loginCount;

  const formatDate = (date: string) => {
    const parsed = new Date(date.replace(" ", "T"));

    if (isNaN(parsed.getTime())) return date;

    return parsed.toLocaleString("en-IN", {
      day: "numeric",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  const getIcon = (type: string) => {
    const value = type.toLowerCase();

    if (value.includes("symptom")) return "🩺";
    if (value.includes("login")) return "🔐";
    if (value.includes("report")) return "📋";
    if (value.includes("chat")) return "💬";
    if (value.includes("hospital")) return "🏥";

    return "📌";
  };

  const getBadge = (type: string) => {
    const value = type.toLowerCase();

    if (value.includes("symptom"))
      return "bg-emerald-100 text-emerald-700";

    if (value.includes("login"))
      return "bg-blue-100 text-blue-700";

    if (value.includes("report"))
      return "bg-purple-100 text-purple-700";

    return "bg-teal-100 text-teal-700";
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-emerald-50 via-white to-teal-50 px-4 py-10">

      <div className="mx-auto max-w-6xl">

        {/* Header */}
        <div className="mb-8 flex flex-wrap items-center justify-between gap-4">

          <div>
            <p className="mb-2 text-sm font-semibold uppercase tracking-wider text-emerald-600">
              MedAssist AI / Health Records
            </p>

            <h1 className="text-3xl font-bold text-slate-800 sm:text-4xl">
              Health History
            </h1>

            <p className="mt-2 text-slate-500">
              Track your previous health assessments and activities.
            </p>

            {username && (
              <p className="mt-2 text-sm font-medium text-emerald-700">
                Welcome, {username}
              </p>
            )}
          </div>

          <a
            href="/"
            className="rounded-xl border border-emerald-200 bg-white px-5 py-3 text-sm font-semibold text-emerald-700 shadow-sm hover:bg-emerald-50"
          >
            ← Back to Home
          </a>

        </div>

        {/* Error */}
        {error && (
          <div className="mb-6 rounded-2xl border border-red-200 bg-red-50 p-5 text-red-700">
            <p className="font-semibold">Unable to load history</p>
            <p className="mt-1 text-sm">{error}</p>

            {error.toLowerCase().includes("log in") ||
            error.toLowerCase().includes("session") ? (
              <a
                href="/login"
                className="mt-3 inline-block font-semibold underline"
              >
                Go to Login →
              </a>
            ) : (
              <button
                onClick={fetchHistory}
                className="mt-3 font-semibold underline"
              >
                Try Again
              </button>
            )}
          </div>
        )}

        {/* Statistics */}
        <div className="mb-8 grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">

          <StatCard
            icon="📊"
            title="Total Activities"
            value={records.length}
          />

          <StatCard
            icon="🩺"
            title="Health Assessments"
            value={symptomCount}
          />

          <StatCard
            icon="🔐"
            title="Login Records"
            value={loginCount}
          />

          <StatCard
            icon="📋"
            title="Other Activities"
            value={activityCount}
          />

        </div>

        {/* History Section */}
        <section className="rounded-3xl border border-emerald-100 bg-white p-5 shadow-lg sm:p-8">

          <div className="mb-6 flex flex-wrap items-center justify-between gap-4">

            <div>
              <h2 className="text-2xl font-bold text-slate-800">
                Recent Activities
              </h2>

              <p className="mt-1 text-sm text-slate-500">
                Your personal healthcare activity timeline
              </p>
            </div>

            <button
              onClick={fetchHistory}
              disabled={loading}
              className="rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 disabled:opacity-50"
            >
              ↻ Refresh
            </button>

          </div>

          {/* Search */}
          <div className="mb-5">

            <input
              type="text"
              placeholder="Search activities, symptoms or results..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none focus:border-emerald-400 focus:ring-2 focus:ring-emerald-100"
            />

          </div>

          {/* Filters */}
          <div className="mb-7 flex flex-wrap gap-2">

            {["All", "Symptom Analysis", "Login", "Medical Report Analysis", "AI Chatbot"].map(
              (item) => (
                <button
                  key={item}
                  onClick={() => setFilter(item)}
                  className={`rounded-full px-4 py-2 text-sm font-semibold transition ${
                    filter === item
                      ? "bg-emerald-600 text-white"
                      : "bg-emerald-50 text-emerald-700 hover:bg-emerald-100"
                  }`}
                >
                  {item}
                </button>
              )
            )}

          </div>

          {/* Loading */}
          {loading ? (
            <div className="py-16 text-center">
              <div className="mx-auto mb-4 h-10 w-10 animate-spin rounded-full border-4 border-emerald-200 border-t-emerald-600" />

              <p className="font-medium text-slate-500">
                Loading your health history...
              </p>
            </div>
          ) : (

            /* Records */
            <div className="space-y-4">

              {filteredRecords.length > 0 ? (
                filteredRecords.map((record) => (
                  <div
                    key={record.id}
                    className="flex flex-col gap-4 rounded-2xl border border-slate-100 bg-slate-50 p-5 transition hover:border-emerald-200 hover:bg-emerald-50/40 sm:flex-row sm:items-start"
                  >

                    <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-white text-2xl shadow-sm">
                      {getIcon(record.type)}
                    </div>

                    <div className="min-w-0 flex-1">

                      <div className="mb-2 flex flex-wrap items-center gap-3">

                        <h3 className="font-bold text-slate-800">
                          {record.type}
                        </h3>

                        <span
                          className={`rounded-full px-3 py-1 text-xs font-semibold ${getBadge(record.type)}`}
                        >
                          {record.type}
                        </span>

                      </div>

                      <p className="break-words text-sm leading-6 text-slate-600">
                        {record.details || "No additional details available."}
                      </p>

                      {record.result && (
                        <p className="mt-2 break-words text-sm font-medium text-emerald-700">
                          Result: {record.result}
                        </p>
                      )}

                      <p className="mt-3 text-xs text-slate-400">
                        🕒 {formatDate(record.date)}
                      </p>

                    </div>

                  </div>
                ))
              ) : (
                <div className="rounded-2xl border border-dashed border-emerald-200 bg-emerald-50/40 py-16 text-center">

                  <div className="mb-4 text-5xl">📂</div>

                  <h3 className="text-lg font-bold text-slate-700">
                    No history records found
                  </h3>

                  <p className="mt-2 text-sm text-slate-500">
                    Your health activities will appear here when available.
                  </p>

                </div>
              )}

            </div>
          )}

        </section>

        {/* Footer */}
        <p className="mt-8 text-center text-xs text-slate-400">
          MedAssist AI · Your healthcare activity history
        </p>

      </div>
    </main>
  );
}

function StatCard({
  icon,
  title,
  value,
}: {
  icon: string;
  title: string;
  value: number;
}) {
  return (
    <div className="rounded-2xl border border-emerald-100 bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-md">

      <div className="mb-4 flex h-12 w-12 items-center justify-center rounded-xl bg-emerald-50 text-2xl">
        {icon}
      </div>

      <p className="text-sm font-medium text-slate-500">
        {title}
      </p>

      <p className="mt-2 text-3xl font-bold text-slate-800">
        {value}
      </p>

    </div>
  );
}
