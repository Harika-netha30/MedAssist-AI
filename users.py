import os
import hmac
import secrets
import hashlib
from datetime import datetime, timedelta
from db_config import get_db_connection, adapt_query, is_postgres

HASH_PREFIX = "pbkdf2_sha256$"
PBKDF2_ITERATIONS = 260000


def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    dk = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        PBKDF2_ITERATIONS,
    )
    return f"{HASH_PREFIX}{salt}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    if stored_hash.startswith(HASH_PREFIX):
        try:
            _, rest = stored_hash.split(HASH_PREFIX, 1)
            salt, expected_hex = rest.split("$", 1)
            dk = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                bytes.fromhex(salt),
                PBKDF2_ITERATIONS,
            )
            return hmac.compare_digest(dk.hex(), expected_hex)
        except Exception:
            return False
    # Legacy plaintext fallback (automatically upgraded on successful login)
    return hmac.compare_digest(password.encode("utf-8"), stored_hash.encode("utf-8"))


def create_users_table():
    with get_db_connection() as conn:
        cursor = conn.cursor()

        if is_postgres():
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    login_count INTEGER DEFAULT 0
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS login_history (
                    id SERIAL PRIMARY KEY,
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
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_login_history_username ON login_history (username)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_sessions_expires ON user_sessions (expires_at)")
        else:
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


def register_user(username: str, password: str) -> bool:
    hashed = hash_password(password)
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                adapt_query("""
                    INSERT INTO users (username, password, login_count)
                    VALUES (?, ?, 0)
                """),
                (username, hashed),
            )
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            # IntegrityError / UniqueViolation
            err_name = type(e).__name__.lower()
            if "integrity" in err_name or "unique" in err_name or "duplicate" in str(e).lower():
                return False
            raise


def login_user(username: str, password: str):
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            adapt_query("""
                SELECT id, username, password, login_count
                FROM users
                WHERE username = ?
            """),
            (username,),
        )
        user = cursor.fetchone()

        if not user or not verify_password(password, user[2]):
            return None

        # Upgrade legacy plaintext password hash transparently
        if not str(user[2]).startswith(HASH_PREFIX):
            upgraded_hash = hash_password(password)
            cursor.execute(
                adapt_query("UPDATE users SET password = ? WHERE id = ?"),
                (upgraded_hash, user[0]),
            )

        cursor.execute(
            adapt_query("""
                UPDATE users
                SET login_count = login_count + 1
                WHERE username = ?
            """),
            (username,),
        )

        login_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            adapt_query("""
                INSERT INTO login_history (username, login_time)
                VALUES (?, ?)
            """),
            (username, login_time),
        )

        conn.commit()
        return user


def create_session(username: str) -> str:
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    created_at = datetime.now()
    expires_at = created_at + timedelta(days=7)

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            adapt_query("""
                INSERT INTO user_sessions
                (token_hash, username, created_at, expires_at)
                VALUES (?, ?, ?, ?)
            """),
            (
                token_hash,
                username,
                created_at.strftime("%Y-%m-%d %H:%M:%S"),
                expires_at.strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        conn.commit()

    return token


def get_session_user(token: str):
    if not token:
        return None

    token_hash = hashlib.sha256(token.encode()).hexdigest()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            adapt_query("""
                SELECT username
                FROM user_sessions
                WHERE token_hash = ? AND expires_at > ?
            """),
            (token_hash, now),
        )
        result = cursor.fetchone()

    return result[0] if result else None


def delete_session(token: str):
    if not token:
        return

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            adapt_query("""
                DELETE FROM user_sessions
                WHERE token_hash = ?
            """),
            (token_hash,),
        )
        conn.commit()


def get_login_count(username: str) -> int:
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            adapt_query("SELECT login_count FROM users WHERE username = ?"),
            (username,),
        )
        result = cursor.fetchone()
    return result[0] if result else 0


def get_login_history(username: str):
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            adapt_query("""
                SELECT id, login_time
                FROM login_history
                WHERE username = ?
                ORDER BY id DESC
            """),
            (username,),
        )
        return cursor.fetchall()



def get_all_users():
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(adapt_query("SELECT id, username, login_count FROM users ORDER BY id DESC"))
        return cursor.fetchall()


def get_login_history(username=None):
    with get_db_connection() as conn:
        cursor = conn.cursor()
        if username:
            cursor.execute(adapt_query("SELECT id, login_time FROM login_history WHERE username = ? ORDER BY id DESC"), (username,))
        else:
            cursor.execute(adapt_query("SELECT username, login_time FROM login_history ORDER BY id DESC"))
        return cursor.fetchall()
