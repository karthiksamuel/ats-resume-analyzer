# ATS Resume Analyzer AI

An AI-powered Resume ATS (Applicant Tracking System) Analyzer that evaluates resumes against job descriptions and provides an ATS compatibility score, skill analysis, and improvement suggestions.

This project simulates how real Applicant Tracking Systems used by companies screen resumes before they reach recruiters.

---

## Features

* Resume ATS score calculation
* Resume vs Job Description keyword matching
* Matched skills detection
* Missing skills identification
* Resume improvement suggestions
* ATS score breakdown visualization
* Skill match chart
* Resume ranking system
* Analytics dashboard
* AI Resume Bullet Improver
* Drag and drop resume upload
* Dark dashboard UI

---

## Tech Stack

### Frontend

* React.js
* Chart.js
* React Dropzone
* React Circular Progressbar
* CSS (Custom Dark UI)

### Backend

* FastAPI
* Python
* NLP based keyword matching

### Database

* SQLite

### Tools

* Git
* Docker
* VS Code

---

## System Architecture

User uploads resume →
Frontend sends resume + job description →
FastAPI backend processes text →
Skill matching & ATS scoring performed →
Results returned to dashboard →
Charts and insights displayed.

---

## How the ATS Score Works

The system evaluates resumes based on:

* Keyword Match
* Skills Match
* Experience Match
* Resume Formatting

Each factor contributes to the final ATS score.

---

## Project Structure

```
resume-ai-ats
│
├── backend
│   ├── main.py
│   ├── ml.py
│   ├── database.py
│   ├── extractor.py
│   ├── utils.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   │   ├── components
│   │   │   ├── UploadResume.js
│   │   │   └── Dashboard.js
│   │   ├── services
│   │   │   └── api.js
│   │   └── App.js
│   └── package.json
│
├── docker-compose.yml
├── Dockerfile
└── README.md
```

---

## Installation

### 1 Clone the repository

```
git clone https://github.com/yourusername/ats-resume-analyzer.git
cd ats-resume-analyzer
```

---

### 2 Start Backend

```
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend will run on

```
http://localhost:8000
```

---

### 3 Start Frontend

```
cd frontend
npm install
npm start
```

Frontend will run on

```
http://localhost:3000
```

---

## Usage

1 Upload your resume (PDF)
2 Paste a job description
3 Click **Analyze Resume**
4 View ATS score, skill matches, and suggestions

You can also use the **AI Resume Bullet Improver** to enhance resume bullet points.

---

## Example Output

* ATS Score: 78%
* Matched Skills: React, Node.js, SQL
* Missing Skills: Docker, AWS
* Suggestions: Add cloud experience and containerization tools

---

## Future Improvements

* Real NLP models for skill extraction
* Resume parsing using advanced ML models
* Cloud deployment
* Multi resume comparison
* Recruiter dashboard

---

## Author

Karthik Davuluri
Computer Science Undergraduate
Vijayawada, India

LinkedIn
linkedin.com/in/davkarthik21
