import React, { useEffect, useState } from "react";

function Analytics() {

  const [resumes, setResumes] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/analytics/top-resumes")
      .then(res => res.json())
      .then(data => setResumes(data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div style={{padding:"20px"}}>

      <h2>Top Ranked Resumes</h2>

      <ul>
        {resumes.map((resume, index) => (
          <li key={index}>
            {resume.filename} — {resume.score}%
          </li>
        ))}
      </ul>

    </div>
  );
}

export default Analytics;