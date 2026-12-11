
from datetime import datetime

from database import get_connection


def mark_attendance(student_id):
    connection = get_connection()

    try:
        today = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")

        existing = connection.execute("""
            SELECT id
            FROM attendance
            WHERE student_id = ?
            AND attendance_date = ?
        """, (student_id, today)).fetchone()

        if existing:
            return {
                "success": False,
                "message": "Attendance already marked for today."
            }

        connection.execute("""
            INSERT INTO attendance (
                student_id,
                attendance_date,
                attendance_time,
                status
            )
            VALUES (?, ?, ?, ?)
        """, (
            student_id,
            today,
            current_time,
            "Present"
        ))

        connection.commit()

        return {
            "success": True,
            "message": "Attendance marked successfully."
        }

    finally:
        connection.close()
