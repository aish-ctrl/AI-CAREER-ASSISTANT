# Simple mock of resume profile
def parse_resume_text(text: str) -> dict:
    # In real project you can use spaCy / NLP to extract skills, roles, etc.
    return {
        "name": "Test User",
        "experience": 2,
        "skills": ["Python", "React", "SQL", "Linux", "Git"],
        "projects": [
            "Built a web app using FastAPI and React.",
            "Worked on a small data analysis project with Python.",
        ]
    }