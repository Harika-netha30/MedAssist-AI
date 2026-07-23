
import sqlite3
from datetime import datetime


DB_NAME = "medassist.db"


def create_database():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()


    # Create table if it does not exist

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


    # Check existing table columns

    cursor.execute(
        "PRAGMA table_info(assessments)"
    )

    columns = [
        column[1]
        for column in cursor.fetchall()
    ]


    # Add username column to old database

    if "username" not in columns:

        cursor.execute("""
            ALTER TABLE assessments
            ADD COLUMN username TEXT
        """)


    connection.commit()
    connection.close()


def save_assessment(
    username,
    symptoms,
    disease,
    risk
):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()


    symptoms_text = ", ".join(
        symptoms
    )


    current_date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


    cursor.execute("""
        INSERT INTO assessments
        (username, symptoms, disease, risk_level, date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        username,
        symptoms_text,
        disease,
        risk,
        current_date
    ))


    connection.commit()
    connection.close()


def get_assessments(username):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()


    cursor.execute("""
        SELECT
            id,
            username,
            symptoms,
            disease,
            risk_level,
            date

        FROM assessments

        WHERE username = ?

        ORDER BY id DESC
    """, (
        username,
    ))


    data = cursor.fetchall()


    connection.close()


    return data

