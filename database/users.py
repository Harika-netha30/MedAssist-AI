
import sqlite3
import secrets
import hashlib
from datetime import datetime, timedelta

DB_NAME = "medassist.db"


def create_users_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            login_count INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS login_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            login_time TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_sessions (
            token_hash TEXT PRIMARY KEY,
            username TEXT NOT NULL,
            created_at TEXT NOT NULL,
            expires_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def register_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (username, password, login_count)
            VALUES (?, ?, 0)
        """, (username, password))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, username, password, login_count
        FROM users
        WHERE username = ? AND password = ?
    """, (username, password))

    user = cursor.fetchone()

    if user:
        cursor.execute("""
            UPDATE users
            SET login_count = login_count + 1
            WHERE username = ?
        """, (username,))

        login_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO login_history (username, login_time)
            VALUES (?, ?)
        """, (username, login_time))

        conn.commit()

    conn.close()
    return user


def create_session(username):
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    created_at = datetime.now()
    expires_at = created_at + timedelta(days=7)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO user_sessions
        (token_hash, username, created_at, expires_at)
        VALUES (?, ?, ?, ?)
    """, (
        token_hash,
        username,
        created_at.strftime("%Y-%m-%d %H:%M:%S"),
        expires_at.strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    return token


def get_session_user(token):
    if not token:
        return None

    token_hash = hashlib.sha256(token.encode()).hexdigest()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT username
        FROM user_sessions
        WHERE token_hash = ? AND expires_at > ?
    """, (token_hash, now))

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None


def delete_session(token):
    if not token:
        return

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM user_sessions
        WHERE token_hash = ?
    """, (token_hash,))

    conn.commit()
    conn.close()


def get_login_count(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT login_count FROM users WHERE username = ?
    """, (username,))

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else 0


def get_login_history(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, login_time
        FROM login_history
        WHERE username = ?
        ORDER BY id DESC
    """, (username,))

    data = cursor.fetchall()
    conn.close()

    return data
