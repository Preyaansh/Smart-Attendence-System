# Docker Setup

## Why Docker?

This project uses multiple dependencies:

- Python
- Flask
- OpenCV
- dlib
- face_recognition
- SQLite

Setting up these dependencies manually on every machine can be difficult.

Docker solves this by packaging:
- code
- dependencies
- runtime
- environment

into a single portable container.

---

# Docker Concepts

## Docker Image

A packaged blueprint containing:
- application code
- dependencies
- environment setup

Images are built using:

```text
Dockerfile
```

---

## Docker Container

A running instance of a Docker image.

Analogy:

```text
Dockerfile → Recipe
Image → Prepared Food
Container → Running Meal Service
```

---

## Benefits of Docker

- consistent environments
- easier deployment
- dependency isolation
- reproducibility
- scalable deployments

---

# Planned Docker Architecture

```text
┌─────────────────────┐
│ Smart Attendance App│
│ Flask + CV Pipeline │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Docker Container    │
│ Ubuntu Environment  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Host Machine        │
│ Windows / Linux     │
└─────────────────────┘
```

---

# Expected Docker Components

## Dockerfile

Will define:
- base image
- dependencies
- working directory
- startup commands

---

## requirements.txt

Contains Python dependencies.

Example:

```text
flask
opencv-python
face_recognition
numpy
```

---

## Port Mapping

Flask app runs internally on:

```text
5000
```

Docker exposes this to host machine using:

```bash
docker run -p 5000:5000
```

Meaning:

```text
Host Port 5000 → Container Port 5000
```

---

# Volume Mounting

Used for:
- attendance.db
- known_faces/

This ensures data persists even if container stops.

Example:

```bash
docker run -v data:/app/data
```

---

# Planned Docker Workflow

## Step 1

Create Dockerfile

---

## Step 2

Build image

```bash
docker build -t smart-attendance .
```

---

## Step 3

Run container

```bash
docker run -p 5000:5000 smart-attendance
```

---

# Future Improvements

- Docker Compose
- PostgreSQL container
- Nginx reverse proxy
- GPU acceleration
- Cloud deployment
- Kubernetes

---

# Learning Outcomes

Docker integration will help understand:

- containerization
- deployment engineering
- environment isolation
- reproducible systems
- production workflows