
import sqlite3
from datetime import datetime

DB_NAME = "medassist.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Existing symptom assessment history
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

    # General user activity history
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

    connection.commit()
    connection.close()


def save_assessment(username, symptoms, disease, risk):
    connection = get_connection()
    cursor = connection.cursor()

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

    cursor.execute("""
        INSERT INTO assessments
        (username, symptoms, disease, risk_level, date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        username,
        symptoms_text,
        disease_text,
        risk_text,
        current_date
    ))

    connection.commit()
    connection.close()


def get_assessments(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, username, symptoms, disease, risk_level, date
        FROM assessments
        WHERE username = ?
        ORDER BY id DESC
    """, (username,))

    data = cursor.fetchall()
    connection.close()

    return data


# Save general activity
def save_activity(username, activity_type, details="", result=""):
    if not username:
        return

    connection = get_connection()
    cursor = connection.cursor()

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO activity_history
        (username, activity_type, details, result, date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        username,
        activity_type,
        details,
        result,
        current_date
    ))

    connection.commit()
    connection.close()


# Retrieve activity history
def get_activity_history(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, activity_type, details, result, date
        FROM activity_history
        WHERE username = ?
        ORDER BY id DESC
    """, (username,))

    data = cursor.fetchall()
    connection.close()

    return data
