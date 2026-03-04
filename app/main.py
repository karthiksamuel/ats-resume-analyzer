from fastapi import FastAPI, UploadFile, File, Form
import os
import shutil

from sqlalchemy import func
from database import SessionLocal, RankingResult
from ml import calculate_score, extract_text_from_pdf

from fastapi.middleware.cors import CORSMiddleware
from fastapi import Body

app = FastAPI()

# ---------- CORS ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ---------- Helper Function ----------
def process_resume(file: UploadFile, job_description: str):

    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text_from_pdf(file_path)

    score, missing_skills = calculate_score(resume_text, job_description)

    os.remove(file_path)

    # matched skills = JD skills - missing
    jd_words = set(job_description.lower().split())
    missing_set = set(missing_skills)

    matched_skills = [s for s in jd_words if s not in missing_set]

    return score, matched_skills, missing_skills


# ---------- MATCH (NO DB STORAGE) ----------
@app.post("/match/")
async def match_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    score, matched_skills, missing_skills = process_resume(file, job_description)

    return {
        "filename": file.filename,
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }


# ---------- RANK + STORE RESULT ----------
@app.post("/rank/")
async def rank_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    db = SessionLocal()

    score, matched_skills, missing_skills = process_resume(file, job_description)

    # Convert missing skills to string for database
    missing_skills_str = ",".join(missing_skills)

    result = RankingResult(
        filename=file.filename,
        score=score,
        missing_skills=missing_skills_str
    )

    db.add(result)
    db.commit()

    db.close()

    # Generate improvement suggestions
    suggestions = []

    for skill in missing_skills:
        suggestions.append(f"Consider adding experience with {skill}")

    return {
        "status": "success",
        "filename": file.filename,
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }

# ---------- ANALYTICS ----------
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
        "average_score": avg_score,
        "most_commonly_missing_skill": most_missing
    }


# ---------- TOP RESUMES ----------
@app.get("/analytics/top-resumes")
def top_resumes(limit: int = 5):

    db = SessionLocal()

    results = (
        db.query(
            RankingResult.filename,
            func.max(RankingResult.score).label("score")
        )
        .group_by(RankingResult.filename)
        .order_by(func.max(RankingResult.score).desc())
        .limit(limit)
        .all()
    )

    db.close()

    return [
        {
            "filename": r.filename,
            "score": r.score
        }
        for r in results
    ]

@app.get("/analytics/skill-frequency")
def skill_frequency():

    db = SessionLocal()

    results = db.query(RankingResult).all()

    counter = {}

    for r in results:
        if r.missing_skills:
            skills = r.missing_skills.split(",")

            for s in skills:
                counter[s] = counter.get(s, 0) + 1

    db.close()

    return [
        {"skill": k, "count": v}
        for k,v in counter.items()
    ]


@app.post("/improve-bullet")
async def improve_bullet(text: str = Body(...)):

    improved = f"Enhanced version: {text}. Focused on measurable impact, optimized performance, and delivered scalable solutions."

    return {"improved": improved}