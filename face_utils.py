import face_recognition
import cv2
import os


known_encodings = []
known_names = []

# Load all known faces
for filename in os.listdir("known_faces"):

    image_path = f"known_faces/{filename}"

    image = face_recognition.load_image_file(image_path)

    encodings = face_recognition.face_encodings(image)

    # Skip if no face found
    if len(encodings) > 0:

        encoding = encodings[0]

        known_encodings.append(encoding)

        # Remove file extension
        name = os.path.splitext(filename)[0]

        known_names.append(name)


def recognize_faces(frame):

    small_frame = cv2.resize(
        frame,
        (0, 0),
        fx=0.5,
        fy=0.5
    )

    rgb_frame = cv2.cvtColor(
        small_frame,
        cv2.COLOR_BGR2RGB
    )

    face_locations = face_recognition.face_locations(rgb_frame)

    face_encodings = face_recognition.face_encodings(
        rgb_frame,
        face_locations
    )

    names = []
    distances = []

    for face_encoding in face_encodings:

        face_distances = face_recognition.face_distance(
            known_encodings,
            face_encoding
        )

        name = "Unknown"

        if len(face_distances) > 0:

            best_match_index = face_distances.argmin()

            best_distance = face_distances[best_match_index]

            distances.append(best_distance)

            # Threshold
            if best_distance < 0.5:

                name = known_names[best_match_index]

                print(f"{name} recognized with distance: {best_distance}")
        else:
            distances.append(1.0)

        names.append(name)

    scaled_locations = []

    for (top, right, bottom, left) in face_locations:

        top *= 2
        right *= 2
        bottom *= 2
        left *= 2

        scaled_locations.append(
            (top, right, bottom, left)
        )

    return scaled_locations, names, distances