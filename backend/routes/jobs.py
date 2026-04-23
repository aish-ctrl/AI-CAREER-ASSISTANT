from fastapi import APIRouter
from backend.skill_matcher import get_jobs, get_matched_jobs


router = APIRouter()


@router.get("/jobs")
def get_all_jobs():
    return {"jobs": get_jobs()}


@router.get("/job-matches")
def get_matches():
    # Mock user profile for demo
    profile = {
        "skills": ["Python", "React", "SQL"]
    }
    jobs = get_matched_jobs(profile)
    return {"matched_jobs": jobs}