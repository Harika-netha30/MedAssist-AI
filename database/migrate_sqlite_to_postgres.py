"""Safe, idempotent migration script from local SQLite (medassist.db) to Supabase PostgreSQL."""

import os
import sys
import sqlite3
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from users import hash_password, HASH_PREFIX

load_dotenv(ROOT_DIR / ".env")


def migrate():
    database_url = os.getenv("DATABASE_URL", "").strip()
    sqlite_path = os.getenv("SQLITE_DB_PATH", str(ROOT_DIR / "medassist.db"))

    if not database_url:
        print("ERROR: DATABASE_URL is not set. Set it in .env or environment variables.")
        sys.exit(1)

    if not os.path.exists(sqlite_path):
        print(f"ERROR: SQLite database not found at {sqlite_path}")
        sys.exit(1)

    if database_url.startswith("postgres://"):
        database_url = "postgresql://" + database_url[len("postgres://"):]

    import psycopg2

    schema_file = ROOT_DIR / "database" / "schema_postgres.sql"
    sqlite_conn = sqlite3.connect(sqlite_path)
    pg_conn = psycopg2.connect(database_url)

    try:
        s_cur = sqlite_conn.cursor()
        p_cur = pg_conn.cursor()

        # 1. Apply PostgreSQL schema
        p_cur.execute(schema_file.read_text(encoding="utf-8"))
        pg_conn.commit()
        print("PostgreSQL schema verified.")

        # 2. Migrate users (hashing any legacy plaintext passwords)
        s_cur.execute("SELECT id, username, password, login_count FROM users")
        users_rows = s_cur.fetchall()
        for uid, username, password, login_count in users_rows:
            safe_pw = password if str(password).startswith(HASH_PREFIX) else hash_password(str(password))
            p_cur.execute(
                """
                INSERT INTO users (id, username, password, login_count)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (username) DO NOTHING
                """,
                (uid, username, safe_pw, login_count or 0),
            )

        # 3. Migrate login_history
        s_cur.execute("SELECT id, username, login_time FROM login_history")
        login_rows = s_cur.fetchall()
        for lid, username, login_time in login_rows:
            p_cur.execute(
                """
                INSERT INTO login_history (id, username, login_time)
                VALUES (%s, %s, %s)
                ON CONFLICT (id) DO NOTHING
                """,
                (lid, username, login_time),
            )

        # 4. Migrate user_sessions
        s_cur.execute("SELECT token_hash, username, created_at, expires_at FROM user_sessions")
        session_rows = s_cur.fetchall()
        for token_hash, username, created_at, expires_at in session_rows:
            p_cur.execute(
                """
                INSERT INTO user_sessions (token_hash, username, created_at, expires_at)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (token_hash) DO NOTHING
                """,
                (token_hash, username, created_at, expires_at),
            )

        # 5. Migrate assessments
        s_cur.execute("SELECT id, username, symptoms, disease, risk_level, date FROM assessments")
        assessment_rows = s_cur.fetchall()
        for aid, username, symptoms, disease, risk_level, date in assessment_rows:
            p_cur.execute(
                """
                INSERT INTO assessments (id, username, symptoms, disease, risk_level, date)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
                """,
                (aid, username, symptoms, disease, risk_level, date),
            )

        # 6. Migrate activity_history
        s_cur.execute("SELECT id, username, activity_type, details, result, date FROM activity_history")
        activity_rows = s_cur.fetchall()
        for act_id, username, activity_type, details, result, date in activity_rows:
            p_cur.execute(
                """
                INSERT INTO activity_history (id, username, activity_type, details, result, date)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
                """,
                (act_id, username, activity_type, details, result, date),
            )

        # 7. Reset SERIAL sequences
        for table in ("users", "login_history", "assessments", "activity_history"):
            p_cur.execute(
                f"SELECT setval(pg_get_serial_sequence('{table}', 'id'), COALESCE((SELECT MAX(id) FROM {table}), 1), true)"
            )

        pg_conn.commit()

        # 8. Verify row counts
        print("\nMigration Verification:")
        for table in ("users", "login_history", "user_sessions", "assessments", "activity_history"):
            s_count = s_cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            p_cur.execute(f"SELECT COUNT(*) FROM {table}")
            p_count = p_cur.fetchone()[0]
            status = "OK" if p_count >= s_count else "MISMATCH"
            print(f"  {table}: SQLite={s_count}, PostgreSQL={p_count} [{status}]")

    finally:
        sqlite_conn.close()
        pg_conn.close()


if __name__ == "__main__":
    migrate()
