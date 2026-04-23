# System Design

## Overall Architecture

The AI Career Assistant Agent is a full‑stack web application with:

- **Frontend**: React/Next.js (user interface for resume upload, job recommendations, skill‑gap view, and roadmap).  
- **Backend**: FastAPI (Python) for API endpoints, resume parsing, job matching, and calling Groq for AI reasoning.  
- **Database**: Supabase (PostgreSQL) to store jobs, skills, and user profiles.  
- **AI Layer**: Groq API (LLaMA‑3 / Mixtral) for resume analysis, job matching reasoning, skill‑gap generation, and roadmap suggestions.

Data flow:
- User uploads resume → FastAPI → Groq → structured profile → job matching → skill‑gap + roadmap → frontend UI.