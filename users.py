import sqlite3
import hashlib


def create_users_table():

    connection = sqlite3.connect("medassist.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    connection.commit()

    connection.close()


def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def register_user(username, password):

    connection = sqlite3.connect(
        "medassist.db"
    )

    cursor = connection.cursor()

    hashed_password = hash_password(
        password
    )

    try:

        cursor.execute(
            """
            INSERT INTO users
            (username, password)
            VALUES (?, ?)
            """,
            (
                username,
                hashed_password
            )
        )

        connection.commit()

        result = True

    except sqlite3.IntegrityError:

        result = False

    connection.close()

    return result


def login_user(username, password):

    connection = sqlite3.connect(
        "medassist.db"
    )

    cursor = connection.cursor()

    hashed_password = hash_password(
        password
    )

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username = ?
        AND password = ?
        """,
        (
            username,
            hashed_password
        )
    )

    user = cursor.fetchone()

    connection.close()

    return user