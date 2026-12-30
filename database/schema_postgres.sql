-- MedAssist AI - Supabase PostgreSQL Schema
-- Run this in Supabase SQL Editor or via migrate_sqlite_to_postgres.py

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    login_count INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS login_history (
    id SERIAL PRIMARY KEY,
    username TEXT NOT NULL,
    login_time TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS user_sessions (
    token_hash TEXT PRIMARY KEY,
    username TEXT NOT NULL,
    created_at TEXT NOT NULL,
    expires_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS assessments (
    id SERIAL PRIMARY KEY,
    username TEXT,
    symptoms TEXT,
    disease TEXT,
    risk_level TEXT,
    date TEXT
);

CREATE TABLE IF NOT EXISTS activity_history (
    id SERIAL PRIMARY KEY,
    username TEXT NOT NULL,
    activity_type TEXT NOT NULL,
    details TEXT,
    result TEXT,
    date TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_login_history_username ON login_history (username);
CREATE INDEX IF NOT EXISTS idx_user_sessions_expires ON user_sessions (expires_at);
CREATE INDEX IF NOT EXISTS idx_assessments_username ON assessments (username);
CREATE INDEX IF NOT EXISTS idx_activity_username ON activity_history (username);

-- Enable Row Level Security (RLS) so browser clients using the publishable key
-- cannot directly read or mutate private user tables.
-- All privileged backend operations connect via DATABASE_URL / service role.
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE login_history ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE assessments ENABLE ROW LEVEL SECURITY;
ALTER TABLE activity_history ENABLE ROW LEVEL SECURITY;
