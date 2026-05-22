import sqlite3
from datetime import datetime


def initialize_database():

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            timestamp TEXT
        )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )""")

    conn.commit()

    conn.close()


def mark_attendance_db(name):

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    today_date = datetime.now().strftime("%Y-%m-%d")

    # Check if already marked today
    cursor.execute("""
        SELECT * FROM attendance
        WHERE name = ?
    """, (name,))

    records = cursor.fetchall()

    already_marked = False

    for record in records:

        saved_timestamp = record[2]

        saved_date = saved_timestamp.split(" ")[0]

        if saved_date == today_date:

            already_marked = True
            break

    # Insert only if not already marked
    if not already_marked:

        current_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        cursor.execute("""
            INSERT INTO attendance (name, timestamp)
            VALUES (?, ?)
        """, (name, current_time))

        conn.commit()

        print(f"{name} marked present")

    conn.close()

def register_student(name):

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    try:

        cursor.execute("""
            INSERT INTO students (name)
            VALUES (?)
        """, (name,))

        conn.commit()

        success = True

    except Exception as e:

        print(e)

        success = False

    conn.close()

    return success