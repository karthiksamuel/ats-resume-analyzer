from fastapi import FastAPI, UploadFile, File, Form
import os
import shutil

from sqlalchemy import func

from ml import calculate_score, extract_text_from_pdf
from database import SessionLocal, RankingResult


app = FastAPI()


# -------- MATCH SINGLE RESUME --------
@app.post("/match/")
async def match_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text_from_pdf(file_path)

    score, missing_skills = calculate_score(resume_text, job_description)

    os.remove(file_path)

    return {
        "filename": file.filename,
        "score": score,
        "missing_skills": missing_skills
    }


# -------- RANK + STORE RESULT --------
@app.post("/rank/")
async def rank_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    db = SessionLocal()

    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text_from_pdf(file_path)

    score, missing_skills = calculate_score(resume_text, job_description)

    missing_skills_str = ",".join(missing_skills)

    result = RankingResult(
        filename=file.filename,
        score=score,
        missing_skills=missing_skills_str
    )

    db.add(result)
    db.commit()
    db.close()

    os.remove(file_path)

    return {
        "status": "success",
        "filename": file.filename,
        "score": score,
        "missing_skills": missing_skills
    }


# -------- ANALYTICS --------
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