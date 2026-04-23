# Workflow

## 1. User Uploads Resume

- Open frontend: `http://localhost:3000`.  
- Click "Upload Resume" → select PDF or paste text.  
- Frontend sends to `POST /api/upload-resume`.

## 2. Backend Parses Resume

- Backend: `resume_parser.py` extracts text → skills, experience, projects.  
- Structured profile is stored / returned in JSON.

## 3. Backend Fetches and Matches Jobs

- `skill_matcher.py` compares user skills with job descriptions.  
- Groq agent scores each job and returns top matches.

## 4. User Views Job Matches

- Frontend displays:
  - Job cards with title, company, location, match score.  
  - Short explanation ("Why this fits you").

## 5. Skill‑Gap Analysis

- User clicks a job → `GET /api/skill-gap` → backend + Groq returns missing skills.

## 6. Learning Roadmap Generation

- User requests roadmap → `GET /api/roadmap` → backend + Groq returns a week‑by‑week plan with resource links.

## 7. Resume Feedback

- User can ask for resume improvement → backend sends profile + target job to Groq → returns rewritten bullets and suggestions.

This completes the core workflow of the AI Career Assistant Agent.