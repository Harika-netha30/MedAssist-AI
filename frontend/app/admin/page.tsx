
"use client";

import { useEffect, useState } from "react";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

interface DashboardData {
  total_users: number;
  total_assessments: number;
  total_logins: number;
  active_sessions: number;
  total_activities: number;
  weekly_logins: { date: string; count: number }[];
  weekly_assessments: { date: string; count: number }[];
}

interface UserRecord {
  username: string;
  login_count: number;
  last_login: string | null;
}

interface LoginRecord {
  username: string;
  login_time: string;
}

interface UserData {
  users: UserRecord[];
  recent_logins: LoginRecord[];
}

export default function AdminPage() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [token, setToken] = useState("");
  const [data, setData] = useState<DashboardData | null>(null);
  const [userData, setUserData] = useState<UserData | null>(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [userError, setUserError] = useState("");
  const [search, setSearch] = useState("");

  async function loadDashboard(authToken: string) {
    setLoading(true);
    setError("");
    setUserError("");

    try {
      const response = await fetch(`${API_URL}/api/admin/overview`, {
        headers: {
          Authorization: `Bearer ${authToken}`,
        },
        cache: "no-store",
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.detail || "Unable to load dashboard.");
      }

      setData(result.data);
      setToken(authToken);

      sessionStorage.setItem("medassist_admin_token", authToken);

      // Load registered users and login history
      try {
        const usersResponse = await fetch(
          `${API_URL}/api/admin/users`,
          {
            headers: {
              Authorization: `Bearer ${authToken}`,
            },
            cache: "no-store",
          }
        );

        const usersResult = await usersResponse.json();

        if (!usersResponse.ok) {
          throw new Error(
            usersResult.detail || "Unable to load users."
          );
        }

        setUserData(usersResult.data);
        setUserError("");
      } catch (err) {
        setUserError(
          err instanceof Error
            ? err.message
            : "Unable to load user records."
        );
      }
    } catch (err) {
      sessionStorage.removeItem("medassist_admin_token");
      setToken("");
      setData(null);
      setUserData(null);

      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong."
      );
    } finally {
      setLoading(false);
    }
  }

  async function handleLogin(
    e: React.FormEvent<HTMLFormElement>
  ) {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API_URL}/api/admin/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ username, password }),
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(
          result.detail || "Invalid credentials."
        );
      }

      setPassword("");
      await loadDashboard(result.token);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Login failed."
      );
      setLoading(false);
    }
  }

  useEffect(() => {
    const savedToken = sessionStorage.getItem(
      "medassist_admin_token"
    );

    if (savedToken) {
      void loadDashboard(savedToken);
    }
  }, []);

  function logout() {
    sessionStorage.removeItem("medassist_admin_token");

    setToken("");
    setData(null);
    setUserData(null);
    setPassword("");
    setSearch("");
    setError("");
    setUserError("");
  }

  const cards = [
    {
      title: "Total Users",
      value: data?.total_users,
      icon: "👥",
    },
    {
      title: "Assessments",
      value: data?.total_assessments,
      icon: "🩺",
    },
    {
      title: "Total Logins",
      value: data?.total_logins,
      icon: "🔐",
    },
    {
      title: "Active Sessions",
      value: data?.active_sessions,
      icon: "🟢",
    },
    {
      title: "Total Activities",
      value: data?.total_activities,
      icon: "📊",
    },
  ];

  const filteredUsers =
    userData?.users.filter((user) =>
      user.username.toLowerCase().includes(search.toLowerCase())
    ) || [];

  if (!token || !data) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-[#eff8f3] px-5 py-10">
        <div className="w-full max-w-md rounded-3xl border border-emerald-100 bg-white p-8 shadow-xl shadow-emerald-900/5">
          <div className="mb-7 text-center">
            <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-emerald-100 text-3xl">
              🌿
            </div>

            <p className="text-sm font-semibold tracking-widest text-emerald-700">
              MEDASSIST AI
            </p>

            <h1 className="mt-2 text-3xl font-bold text-slate-800">
              Admin Portal
            </h1>

            <p className="mt-2 text-sm text-slate-500">
              Secure dashboard access
            </p>
          </div>

          <form onSubmit={handleLogin} className="space-y-5">
            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">
                Admin Username
              </label>

              <input
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-slate-800 outline-none transition focus:border-emerald-500 focus:ring-2 focus:ring-emerald-100"
                placeholder="Enter username"
              />
            </div>

            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">
                Password
              </label>

              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-slate-800 outline-none transition focus:border-emerald-500 focus:ring-2 focus:ring-emerald-100"
                placeholder="Enter password"
              />
            </div>

            {error && (
              <p className="rounded-xl bg-red-50 p-3 text-sm text-red-600">
                {error}
              </p>
            )}

            <button
              type="submit"
              disabled={loading}
              className="w-full rounded-xl bg-emerald-700 py-3.5 font-semibold text-white transition hover:bg-emerald-800 disabled:opacity-60"
            >
              {loading ? "Please wait..." : "Sign In →"}
            </button>
          </form>

          <p className="mt-7 text-center text-xs text-slate-400">
            MedAssist AI · Authorized administrators only
          </p>
        </div>
      </main>
    );
  }

  const maxLogins = Math.max(
    1,
    ...data.weekly_logins.map((item) => item.count)
  );

  const maxAssessments = Math.max(
    1,
    ...data.weekly_assessments.map((item) => item.count)
  );

  return (
    <main className="min-h-screen bg-[#f2f8f5] text-slate-800">
      {/* Header */}
      <header className="border-b border-emerald-100 bg-white px-6 py-5 md:px-10">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-emerald-100 text-2xl">
              🌿
            </div>

            <div>
              <h1 className="text-xl font-bold text-emerald-900">
                MedAssist AI
              </h1>
              <p className="text-xs text-slate-500">
                Administration Panel
              </p>
            </div>
          </div>

          <button
            onClick={logout}
            className="rounded-xl border border-red-100 px-4 py-2 text-sm font-semibold text-red-600 transition hover:bg-red-50"
          >
            Logout ↗
          </button>
        </div>
      </header>

      <section className="mx-auto max-w-7xl px-6 py-10 md:px-10">
        {/* Welcome */}
        <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-sm font-medium text-emerald-700">
              OVERVIEW
            </p>

            <h2 className="mt-2 text-3xl font-bold tracking-tight">
              Welcome back, Admin 👋
            </h2>

            <p className="mt-2 text-slate-500">
              Monitor platform usage and system activity.
            </p>
          </div>

          <button
            onClick={() => loadDashboard(token)}
            disabled={loading}
            className="rounded-xl bg-white px-4 py-2.5 text-sm font-semibold text-emerald-800 shadow-sm ring-1 ring-emerald-100 hover:bg-emerald-50 disabled:opacity-60"
          >
            {loading ? "Refreshing..." : "↻ Refresh"}
          </button>
        </div>

        {error && (
          <p className="mb-5 rounded-xl bg-red-50 p-3 text-sm text-red-600">
            {error}
          </p>
        )}

        {/* Statistics */}
        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {cards.map((card) => (
            <div
              key={card.title}
              className="rounded-2xl border border-emerald-100 bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-md"
            >
              <div className="flex items-center justify-between">
                <p className="text-sm font-medium text-slate-500">
                  {card.title}
                </p>

                <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-emerald-50 text-xl">
                  {card.icon}
                </span>
              </div>

              <p className="mt-5 text-3xl font-bold text-slate-800">
                {card.value ?? 0}
              </p>

              <p className="mt-2 text-xs text-emerald-700">
                Platform statistics
              </p>
            </div>
          ))}
        </div>

        {/* Weekly Charts */}
        <div className="mt-10 grid gap-6 lg:grid-cols-2">
          <ChartCard
            title="Weekly Login Activity"
            subtitle="Login count over the last seven days"
            items={data.weekly_logins}
            max={maxLogins}
          />

          <ChartCard
            title="Weekly Assessments"
            subtitle="Assessment count over the last seven days"
            items={data.weekly_assessments}
            max={maxAssessments}
          />
        </div>

        {/* Registered Users */}
        <div className="mt-10 rounded-2xl border border-emerald-100 bg-white p-6 shadow-sm">
          <div className="mb-5 flex flex-wrap items-center justify-between gap-4">
            <div>
              <h3 className="text-xl font-bold text-slate-800">
                Registered Users 👥
              </h3>

              <p className="mt-1 text-sm text-slate-500">
                Account overview and login statistics.
              </p>
            </div>

            <span className="rounded-full bg-emerald-50 px-4 py-2 text-sm font-semibold text-emerald-800">
              {userData?.users.length ?? 0} Users
            </span>
          </div>

          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search users by username..."
            className="mb-5 w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm outline-none focus:border-emerald-500 focus:ring-2 focus:ring-emerald-100"
          />

          {userError && (
            <p className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">
              {userError}
            </p>
          )}

          <div className="overflow-x-auto">
            <table className="w-full min-w-[600px] text-left text-sm">
              <thead className="bg-emerald-50 text-emerald-900">
                <tr>
                  <th className="p-4">Username</th>
                  <th className="p-4">Login Count</th>
                  <th className="p-4">Last Login</th>
                </tr>
              </thead>

              <tbody>
                {filteredUsers.map((user, index) => (
                  <tr
                    key={`${user.username}-${index}`}
                    className="border-b border-slate-100 transition hover:bg-emerald-50/50"
                  >
                    <td className="p-4 font-semibold">
                      {user.username}
                    </td>

                    <td className="p-4">
                      {user.login_count}
                    </td>

                    <td className="p-4 text-slate-600">
                      {user.last_login || "No login recorded"}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {userData && filteredUsers.length === 0 && (
            <p className="p-6 text-center text-sm text-slate-500">
              No matching users found.
            </p>
          )}
        </div>

        {/* Recent Login History */}
        <div className="mt-6 rounded-2xl border border-emerald-100 bg-white p-6 shadow-sm">
          <div className="mb-5">
            <h3 className="text-xl font-bold text-slate-800">
              Recent Login History 🔐
            </h3>

            <p className="mt-1 text-sm text-slate-500">
              See which accounts logged in and when.
            </p>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full min-w-[500px] text-left text-sm">
              <thead className="bg-emerald-50 text-emerald-900">
                <tr>
                  <th className="p-4">Username</th>
                  <th className="p-4">Login Date & Time</th>
                </tr>
              </thead>

              <tbody>
                {userData?.recent_logins.map((login, index) => (
                  <tr
                    key={`${login.username}-${login.login_time}-${index}`}
                    className="border-b border-slate-100 transition hover:bg-emerald-50/50"
                  >
                    <td className="p-4 font-semibold">
                      {login.username}
                    </td>

                    <td className="p-4 text-slate-600">
                      {login.login_time}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {userData?.recent_logins.length === 0 && (
            <p className="p-6 text-center text-sm text-slate-500">
              No login history available.
            </p>
          )}
        </div>

        {/* Privacy */}
        <div className="mt-8 rounded-2xl border border-emerald-100 bg-white p-6">
          <h3 className="font-semibold text-slate-800">
            Privacy & Monitoring
          </h3>

          <p className="mt-2 text-sm leading-6 text-slate-500">
            This dashboard displays account-level information and
            platform usage statistics. It does not expose individual
            users&apos; passwords, symptoms, medical reports, diagnoses,
            or private chatbot conversations.
          </p>
        </div>

        <p className="mt-8 text-center text-xs text-slate-400">
          MedAssist AI · Admin Dashboard
        </p>
      </section>
    </main>
  );
}

function ChartCard({
  title,
  subtitle,
  items,
  max,
}: {
  title: string;
  subtitle: string;
  items: { date: string; count: number }[];
  max: number;
}) {
  return (
    <div className="rounded-2xl border border-emerald-100 bg-white p-6 shadow-sm">
      <h3 className="text-lg font-bold text-slate-800">
        {title}
      </h3>

      <p className="mt-1 text-sm text-slate-500">
        {subtitle}
      </p>

      {items.length === 0 ? (
        <div className="mt-8 rounded-xl bg-emerald-50 p-8 text-center text-sm text-slate-500">
          No activity recorded yet.
        </div>
      ) : (
        <div className="mt-8 flex h-48 items-end justify-around gap-3">
          {items.map((item, index) => (
            <div
              key={`${item.date}-${index}`}
              className="flex h-full flex-1 flex-col items-center justify-end gap-2"
            >
              <span className="text-xs font-semibold text-slate-600">
                {item.count}
              </span>

              <div
                className="w-full max-w-12 rounded-t-lg bg-emerald-500 transition-all"
                style={{
                  height: `${Math.max(
                    5,
                    (item.count / max) * 130
                  )}px`,
                }}
              />

              <span className="text-[10px] text-slate-400">
                {item.date?.slice(5) || ""}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
