import sqlite3
import hashlib
from datetime import datetime


DB_NAME = "medassist.db"


# =====================================================
# DATABASE CONNECTION
# =====================================================

def get_connection():

    return sqlite3.connect(

        DB_NAME

    )


# =====================================================
# CREATE USERS TABLE
# =====================================================

def create_users_table():

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL

        )
        """

    )


    cursor.execute(

        "PRAGMA table_info(users)"

    )


    columns = [

        column[1]

        for column in cursor.fetchall()

    ]


    if "login_count" not in columns:

        cursor.execute(

            """
            ALTER TABLE users

            ADD COLUMN login_count INTEGER DEFAULT 0

            """

        )


    cursor.execute(

        """
        CREATE TABLE IF NOT EXISTS login_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT,

            login_time TEXT

        )

        """

    )


    connection.commit()

    connection.close()


# =====================================================
# HASH PASSWORD
# =====================================================

def hash_password(password):

    return hashlib.sha256(

        password.encode()

    ).hexdigest()


# =====================================================
# REGISTER USER
# =====================================================

def register_user(username, password):

    connection = get_connection()

    cursor = connection.cursor()


    try:

        cursor.execute(

            """
            INSERT INTO users

            (

                username,

                password,

                login_count

            )

            VALUES (?, ?, 0)

            """,

            (

                username,

                hash_password(password)

            )

        )


        connection.commit()

        result = True


    except sqlite3.IntegrityError:

        result = False


    connection.close()


    return result


# =====================================================
# LOGIN USER
# =====================================================

def login_user(username, password):

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        SELECT

            id,

            username,

            password,

            login_count

        FROM users

        WHERE username = ?

        AND password = ?

        """,

        (

            username,

            hash_password(password)

        )

    )


    user = cursor.fetchone()


    if user:

        cursor.execute(

            """
            UPDATE users

            SET login_count = login_count + 1

            WHERE username = ?

            """,

            (

                username,

            )

        )


        cursor.execute(

            """
            INSERT INTO login_history

            (

                username,

                login_time

            )

            VALUES (?, ?)

            """,

            (

                username,

                datetime.now().strftime(

                    "%Y-%m-%d %H:%M:%S"

                )

            )

        )


        connection.commit()


    connection.close()


    return user


# =====================================================
# GET LOGIN COUNT
# =====================================================

def get_login_count(username):

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        SELECT login_count

        FROM users

        WHERE username = ?

        """,

        (

            username,

        )

    )


    result = cursor.fetchone()


    connection.close()


    if result:

        return result[0]


    return 0


# =====================================================
# GET ALL USERS
# =====================================================

def get_all_users():

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        SELECT

            id,

            username,

            login_count

        FROM users

        ORDER BY id DESC

        """

    )


    users = cursor.fetchall()


    connection.close()


    return users


# =====================================================
# GET LOGIN HISTORY
# =====================================================

def get_login_history():

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        SELECT

            username,

            login_time

        FROM login_history

        ORDER BY id DESC

        """

    )


    history = cursor.fetchall()


    connection.close()


    return history
