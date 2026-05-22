# API Documentation

## Base URL

```text
http://127.0.0.1:5000
```

---

# 1. Register Student API

## Endpoint

```text
POST /api/register
```

---

## Description

Registers a new student into the system.

The API:
- uploads face image
- validates face exists
- stores image
- inserts student into database

---

## Request Type

```text
multipart/form-data
```

---

## Request Parameters

| Field | Type | Required | Description |
|---|---|---|---|
| name | string | Yes | Student name |
| image | file | Yes | Face image |

---

## Example Using Postman

### Form Data

```text
name: Superman
image: superman.jpg
```

---

## Success Response

```json
{
    "message": "Student registered successfully"
}
```

---

## Failure Responses

### Student already exists

```json
{
    "message": "Student already exists"
}
```

---

### No face detected

```json
{
    "message": "No face detected"
}
```

---

### Missing image or name

```json
{
    "message": "Name or image missing"
}
```

---

# 2. Attendance API

## Endpoint

```text
GET /api/attendance
```

---

## Description

Returns attendance records from database.

---

## Request Type

```text
application/json
```

---

## Example Response

```json
[
    {
        "id": 1,
        "name": "preyaansh",
        "timestamp": "2026-05-22 12:05:30"
    },
    {
        "id": 2,
        "name": "Superman",
        "timestamp": "2026-05-22 12:15:10"
    }
]
```

---

# API Workflow

## Registration Flow

```text
Client
   ↓
POST /api/register
   ↓
Image Upload
   ↓
Face Validation
   ↓
Store Image
   ↓
Insert Student
```

---

## Attendance Flow

```text
Webcam Recognition
   ↓
Attendance Marked
   ↓
Stored in SQLite
   ↓
GET /api/attendance
   ↓
Dashboard / Client
```

---

# Technologies Used

- Flask
- SQLite
- face_recognition
- OpenCV
- Postman

---

# Future API Improvements

- JWT Authentication
- Role-based access
- Pagination
- Rate limiting
- Cloud storage
- Async processing