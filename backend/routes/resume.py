from fastapi import APIRouter, File, UploadFile
from backend.resume_parser import parse_resume_text
from backend.skill_matcher import get_matched_jobs
from backend.models.schemas import ProfileResponse, JobsResponse
import json
from typing import List


router = APIRouter()


@router.post("/upload-resume", response_model=ProfileResponse)
async def upload_resume(file: UploadFile = File(...)):
    text = await file.read()
    profile = parse_resume_text(text.decode("utf-8", errors="ignore"))

    # Get job matches for demo
    jobs = get_matched_jobs(profile)

    return {
        "profile": profile,
        "matched_jobs": jobs,
        "message": "Resume parsed and jobs matched successfully",
    }