# Smart Attendance System Architecture

## High-Level Architecture

```text
                ┌────────────┐
                │  Postman   │
                └─────┬──────┘
                      │
                HTTP Requests
                      │
                      ▼
              ┌──────────────┐
              │ Flask Backend │
              └─────┬────────┘
                    │
        ┌───────────┼────────────┐
        │                        │
        ▼                        ▼
known_faces/              SQLite Database
        │                        │
        ▼                        ▼
Face Encodings          Attendance Records
        │
        ▼
Real-Time Recognition
        │
        ▼
Webcam Output
```

---

# Core Components

## 1. Face Recognition System

Responsible for:

- detecting faces
- generating embeddings
- comparing embeddings
- recognizing identities

Implemented using:

- OpenCV
- face_recognition
- dlib

---

## 2. Flask Backend

Handles:

- dashboard rendering
- API endpoints
- image uploads
- database communication

Routes include:

- `/`
- `/api/register`
- `/api/attendance`

---

## 3. Database Layer

SQLite database stores:

### attendance table

Tracks:
- student name
- attendance timestamp

### students table

Tracks:
- registered students

---

## 4. Image Storage

Uploaded face images are stored inside:

```text
known_faces/
```

These images are used to generate facial embeddings.

---

# Recognition Pipeline

## Step 1 — Webcam Capture

Frames are captured using:

```python
cv2.VideoCapture(0)
```

---

## Step 2 — Frame Optimization

Frames are resized to improve performance.

This reduces:
- CPU usage
- recognition latency

Tradeoff:
- slightly reduced detection accuracy

---

## Step 3 — Face Detection

The system detects face locations inside frames.

Output:
- bounding box coordinates

---

## Step 4 — Face Encoding

Each detected face is converted into:

```text
128-dimensional embedding vector
```

This embedding represents facial features numerically.

---

## Step 5 — Face Comparison

Embeddings are compared using:

```text
Euclidean Distance
```

Lower distance:
- higher similarity

Threshold:
```text
0.5
```

---

## Step 6 — Attendance Marking

Recognized users are stored inside:

```text
attendance.db
```

with timestamp.

---

# API Workflow

## Student Registration API

```text
POST /api/register
```

Receives:
- student name
- face image

Backend:
1. saves image
2. validates face exists
3. stores student record

---

## Attendance API

```text
GET /api/attendance
```

Returns attendance records in JSON format.

---

# Performance Optimizations

## 1. Frame Skipping

Recognition runs every few frames instead of every frame.

Benefit:
- improved FPS
- lower CPU usage

---

## 2. Image Resizing

Frames scaled to:
```text
50%
```

Benefit:
- faster face detection
- faster embeddings

---

# Current Limitations

- requires restart after new face registration
- single-camera support
- no liveness detection
- SQLite not ideal for large-scale deployment

---

# Future Improvements

- dynamic encoding reload
- Docker deployment
- PostgreSQL
- JWT authentication
- React frontend
- anti-spoofing
- distributed camera support