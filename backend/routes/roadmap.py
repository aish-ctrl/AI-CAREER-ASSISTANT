from fastapi import APIRouter
from backend.groq_client import groq_chat
from backend.skill_matcher import get_jobs
from backend.models.schemas import RoadmapResponse

router = APIRouter()


@router.get("/roadmap", response_model=RoadmapResponse)
def get_roadmap(job_id: int, user_skills: str = ""):
    job = get_jobs()
    target_job = None
    for j in job:
        if j["id"] == job_id:
            target_job = j
            break
    if target_job is None:
        return {
            "job_id": job_id,
            "job_title": "Unknown",
            "roadmap": [],
            "resources": [],
            "error": "Job not found",
        }

    user_skills_list = user_skills.split(",") if user_skills else target_job["required_skills"]

    prompt = f"""
You are an AI career mentor.

User has these skills:
{user_skills_list}

They want to fit this role:
{target_job['title']} at {target_job['company']}
Required skills: {target_job['required_skills']}

Create a 4‑week learning roadmap:
- Week 1: ...
- Week 2: ...
- Week 3: ...
- Week 4: ...

Then list 3–5 resource links (e.g., courses, labs, docs) the user can use.

Output format:
ROADMAP:
- Week 1: ...
- Week 2: ...
...
RESOURCES:
- ...
- ...
    """

    try:
        ai_reply = groq_chat([{"role": "user", "content": prompt}])
        lines = ai_reply.strip().split("\n")
        roadmap = []
        resources = []
        current_section = None

        for line in lines:
            line = line.strip()
            if line.upper().startswith("ROADMAP:"):
                current_section = "roadmap"
            elif line.upper().startswith("RESOURCES:"):
                current_section = "resources"
            elif line.startswith("- "):
                if current_section == "roadmap":
                    roadmap.append(line[2:].strip())
                elif current_section == "resources":
                    resources.append(line[2:].strip())

        return {
            "job_id": target_job["id"],
            "job_title": target_job["title"],
            "job_company": target_job["company"],
            "roadmap": roadmap,
            "resources": resources,
        }
    except Exception as e:
        return {
            "job_id": target_job["id"],
            "job_title": target_job["title"],
            "job_company": target_job["company"],
            "error": f"Could not generate roadmap: {str(e)}",
            "roadmap": [],
            "resources": [],
        }