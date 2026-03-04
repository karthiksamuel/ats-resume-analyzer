from typing import List
from fastapi import FastAPI, UploadFile, File, Form
import shutil
import os

from ml import extract_skills
from utils import extract_text_from_pdf
from ml import clean_text, preprocess, generate_embedding, calculate_similarity

app = FastAPI()


@app.post("/match/")
async def match_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text_from_pdf(file_path)
    resume_text = preprocess(clean_text(resume_text))
    job_text = preprocess(clean_text(job_description))

    resume_embedding = generate_embedding(resume_text)
    job_embedding = generate_embedding(job_text)

    score = calculate_similarity(job_embedding, resume_embedding)

    os.remove(file_path)

    return {
        "similarity_score": score
    }

from fastapi import UploadFile, File, Form

@app.post("/rank/")
async def rank_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    results = []

    job_text = preprocess(clean_text(job_description))
    job_embedding = generate_embedding(job_text)

    contents = await file.read()
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as f:
        f.write(contents)

    resume_text = extract_text_from_pdf(file_path)
    resume_text = preprocess(clean_text(resume_text))

    resume_embedding = generate_embedding(resume_text)
    score = calculate_similarity(job_embedding, resume_embedding)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    missing_skills = list(set(job_skills) - set(resume_skills))

    os.remove(file_path)

    return {
    "filename": file.filename,
    "score": score,
    "missing_skills": missing_skills
}

from sqlalchemy import func
from database import SessionLocal, RankingResult

@app.get("/analytics/summary")
def analytics_summary():
    db = SessionLocal()

    total = db.query(func.count(RankingResult.id)).scalar()
    avg_score = db.query(func.avg(RankingResult.score)).scalar()

    results = db.query(RankingResult).all()

    skill_counter = {}

    for r in results:
        if r.missing_skills:
            skills = r.missing_skills.split(",")
            for s in skills:
                skill_counter[s] = skill_counter.get(s, 0) + 1

    most_missing = None
    if skill_counter:
        most_missing = max(skill_counter, key=skill_counter.get)

    db.close()

    return {
        "total_resumes_analyzed": total,
        "average_similarity_score": avg_score,
        "most_commonly_missing_skill": most_missing
    }