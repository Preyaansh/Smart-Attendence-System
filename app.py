from flask import (
    Flask,
    render_template,
    jsonify,
    request
)

import sqlite3

from database import (
    initialize_database,
    register_student
)

import os
import face_recognition

app = Flask(__name__)

initialize_database()
app = Flask(__name__)

initialize_database()

@app.route("/api/register", methods=["POST"])

def register_api():

    name = request.form.get("name")

    image = request.files.get("image")

    if not name or not image:

        return jsonify({
            "message": "Name or image missing"
        })

    image_path = f"known_faces/{name}.jpg"

    image.save(image_path)

    # Validate face exists
    loaded_image = face_recognition.load_image_file(
        image_path
    )

    encodings = face_recognition.face_encodings(
        loaded_image
    )

    if len(encodings) == 0:

        os.remove(image_path)

        return jsonify({
            "message": "No face detected"
        })

    success = register_student(name)

    if success:

        return jsonify({
            "message": "Student registered successfully"
        })

    else:

        return jsonify({
            "message": "Student already exists"
        })
    
@app.route("/api/attendance")

def attendance_api():

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM attendance
        ORDER BY timestamp DESC
    """)

    records = cursor.fetchall()

    conn.close()

    attendance_data = []

    for record in records:

        attendance_data.append({
            "id": record[0],
            "name": record[1],
            "timestamp": record[2]
        })

    return jsonify(attendance_data)

@app.route("/")

def home():

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM attendance
        ORDER BY timestamp DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        records=records
    )


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000, debug=True)