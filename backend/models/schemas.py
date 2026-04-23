from pydantic import BaseModel
from typing import List, Dict, Any, Optional


class ProfileResponse(BaseModel):
    profile: Dict[str, Any]
    matched_jobs: List[Dict[str, Any]]
    message: str


class JobsResponse(BaseModel):
    jobs: List[Dict[str, Any]]


class SkillGapResponse(BaseModel):
    job_id: int
    job_title: str
    job_company: str
    missing_skills: List[str]
    recommendations: List[str]
    error: Optional[str] = None


class RoadmapResponse(BaseModel):
    job_id: int
    job_title: str
    job_company: str
    roadmap: List[str]
    resources: List[str]
    error: Optional[str] = None