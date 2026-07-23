import sqlite3

connection = sqlite3.connect("medassist.db")

cursor = connection.cursor()

cursor.execute(
    "PRAGMA table_info(assessments)"
)

columns = [
    column[1]
    for column in cursor.fetchall()
]

print("Existing columns:", columns)


if "username" not in columns:

    cursor.execute("""
        ALTER TABLE assessments
        ADD COLUMN username TEXT
    """)

    print("username column added successfully!")

else:

    print("username column already exists!")


connection.commit()

connection.close()