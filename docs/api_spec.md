# API Specification

All backend routes are under `http://localhost:8000/api/`.

## 1. Resume

### `POST /api/upload-resume`

Upload a resume (PDF or plain text) and get a structured profile.

**Request**  
- Method: `POST`  
- Endpoint: `/api/upload-resume`  
- Body (multipart form):
  - `file`: uploaded resume (PDF or text).

**Response**  
- Status: `200 OK`  
- Body:
  ```json
  {
    "profile": {
      "name": "John",
      "experience": 2,
      "skills": ["Python", "React"],
      "projects": [...]
    },
    "message": "Resume parsed successfully"
  }
  ```

---

## 2. Jobs

### `GET /api/jobs`

Get recommended jobs for the user profile.

**Response**  
- Status: `200 OK`  
- Body:
  ```json
  {
    "jobs": [
      {
        "id": 1,
        "title": "Backend Engineer",
        "company": "X",
        "location": "Bengaluru",
        "match_score": 0.84,
        "skills_required": ["Python", "Docker", "AWS"]
      }
    ]
  }
  ```

---

## 3. Skill Gap

### `GET /api/skill-gap?job_id=1`

Get skill‑gap report for a given job.

**Response**  
- Status: `200 OK`  
- Body:
  ```json
  {
    "job": "Backend Engineer",
    "missing_skills": ["Docker", "Kubernetes", "AWS"],
    "recommendations": ["Learn Docker basics", "Practice Kubernetes lab", "Complete AWS free tier lab"]
  }
  ```

---

## 4. Roadmap

### `GET /api/roadmap?job_id=1`

Get a personalized learning roadmap for the job.

**Response**  
- Status: `200 OK`  
- Body:
  ```json
  {
    "job": "Backend Engineer",
    "roadmap": [
      "Week 1: Docker basics and local deployment",
      "Week 2: Simple Kubernetes setup",
      "Week 3: AWS free tier and basic S3"
    ],
    "resources": [
      "https://www.docker.com",
      "https://kubernetes.io/docs/tutorials/"
    ]
  }
  ```