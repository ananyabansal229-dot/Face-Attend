
import sqlite3
from config import Config


def get_connection():
    connection = sqlite3.connect(Config.DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_number TEXT UNIQUE NOT NULL,
            department TEXT DEFAULT 'CSE',
            email TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            attendance_date TEXT NOT NULL,
            attendance_time TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Present',

            UNIQUE(student_id, attendance_date),

            FOREIGN KEY(student_id)
                REFERENCES students(id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


def add_student(name, roll_number, department="CSE", email=""):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO students
            (name, roll_number, department, email)
            VALUES (?, ?, ?, ?)
        """, (name, roll_number, department, email))

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_all_students():
    connection = get_connection()

    try:
        return connection.execute("""
            SELECT * FROM students
            ORDER BY name
        """).fetchall()

    finally:
        connection.close()


def get_student(student_id):
    connection = get_connection()

    try:
        return connection.execute("""
            SELECT * FROM students WHERE id = ?
        """, (student_id,)).fetchone()

    finally:
        connection.close()


def delete_student(student_id):
    connection = get_connection()

    try:
        connection.execute("""
            DELETE FROM students WHERE id = ?
        """, (student_id,))

        connection.commit()

    finally:
        connection.close()


def get_attendance_history():
    connection = get_connection()

    try:
        return connection.execute("""
            SELECT
                s.name,
                s.roll_number,
                a.attendance_date,
                a.attendance_time,
                a.status
            FROM attendance a
            JOIN students s
                ON s.id = a.student_id
            ORDER BY
                a.attendance_date DESC,
                a.attendance_time DESC
        """).fetchall()

    finally:
        connection.close()


def get_dashboard_statistics():
    connection = get_connection()

    try:
        total = connection.execute("""
            SELECT COUNT(*) FROM students
        """).fetchone()[0]

        present = connection.execute("""
            SELECT COUNT(*)
            FROM attendance
            WHERE attendance_date = DATE('now', 'localtime')
        """).fetchone()[0]

        rate = round((present / total) * 100, 1) if total else 0

        return {
            "total_students": total,
            "present_today": present,
            "attendance_rate": rate
        }

    finally:
        connection.close()
