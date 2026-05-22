# Smart Attendance System

## Overview

An AI-powered smart attendance system built using:

- Computer Vision
- Face Recognition
- Flask
- SQLite
- REST APIs

The system detects and recognizes faces through webcam input and automatically marks attendance in a database.

---

## Features

- Real-time face recognition
- Automatic attendance marking
- Flask dashboard
- REST API support
- Student registration API
- Image upload API
- SQLite database integration
- Face encoding pipeline

---

## Tech Stack

### Backend
- Python
- Flask
- SQLite

### Computer Vision
- OpenCV
- face_recognition
- dlib

### API Testing
- Postman

---

## Project Architecture

```text
Postman
    ↓
Flask API
    ↓
Image Upload
    ↓
known_faces/
    ↓
Face Encoding
    ↓
Webcam Recognition
    ↓
Attendance Database
    ↓
Dashboard
```

---

## API Endpoints

### Register Student

POST `/api/register`

Uploads:
- student name
- student face image

---

### Attendance API

GET `/api/attendance`

Returns attendance records in JSON format.

---

## Database

### attendance table

Stores:
- student name
- timestamp

### students table

Stores:
- registered students

---

## Future Improvements

- Docker support
- JWT authentication
- PostgreSQL
- React frontend
- Live encoding reload
- Anti-spoofing
- Multi-camera support

---

## Learning Outcomes

This project helped in understanding:

- Face embeddings
- Euclidean distance
- Flask APIs
- File uploads
- SQLite databases
- Backend architecture
- Performance optimization
- Real-time computer vision