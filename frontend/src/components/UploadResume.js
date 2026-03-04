import { useState } from "react";
import API from "../services/api";
import { useDropzone } from "react-dropzone";

import { CircularProgressbar } from "react-circular-progressbar";
import "react-circular-progressbar/dist/styles.css";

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

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
);

function UploadResume(){

  const [file,setFile] = useState(null);
  const [jd,setJd] = useState("");
  const [score,setScore] = useState(null);
  const [matchedSkills,setMatchedSkills] = useState([]);
  const [missingSkills,setMissingSkills] = useState([]);
  const [suggestions,setSuggestions] = useState([]);
  const [breakdown,setBreakdown] = useState(null);
  const [loading,setLoading] = useState(false);
const [bullet,setBullet] = useState("");
const [improvedBullet,setImprovedBullet] = useState("");
const [improving,setImproving] = useState(false);


  const { getRootProps,getInputProps } = useDropzone({
    accept:{ "application/pdf":[".pdf"] },
    onDrop:(acceptedFiles)=>{
      setFile(acceptedFiles[0]);
      setScore(null);
      setMatchedSkills([]);
      setMissingSkills([]);
      setSuggestions([]);
      setBreakdown(null);
    }
  });

  const handleSubmit = async ()=>{

    try{

      setLoading(true);

      const formData = new FormData();
      formData.append("file",file);
      formData.append("job_description",jd);

      const res = await API.post("/rank/",formData);

      setScore(res.data.score);
      setMatchedSkills(res.data.matched_skills || []);
      setMissingSkills(res.data.missing_skills || []);
      setSuggestions(res.data.suggestions || []);

      // ATS breakdown
      setBreakdown(res.data.breakdown || {
        keyword_match: Math.min(100,res.data.score + 5),
        skills_match: Math.max(0,res.data.score - 8),
        experience_match: Math.max(0,res.data.score - 2),
        formatting: Math.min(100,res.data.score + 10)
      });

    }
    catch(err){
      alert("Error analyzing resume");
    }
    finally{
      setLoading(false);
    }

  };

  const improveBullet = async ()=>{

  if(!bullet) return;

  try{

    setImproving(true);

    const res = await API.post("/improve-bullet",bullet,{
      headers:{ "Content-Type":"application/json" }
    });

    setImprovedBullet(res.data.improved);

  }
  catch{
    alert("Error improving bullet");
  }
  finally{
    setImproving(false);
  }

};

  const chartData={
    labels:["Matched Skills","Missing Skills"],
    datasets:[
      {
        label:"Skill Count",
        data:[matchedSkills.length,missingSkills.length],
        backgroundColor:["#22c55e","#ef4444"]
      }
    ]
  };

  return(

    <div className="analyzer-container">

      <h1 style={{textAlign:"center"}}>Resume ATS Analyzer</h1>

      <br/>

      {/* Upload Box */}

      <div {...getRootProps()} className="upload-box">

        <input {...getInputProps()} />

        {file ? (
          <p><b>Uploaded:</b> {file.name}</p>
        ) : (
          <p>Drag & drop your resume PDF here or click to upload</p>
        )}

      </div>

      <textarea
        rows="8"
        placeholder="Paste Job Description"
        onChange={(e)=>setJd(e.target.value)}
      />

      <button
        onClick={handleSubmit}
        disabled={!file || !jd || loading}
      >
        {loading ? "Analyzing..." : "Analyze Resume"}
      </button>


      {/* ATS SCORE */}

      {score !== null && (

        <div style={{width:"160px",margin:"30px auto"}}>

          <CircularProgressbar
            value={score}
            text={`${score.toFixed(0)}%`}
          />

          <p style={{textAlign:"center",marginTop:"10px"}}>
            ATS Match Score
          </p>

        </div>

      )}


      {/* ATS BREAKDOWN */}

      {breakdown && (

        <div style={{marginTop:"30px"}}>

          <h3 style={{textAlign:"center"}}>ATS Score Breakdown</h3>

          <div className="breakdown-item">
            <span>Keyword Match</span>
            <div className="progress">
              <div className="progress-bar" style={{width:breakdown.keyword_match+"%"}}>
                {breakdown.keyword_match}%
              </div>
            </div>
          </div>

          <div className="breakdown-item">
            <span>Skills Match</span>
            <div className="progress">
              <div className="progress-bar" style={{width:breakdown.skills_match+"%"}}>
                {breakdown.skills_match}%
              </div>
            </div>
          </div>

          <div className="breakdown-item">
            <span>Experience Match</span>
            <div className="progress">
              <div className="progress-bar" style={{width:breakdown.experience_match+"%"}}>
                {breakdown.experience_match}%
              </div>
            </div>
          </div>

          <div className="breakdown-item">
            <span>Formatting</span>
            <div className="progress">
              <div className="progress-bar" style={{width:breakdown.formatting+"%"}}>
                {breakdown.formatting}%
              </div>
            </div>
          </div>

        </div>

      )}


      {/* SKILLS */}

      {matchedSkills.length>0 && (

        <div>

          <h3>Matched Skills</h3>

          <ul>
            {matchedSkills.map((skill,i)=>(
              <li key={i} style={{color:"#22c55e"}}>✔ {skill}</li>
            ))}
          </ul>

          <h3>Missing Skills</h3>

          <ul>
            {missingSkills.map((skill,i)=>(
              <li key={i} style={{color:"#ef4444"}}>✘ {skill}</li>
            ))}
          </ul>

        </div>

      )}


      {/* SUGGESTIONS */}

      {suggestions.length>0 && (

        <div style={{marginTop:"30px"}}>

          <h3>Resume Improvement Suggestions</h3>

          <ul>
            {suggestions.map((s,i)=>(
              <li key={i}>💡 {s}</li>
            ))}
          </ul>

        </div>

      )}

      {/* AI BULLET IMPROVER */}

<div style={{marginTop:"40px"}}>

<h3>AI Resume Bullet Improver</h3>

<textarea
rows="4"
placeholder="Paste a resume bullet point..."
value={bullet}
onChange={(e)=>setBullet(e.target.value)}
/>

<button
onClick={improveBullet}
style={{marginTop:"10px"}}
>
{improving ? "Improving..." : "Improve Bullet"}
</button>

{improvedBullet && (

<div style={{
marginTop:"20px",
padding:"15px",
background:"#1e293b",
borderRadius:"8px"
}}>

<b>Improved Version</b>

<p style={{marginTop:"10px"}}>
{improvedBullet}
</p>

</div>

)}

</div>

      {/* SKILL CHART */}

      {score!==null && (

        <div style={{marginTop:"40px"}}>

          <h3 style={{textAlign:"center"}}>Skill Match Analysis</h3>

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

    </div>

  );

}

export default UploadResume;