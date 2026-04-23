JOBS = [
    {
        "id": 1,
        "title": "Backend Engineer",
        "company": "XYZ Corp",
        "location": "Bengaluru",
        "required_skills": ["Python", "SQL", "Linux", "Docker", "Kubernetes"],
    },
    {
        "id": 2,
        "title": "Data Analyst",
        "company": "ABC Analytics",
        "location": "Remote",
        "required_skills": ["Python", "SQL", "Pandas", "Excel"],
    },
]

def get_jobs():
    return JOBS


def match_job(user_skills: list, job: dict) -> float:
    user_set = set(user_skills)
    req_set = set(job["required_skills"])
    intersection = user_set & req_set
    if len(req_set) == 0:
        return 0.0
    score = len(intersection) / len(req_set)
    return round(score, 2)


def get_matched_jobs(user_profile: dict) -> list:
    user_skills = user_profile["skills"]
    matches = []
    for job in get_jobs():
        score = match_job(user_skills, job)
        matches.append(
            {
                "id": job["id"],
                "title": job["title"],
                "company": job["company"],
                "location": job["location"],
                "skills_required": job["required_skills"],
                "match_score": score,
            }
        )
    # Sort by match score descending
    matches.sort(key=lambda x: x["match_score"], reverse=True)
    return matches