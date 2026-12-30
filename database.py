from datetime import datetime
from db_config import get_db_connection, adapt_query, is_postgres


def get_connection():
    """Legacy helper for direct connection callers; prefer get_db_connection()."""
    if is_postgres():
        from db_config import _get_pg_pool
        return _get_pg_pool().getconn()
    import sqlite3
    from db_config import DB_NAME
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def create_database():
    with get_db_connection() as connection:
        cursor = connection.cursor()

        if is_postgres():
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS assessments (
                    id SERIAL PRIMARY KEY,
                    username TEXT,
                    symptoms TEXT,
                    disease TEXT,
                    risk_level TEXT,
                    date TEXT
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS activity_history (
                    id SERIAL PRIMARY KEY,
                    username TEXT NOT NULL,
                    activity_type TEXT NOT NULL,
                    details TEXT,
                    result TEXT,
                    date TEXT NOT NULL
                )
            """)
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_assessments_username ON assessments (username)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_activity_username ON activity_history (username)")
        else:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS assessments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT,
                    symptoms TEXT,
                    disease TEXT,
                    risk_level TEXT,
                    date TEXT
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS activity_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    activity_type TEXT NOT NULL,
                    details TEXT,
                    result TEXT,
                    date TEXT NOT NULL
                )
            """)
            cursor.execute("PRAGMA table_info(assessments)")
            columns = [column[1] for column in cursor.fetchall()]
            if "username" not in columns:
                cursor.execute("ALTER TABLE assessments ADD COLUMN username TEXT")

        connection.commit()


def save_assessment(username, symptoms, disease, risk):
    if isinstance(symptoms, list):
        symptoms_text = ", ".join(
            str(item).strip()
            for item in symptoms
            if str(item).strip()
        )
    else:
        symptoms_text = str(symptoms).strip()

    if isinstance(disease, tuple):
        disease_text = str(disease[0]).strip()
        risk_text = (
            str(disease[1]).strip()
            if len(disease) > 1
            else str(risk).strip()
        )
    else:
        disease_text = str(disease).strip()
        risk_text = str(risk).strip()

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            adapt_query("""
                INSERT INTO assessments
                (username, symptoms, disease, risk_level, date)
                VALUES (?, ?, ?, ?, ?)
            """),
            (username, symptoms_text, disease_text, risk_text, current_date),
        )
        connection.commit()


def get_assessments(username):
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            adapt_query("""
                SELECT id, username, symptoms, disease, risk_level, date
                FROM assessments
                WHERE username = ?
                ORDER BY id DESC
            """),
            (username,),
        )
        return cursor.fetchall()


def save_activity(username, activity_type, details="", result=""):
    if not username:
        return

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            adapt_query("""
                INSERT INTO activity_history
                (username, activity_type, details, result, date)
                VALUES (?, ?, ?, ?, ?)
            """),
            (username, activity_type, details, result, current_date),
        )
        connection.commit()


def get_activity_history(username):
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            adapt_query("""
                SELECT id, activity_type, details, result, date
                FROM activity_history
                WHERE username = ?
                ORDER BY id DESC
            """),
            (username,),
        )
        return cursor.fetchall()
