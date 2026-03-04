import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILL_ALIASES = {
    "python": ["python"],
    "fastapi": ["fastapi"],
    "django": ["django"],
    "flask": ["flask"],
    "sql": ["sql", "mysql", "postgresql", "database"],
    "docker": ["docker", "container"],
    "rest api": ["api", "rest", "restful", "backend api"],
    "machine learning": ["ml", "machine learning"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs"],
    "node": ["node", "nodejs"],
    "git": ["git", "github"],
}


def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def semantic_score(resume_text, job_description):
    resume_text = preprocess(resume_text)
    job_description = preprocess(job_description)

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_description])

    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return score * 100


def keyword_score(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    if len(jd_skills) == 0:
        return 0

    matched = set(resume_skills).intersection(set(jd_skills))

    return (len(matched) / len(jd_skills)) * 100


def density_score(resume_text):
    resume_text = preprocess(resume_text)

    count = 0
    for skill, variants in SKILL_ALIASES.items():
        if any(v in resume_text for v in variants):
            count += 1

    return (count / len(SKILL_ALIASES)) * 100


def extract_skills(text):
    text = preprocess(text)
    found = []

    for skill, variants in SKILL_ALIASES.items():
        for v in variants:
            if v in text:
                found.append(skill)
                break

    return list(set(found))

def skill_gap(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    missing = list(set(jd_skills) - set(resume_skills))

    return missing

def final_score(resume_text, job_description):

    s_score = semantic_score(resume_text, job_description)
    k_score = keyword_score(resume_text, job_description)
    d_score = density_score(resume_text)

    final = (
        0.3 * s_score +
        0.5 * k_score +
        0.2 * d_score
    )

    return {
        "semantic_score": round(s_score,2),
        "keyword_score": round(k_score,2),
        "density_score": round(d_score,2),
        "final_score": round(final,2),
        "missing_skills": skill_gap(resume_text, job_description)
    }