import re
import PyPDF2


# ------------------------
# Text Utilities
# ------------------------

def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


import re

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9+#.\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def extract_text_from_pdf(file_path: str) -> str:
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
    return text


# ------------------------
# Skill Extraction
# ------------------------

COMMON_SKILLS = {
    "python": 5,
    "java": 5,
    "react": 4,
    "node": 4,
    "express": 3,
    "sql": 4,
    "mongodb": 3,
    "rest": 2,
    "api": 2,
    "authentication": 3,
    "microservices": 4,
    "docker": 4,
    "kubernetes": 4,
    "aws": 5,
    "spring": 3,
    "jsp": 2,
    "servlet": 2,
    "fastapi": 4,
    "flask": 3,
    "git": 2,
    "mysql": 3,
    "postgresql": 3,
    "jwt": 3,
    "ci/cd": 3,
    "cloud": 4
}


def extract_skills(text: str):
    text = preprocess(clean_text(text))
    found = []

    for skill in COMMON_SKILLS.keys():
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found.append(skill)

    return list(set(found))


# ------------------------
# Resume Scoring
# ------------------------

def calculate_score(resume_text: str, job_description: str):

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    if not jd_skills:
        return 0.0, []

    total_weight = sum(COMMON_SKILLS[skill] for skill in jd_skills)

    matched_weight = sum(
        COMMON_SKILLS[skill]
        for skill in jd_skills
        if skill in resume_skills
    )

    missing = [skill for skill in jd_skills if skill not in resume_skills]

    score = (matched_weight / total_weight) * 100

    return round(score, 2), missing