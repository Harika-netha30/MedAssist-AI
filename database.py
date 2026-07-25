import sqlite3
from datetime import datetime


DB_NAME = "medassist.db"


# =====================================================
# CREATE DATABASE
# =====================================================

def create_database():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()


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


    connection.commit()

    connection.close()


# =====================================================
# SAVE ASSESSMENT
# =====================================================

def save_assessment(

    username,

    symptoms,

    disease,

    risk

):

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()


    # ---------------------------------------------
    # CORRECTLY CONVERT SYMPTOMS TO TEXT
    # ---------------------------------------------

    if isinstance(symptoms, list):

        symptoms_text = ", ".join(

            str(symptom).strip()

            for symptom in symptoms

            if str(symptom).strip()

        )


    else:

        symptoms_text = str(

            symptoms

        ).strip()


    # ---------------------------------------------
    # CORRECTLY CONVERT DISEASE / RESULT
    # ---------------------------------------------

    if isinstance(disease, tuple):

        disease_text = str(

            disease[0]

        ).strip()


        if len(disease) > 1:

            risk_text = str(

                disease[1]

            ).strip()

        else:

            risk_text = str(

                risk

            ).strip()


    else:

        disease_text = str(

            disease

        ).strip()


        risk_text = str(

            risk

        ).strip()


    current_date = datetime.now().strftime(

        "%Y-%m-%d %H:%M:%S"

    )


    cursor.execute(

        """

        INSERT INTO assessments

        (

            username,

            symptoms,

            disease,

            risk_level,

            date

        )

        VALUES (?, ?, ?, ?, ?)

        """,

        (

            username,

            symptoms_text,

            disease_text,

            risk_text,

            current_date

        )

    )


    connection.commit()

    connection.close()


# =====================================================
# GET ASSESSMENTS
# =====================================================

def get_assessments(username):

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()


    cursor.execute(

        """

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

        """,

        (

            username,

        )

    )


    data = cursor.fetchall()


    connection.close()


    return data
