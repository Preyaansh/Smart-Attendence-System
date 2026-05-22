import cv2
from face_utils import recognize_faces
from attendance import mark_attendance
from database import (
    initialize_database,
    mark_attendance_db
)

frame_count = 0
cap = cv2.VideoCapture(0)

face_locations = []
names = []
distances = []

initialize_database()

while True:
    frame_count += 1

    ret, frame = cap.read()

    if frame_count % 3 == 0:

        face_locations, names, distances = recognize_faces(frame)

    for (top, right, bottom, left), name, distance in zip(
        face_locations,
        names,
        distances
    ):

        if name != "Unknown":
            mark_attendance_db(name)

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"{name} ({distance:.2f})",
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0,255,0),
            2
        )

    cv2.imshow("Smart Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()