from fastapi import APIRouter
from backend.models.schemas import SkillGapResponse
from backend.groq_client import groq_chat
from backend.skill_matcher import get_jobs

router = APIRouter()


def get_job_by_id(job_id: int):
    jobs = get_jobs()
    for job in jobs:
        if job["id"] == job_id:
            return job
    return None


@router.get("/skill-gap", response_model=SkillGapResponse)
def get_skill_gap(job_id: int, user_skills: str = ""):
    job = get_job_by_id(job_id)
    if job is None:
        return {"error": "Job not found", "missing_skills": [], "recommendations": []}

    # Mock user profile for demo (in real project you may pass JSON)
    user_skills_list = user_skills.split(",") if user_skills else []

    # Build prompt for Groq
    prompt = f"""
You are an AI career coach.

User has these skills:
{user_skills_list}

Job requires these skills:
{job['required_skills']}

List the skills the user is missing for this job, as a short bullet list.
Then suggest 3–5 concrete steps (learning resources or topics) the user can follow to close the gap.

Output format:
MISSING SKILLS:
- ...

RECOMMENDATIONS:
- ...
    """

    try:
        ai_reply = groq_chat([{"role": "user", "content": prompt}])
        # Simple parse: split by section
        missing_skills = []
        recommendations = []

        lines = ai_reply.strip().split("\n")
        current_section = None
        for line in lines:
            line = line.strip()
            if line.upper().startswith("MISSING SKILLS:"):
                current_section = "skills"
            elif line.upper().startswith("RECOMMENDATIONS:"):
                current_section = "recs"
            elif line.startswith("- "):
                if current_section == "skills":
                    missing_skills.append(line[2:].strip())
                elif current_section == "recs":
                    recommendations.append(line[2:].strip())

        return {
            "job_id": job["id"],
            "job_title": job["title"],
            "job_company": job["company"],
            "missing_skills": missing_skills,
            "recommendations": recommendations,
        }
    except Exception as e:
        return {
            "job_id": job["id"],
            "job_title": job["title"],
            "job_company": job["company"],
            "error": f"Could not generate skill gap: {str(e)}",
            "missing_skills": [],
            "recommendations": [],
        }