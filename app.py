
import os
import csv
import io

import cv2
import numpy as np

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    jsonify,
    Response
)

from config import Config
from database import (
    initialize_database,
    add_student,
    get_all_students,
    get_student,
    delete_student,
    get_attendance_history,
    get_dashboard_statistics,
    get_connection
)

from face_engine import FaceEngine
from attendance_service import mark_attendance


app = Flask(__name__)
app.config.from_object(Config)

face_engine = FaceEngine()

initialize_database()


@app.route("/")
def dashboard():
    stats = get_dashboard_statistics()

    connection = get_connection()

    try:
        recent = connection.execute("""
            SELECT
                s.name,
                s.roll_number,
                a.attendance_date,
                a.attendance_time,
                a.status
            FROM attendance a
            JOIN students s ON s.id = a.student_id
            ORDER BY a.id DESC
            LIMIT 5
        """).fetchall()

    finally:
        connection.close()

    return render_template(
        "dashboard.html",
        stats=stats,
        recent=recent
    )


@app.route("/students", methods=["GET", "POST"])
def students():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        roll_number = request.form.get("roll_number", "").strip()
        department = request.form.get("department", "CSE").strip()
        email = request.form.get("email", "").strip()

        if not name or not roll_number:
            flash("Name and roll number are required.", "error")
        else:
            try:
                add_student(
                    name,
                    roll_number,
                    department,
                    email
                )
                flash("Student registered successfully.", "success")

            except Exception:
                flash("Could not register student. Check the roll number.", "error")

        return redirect(url_for("students"))

    return render_template(
        "students.html",
        students=get_all_students()
    )


@app.route("/students/delete/<int:student_id>", methods=["POST"])
def remove_student(student_id):
    delete_student(student_id)
    flash("Student record deleted.", "success")
    return redirect(url_for("students"))


@app.route("/live")
def live_attendance():
    return render_template("live.html")
    
@app.route("/students/<int:student_id>/capture")
def capture_student_face(student_id):
    student = get_student(student_id)

    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("students"))

    return render_template(
        "face_capture.html",
        student=student
    )


@app.route(
    "/api/students/<int:student_id>/face-samples",
    methods=["POST"]
)
def save_student_face_sample(student_id):
    student = get_student(student_id)

    if student is None:
        return jsonify({
            "success": False,
            "message": "Student not found."
        }), 404

    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "Camera image is missing."
        }), 400

    image_bytes = request.files["image"].read()

    if not image_bytes:
        return jsonify({
            "success": False,
            "message": "Empty image received."
        }), 400

    image_array = cv2.imdecode(
        np.frombuffer(image_bytes, dtype=np.uint8),
        cv2.IMREAD_COLOR
    )

    if image_array is None:
        return jsonify({
            "success": False,
            "message": "Invalid camera image."
        }), 400

    success, message = face_engine.save_face_sample(
        student_id,
        image_array
    )

    return jsonify({
        "success": success,
        "message": message
    }), (200 if success else 400)


@app.route("/api/recognise", methods=["POST"])
def recognise():
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "Camera image is missing."
        }), 400

    file = request.files["image"]

    image_bytes = file.read()

    image_array = cv2.imdecode(
        __import__("numpy").frombuffer(
            image_bytes,
            dtype="uint8"
        ),
        cv2.IMREAD_COLOR
    )

    if image_array is None:
        return jsonify({
            "success": False,
            "message": "Invalid camera image."
        }), 400

    student_id, message = face_engine.recognise_face(
        image_array
    )

    if student_id is None:
        return jsonify({
            "success": False,
            "message": message
        })

    student = get_student(student_id)

    if student is None:
        return jsonify({
            "success": False,
            "message": "Student record not found."
        })

    result = mark_attendance(student_id)

    return jsonify({
        "success": result["success"],
        "message": result["message"],
        "student": student["name"],
        "roll_number": student["roll_number"]
    })


@app.route("/history")
def history():
    records = get_attendance_history()

    return render_template(
        "history.html",
        records=records
    )


@app.route("/reports")
def reports():
    connection = get_connection()

    try:
        monthly = connection.execute("""
            SELECT
                strftime('%Y-%m', attendance_date) AS month,
                COUNT(*) AS total
            FROM attendance
            GROUP BY month
            ORDER BY month
        """).fetchall()

    finally:
        connection.close()

    return render_template(
        "reports.html",
        monthly=monthly
    )


@app.route("/export")
def export_attendance():
    records = get_attendance_history()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Student Name",
        "Roll Number",
        "Date",
        "Time",
        "Status"
    ])

    for record in records:
        writer.writerow([
            record["name"],
            record["roll_number"],
            record["attendance_date"],
            record["attendance_time"],
            record["status"]
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=attendance_report.csv"
        }
    )


@app.route("/api/train", methods=["POST"])
def train():
    success, message = face_engine.train_model()

    return jsonify({
        "success": success,
        "message": message
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
