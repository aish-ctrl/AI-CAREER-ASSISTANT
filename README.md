# AI Career Assistant Agent

An end‑to‑end AI‑powered system that helps users:
- Analyze resumes and extract structured profiles.  
- Match with suitable jobs.  
- Identify skill gaps and generate a personalized learning roadmap.  
- Get resume feedback for ATS‑friendly improvement.

Built with **FastAPI backend**, **React/Next.js frontend**, and **Groq LLMs** for AI reasoning and recommendation.

---

## 🚀 Getting Started

### 1. Clone the project

```bash
git clone https://github.com/your-username/ai-career-assistant.git
cd ai-career-assistant
```

> Make sure you have **Python 3.9+** and **Node.js 18+** installed.

### 2. Backend (FastAPI)

1. Enter backend folder:

   ```bash
   cd backend
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` (in project root) with:

   ```env
   # FastAPI config
   BACKEND_HOST=127.0.0.1
   BACKEND_PORT=8000

   # Groq
   GROQ_API_KEY=your_groq_api_key_here

   # Database (Supabase)
   DATABASE_URL=postgresql://postgres:your-password@db.xxxxx.supabase.co:5432/postgres

   DEBUG=true
   ```

4. Start the backend:

   ```bash
   uvicorn main:app --reload
   ```

The backend will run at `http://127.0.0.1:8000`.

### 3. Frontend (React / Next.js)

1. Enter frontend folder:

   ```bash
   cd frontend
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Start the dev server:

   ```bash
   npm run dev
   ```

The frontend will run at `http://localhost:3000`.

Now you can:
- Open `http://localhost:3000` in browser.  
- Upload resume → view job matches, skill gaps, roadmap, and resume feedback.

---

## 📁 Project Structure
ai-career-assistant/
├── backend/
│ ├── main.py
│ ├── config.py
│ ├── resume_parser.py
│ ├── skill_matcher.py
│ ├── groq_client.py
│ └── routes/
│ ├── resume.py
│ ├── jobs.py
│ ├── skill_gap.py
│ └── roadmap.py
├── frontend/
│ ├── public/
│ ├── src/
│ │ ├── components/
│ │ ├── pages/
│ │ └── services/
└── docs/
├── system_design.md
├── api_spec.md
└── workflow.md


---

## 🧠 Key Features

- **Resume analysis** using NLP + Groq LLM.  
- **Job matching** based on skills, experience, and domain.  
- **Skill‑gap analysis** between your profile and target jobs.  
- **Personalized learning roadmap** (links + weekly plan).  
- **Resume feedback** to improve ATS‑friendliness.  

---

## 🔐 Security / Notes

- Environment variables (`.env`) are **not committed** to Git.  
- Supabase connection and Groq API key are stored only in `.env`.  
- For production deployment, use a secure environment‑management strategy (e.g., secret managers / deployment‑specific env).
