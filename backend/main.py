from fastapi import FastAPI
from backend.routes.resume import router as resume_router
from backend.routes.jobs import router as jobs_router
from backend.routes.skill_gap import router as skill_gap_router
from backend.routes.roadmap import router as roadmap_router

app = FastAPI(title="AI Career Assistant Agent")

app.include_router(resume_router, prefix="/api")
app.include_router(jobs_router, prefix="/api")
app.include_router(skill_gap_router, prefix="/api")
app.include_router(roadmap_router, prefix="/api")


@app.get("/")
def ping():
    return {"status": "ok", "project": "AI Career Assistant Agent"}