import React, { useState } from "react";
import { Link } from "react-router-dom";
import "./PYQAnalysis.css";
import SideBar from "../components/SideBar"

function PYQAnalysis() {
  const [subject, setSubject] = useState("Data Structures");
  const [year, setYear] = useState("All Years");
  const [uploadSubject, setUploadSubject] = useState("Data Structures");
  const [uploadYear, setUploadYear] = useState("2025"); 
  const [semester, setSemester] = useState("Semester 5");
  const [examType, setExamType] = useState("Regular");
  const [pyqFile, setPyqFile] = useState(null);

  const subjects = [
    "Data Structures",
    "Database Management",
    "Operating Systems",
    "Computer Networks",
  ];

  const topics = [
    { name: "Trees and Graphs", questions: 18, frequency: "High" },
    { name: "Sorting Algorithms", questions: 14, frequency: "High" },
    { name: "Linked Lists", questions: 10, frequency: "Medium" },
    { name: "Stacks and Queues", questions: 8, frequency: "Medium" },
    { name: "Hashing", questions: 5, frequency: "Low" },
  ];

  return (
    <div className="pyq-page">

      <aside className="">
        <SideBar />
        
      </aside>

      <main className="pyq-main">
        <header className="pyq-header">
          <div>
            <h1>PYQ Analysis</h1>
            <p>Discover patterns and prepare smarter for your exams.</p>
          </div>
          
        </header>

        <section className="pyq-filters">
          <div>
            <label>Select Subject</label>
            <select
              value={subject}
              onChange={(e) => setSubject(e.target.value)}
            >
              {subjects.map((item) => (
                <option key={item}>{item}</option>
              ))}
            </select>
          </div>

          <div>
            <label>Academic Year</label>
            <select
              value={year}
              onChange={(e) => setYear(e.target.value)}
            >
              <option>All Years</option>
              <option>2025</option>
              <option>2024</option>
              <option>2023</option>
              <option>2022</option>
            </select>
          </div>
        </section>


<section className="pyq-upload-section">
  <div className="pyq-upload-heading">
    <div>
      <h2>Upload Previous Year Papers</h2>
      <p>Organize question papers by subject and academic year.</p>
    </div>
    <span>PDF UPLOAD</span>
  </div>

  <div className="pyq-upload-fields">
    <div>
      <label>Subject</label>
      <select
        value={uploadSubject}
        onChange={(e) => setUploadSubject(e.target.value)}
      >
        {subjects.map((item) => (
          <option key={item} value={item}>{item}</option>
        ))}
      </select>
    </div>

    <div>
      <label>Academic Year</label>
      <select
        value={uploadYear}
        onChange={(e) => setUploadYear(e.target.value)}
      >
        {["2025", "2024", "2023", "2022", "2021"].map((item) => (
          <option key={item} value={item}>{item}</option>
        ))}
      </select>
    </div>

    <div>
      <label>Semester</label>
      <select
        value={semester}
        onChange={(e) => setSemester(e.target.value)}
      >
        {[1, 2, 3, 4, 5, 6, 7, 8].map((item) => (
          <option key={item}>Semester {item}</option>
        ))}
      </select>
    </div>

    <div>
      <label>Exam Type</label>
      <select
        value={examType}
        onChange={(e) => setExamType(e.target.value)}
      >
        <option>Regular</option>
        <option>Supplementary</option>
        <option>Mid Examination</option>
      </select>
    </div>
  </div>

  <label className="pyq-file-upload">
    <input
      type="file"
      accept=".pdf,application/pdf"
      onChange={(e) => setPyqFile(e.target.files[0] || null)}
    />
    <span className="pyq-upload-icon">↑</span>
    <strong>
      {pyqFile ? pyqFile.name : "Click to upload or drag your PDF here"}
    </strong>
    <small>PDF files only</small>
  </label>

  <button
    className="pyq-upload-btn"
    type="button"
    onClick={() => {
      if (!pyqFile) {
        alert("Please select a PYQ PDF first.");
        return;
      }

      alert(
        `Selected: ${uploadSubject} - ${uploadYear} - ${semester} - ${examType}\nFile: ${pyqFile.name}\n\nBackend upload will be connected next.`
      );
    }}
  >
    <span>↑</span> Upload Question Paper
      </button>
    </section>


        <section className="pyq-stats">
          <div className="pyq-stat-card">
            <span>Total Questions</span>
            <h2>55</h2>
            <p>Analyzed questions</p>
          </div>

          <div className="pyq-stat-card">
            <span>Topics Identified</span>
            <h2>12</h2>
            <p>Across all units</p>
          </div>

          <div className="pyq-stat-card">
            <span>Repeated Questions</span>
            <h2>18</h2>
            <p>Found in multiple papers</p>
          </div>
        </section>

        <section className="pyq-section">
          <h2>Frequently Asked Topics</h2>
          <p className="pyq-subtitle">
            Topics ranked by their appearance in previous-year papers.
          </p>

          <div className="pyq-topic-list">
            {topics.map((topic, index) => (
              <div className="pyq-topic" key={topic.name}>
                <div className="pyq-topic-info">
                  <div>
                    <h3>{index + 1}. {topic.name}</h3>
                    <span>{topic.questions} questions</span>
                  </div>
                  <strong className={`frequency ${topic.frequency.toLowerCase()}`}>
                    {topic.frequency}
                  </strong>
                </div>

                <div className="pyq-progress">
                  <div
                    style={{ width: `${(topic.questions / 18) * 100}%` }}
                  ></div>
                </div>
              </div>
            ))}
          </div>
        </section>

        <section className="pyq-insight">
          <div>
            <span>✦ AI INSIGHT</span>
            <h2>Your Preparation Insights</h2>
            <p>
              Trees and Graphs appear frequently in the sample analysis.
              Prioritize this topic while preparing, and revise other topics
              according to their importance.
            </p>
            <small>
              These are sample insights. Actual analysis will use uploaded
              previous-year question papers.
            </small>
          </div>
        </section>
      </main>
    </div>
  );
}

export default PYQAnalysis;
