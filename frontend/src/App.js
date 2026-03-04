import UploadResume from "./components/UploadResume";
import Dashboard from "./components/Dashboard";
import { useState } from "react";
import { FaFileAlt, FaChartBar } from "react-icons/fa";
import "./App.css";

function App(){

  const [page,setPage] = useState("analyzer");

  return(

    <div className="layout">

      <div className="sidebar">

        <h2>Resume AI</h2>

        <button
          className={page === "analyzer" ? "active" : ""}
          onClick={()=>setPage("analyzer")}
        >
          <FaFileAlt className="icon"/>
          Resume Analyzer
        </button>

        <button
          className={page === "dashboard" ? "active" : ""}
          onClick={()=>setPage("dashboard")}
        >
          <FaChartBar className="icon"/>
          Analytics Dashboard
        </button>

      </div>

      <div className="content">

        {page === "analyzer" && <UploadResume/>}
        {page === "dashboard" && <Dashboard/>}

      </div>

    </div>

  );

}

export default App;