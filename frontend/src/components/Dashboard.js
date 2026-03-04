import { useEffect, useState } from "react";
import API from "../services/api";

import { Bar } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
} from "chart.js";

import "./Dashboard.css";

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

function Dashboard(){

  const [summary,setSummary] = useState(null);
  const [topResumes,setTopResumes] = useState([]);

  useEffect(()=>{

    API.get("/analytics/summary")
      .then(res => setSummary(res.data))
      .catch(err => console.error(err));

    API.get("/analytics/top-resumes")
      .then(res => setTopResumes(res.data))
      .catch(err => console.error(err));

  },[]);

  if(!summary) return <p className="loading">Loading dashboard...</p>;

  const chartData = {
    labels: topResumes.map(r => r.filename),
    datasets: [
      {
        label: "ATS Score",
        data: topResumes.map(r => r.score),
        backgroundColor:"#3b82f6",
        borderRadius:6
      }
    ]
  };

  const distribution = {
  "0-40": 0,
  "40-60": 0,
  "60-80": 0,
  "80-100": 0
};

topResumes.forEach(r => {
  const s = r.score;

  if (s < 40) distribution["0-40"]++;
  else if (s < 60) distribution["40-60"]++;
  else if (s < 80) distribution["60-80"]++;
  else distribution["80-100"]++;
});

const distributionData = {
  labels: Object.keys(distribution),
  datasets: [
    {
      label: "Resume Count",
      data: Object.values(distribution),
      backgroundColor: "#10b981"
    }
  ]
};

  return(

    <div className="dashboard">

      <h2 className="dashboard-title">ATS Analytics Dashboard</h2>

      {/* STAT CARDS */}

      <div className="cards">

        <div className="card">
          <h3>Total Resumes</h3>
          <p>{summary.total_resumes_analyzed}</p>
        </div>

        <div className="card">
          <h3>Average Score</h3>
          <p>{summary.average_score?.toFixed(2)}%</p>
        </div>

        <div className="card">
          <h3>Most Missing Skill</h3>
          <p>{summary.most_commonly_missing_skill || "None"}</p>
        </div>

      </div>

      {/* CHART */}

      {topResumes.length > 0 && (

        <div className="chart-container">

          <h3>Top Resume Leaderboard</h3>

          <Bar
            data={chartData}
            options={{
              responsive:true,
              plugins:{
                legend:{display:false}
              }
            }}
          />

        </div>

      )}

<div className="chart-container">

  <h3>Score Distribution</h3>

  <Bar
    data={distributionData}
    options={{
      responsive:true,
      plugins:{
        legend:{display:false}
      }
    }}
  />

</div>
      {/* TABLE */}

      <div className="table-container">

        <h3>Top Ranked Resumes</h3>

        <table className="ranking-table">

          <thead>
            <tr>
              <th>Rank</th>
              <th>Filename</th>
              <th>Score</th>
            </tr>
          </thead>

          <tbody>

            {topResumes.map((resume,index)=>(
              <tr key={index}>
                <td>{index+1}</td>
                <td>{resume.filename}</td>
                <td>{resume.score.toFixed(2)}%</td>
              </tr>
            ))}

          </tbody>

        </table>

      </div>

    </div>

  );

}

export default Dashboard;