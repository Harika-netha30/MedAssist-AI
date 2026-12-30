import os
import sqlite3
from contextlib import contextmanager
from dotenv import load_dotenv

load_dotenv()

DB_NAME = os.getenv("SQLITE_DB_PATH", "medassist.db")
DATABASE_URL = os.getenv("DATABASE_URL", "").strip()

_pg_pool = None


def is_postgres() -> bool:
    return bool(DATABASE_URL and DATABASE_URL.startswith(("postgres://", "postgresql://")))


def _get_pg_pool():
    global _pg_pool
    if _pg_pool is None:
        from psycopg2.pool import ThreadedConnectionPool

        dsn = DATABASE_URL
        if dsn.startswith("postgres://"):
            dsn = "postgresql://" + dsn[len("postgres://"):]

        _pg_pool = ThreadedConnectionPool(
            minconn=1,
            maxconn=10,
            dsn=dsn,
        )
    return _pg_pool


@contextmanager
def get_db_connection():
    """Yield a database connection (PostgreSQL pool or SQLite) and ensure cleanup."""
    if is_postgres():
        pool = _get_pg_pool()
        conn = pool.getconn()
        try:
            yield conn
        finally:
            pool.putconn(conn)
    else:
        conn = sqlite3.connect(DB_NAME, check_same_thread=False)
        try:
            yield conn
        finally:
            conn.close()


def adapt_query(query: str) -> str:
    """Convert SQLite '?' placeholders to PostgreSQL '%s' when using PostgreSQL."""
    if is_postgres():
        return query.replace("?", "%s")
    return query
