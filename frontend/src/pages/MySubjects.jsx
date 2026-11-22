
import React, { useState } from "react";
import { Link } from "react-router-dom";
import "./MySubjects.css";
import SideBar from "../components/SideBar";

function MySubjects() {
  const [search, setSearch] = useState("");

  const subjects = [
    {
      id: 1,
      name: "Data Structures",
      code: "CS501",
      progress: 75,
      materials: 12,
      color: "purple",
      icon: "DS",
    },
    {
      id: 2,
      name: "Database Management",
      code: "CS502",
      progress: 60,
      materials: 9,
      color: "blue",
      icon: "DB",
    },
    {
      id: 3,
      name: "Operating Systems",
      code: "CS503",
      progress: 45,
      materials: 7,
      color: "pink",
      icon: "OS",
    },
    {
      id: 4,
      name: "Computer Networks",
      code: "CS504",
      progress: 30,
      materials: 5,
      color: "orange",
      icon: "CN",
    },
    {
      id: 5,
      name: "Software Engineering",
      code: "CS505",
      progress: 80,
      materials: 10,
      color: "green",
      icon: "SE",
    },
    {
      id: 6,
      name: "Artificial Intelligence",
      code: "CS506",
      progress: 55,
      materials: 8,
      color: "purple",
      icon: "AI",
    },
  ];

  const filteredSubjects = subjects.filter((subject) =>
    subject.name.toLowerCase().includes(search.toLowerCase())
  );

  const averageProgress = Math.round(
    subjects.reduce((total, subject) => total + subject.progress, 0) /
    subjects.length
  );

  return (
    <div className="subjects-layout">

      {/* Sidebar */}
      <aside className="">
        < SideBar />
      
      </aside>

      {/* Main Content */}
      <main className="subjects-main">

        <header className="subjects-header">
          <div>
            <h1>My Subjects</h1>
            <p>Manage your subjects and track your semester preparation.</p>
          </div>

          <Link to="/upload" className="subjects-add-btn">
            + Upload Materials
          </Link>
        </header>

        {/* Welcome Banner */}
        <section className="subjects-banner">
          <div>
            <span>YOUR SEMESTER AT A GLANCE</span>
            <h2>Keep Learning. Keep Growing.</h2>
            <p>Stay organized and make progress in every subject.</p>
          </div>
          <div className="subjects-banner-icon">✦</div>
        </section>

        {/* Statistics */}
        <section className="subjects-stats">
          <div className="subjects-stat-card">
            <span>Total Subjects</span>
            <h2>{subjects.length}</h2>
            <small>Semester subjects</small>
          </div>

          <div className="subjects-stat-card">
            <span>Study Materials</span>
            <h2>
              {subjects.reduce((total, subject) => total + subject.materials, 0)}
            </h2>
            <small>Available resources</small>
          </div>

          <div className="subjects-stat-card">
            <span>Average Progress</span>
            <h2>{averageProgress}%</h2>
            <small>Across all subjects</small>
          </div>
        </section>

        {/* Subject List */}
        <section className="subjects-section">

          <div className="subjects-section-heading">
            <div>
              <h2>All Subjects</h2>
              <p>Your semester subject collection.</p>
            </div>

            <input
              type="text"
              placeholder="Search subjects..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>

          <div className="subjects-grid">
            {filteredSubjects.map((subject) => (
              <div className="subject-card" key={subject.id}>

                <div className="subject-card-top">
                  <div className={`subject-card-icon ${subject.color}`}>
                    {subject.icon}
                  </div>

                  <span className="subject-code">{subject.code}</span>
                </div>

                <h3>{subject.name}</h3>

                <p className="subject-material-count">
                  {subject.materials} study materials
                </p>

                <div className="subject-progress-heading">
                  <span>Preparation Progress</span>
                  <strong>{subject.progress}%</strong>
                </div>

                <div className="subject-progress-track">
                  <div
                    className={`subject-progress-fill ${subject.color}`}
                    style={{ width: `${subject.progress}%` }}
                  />
                </div>

                <div className="subject-card-actions">
                  <Link to="/upload">Materials</Link>
                  <Link to="/ai-assistant">Ask AI →</Link>
                </div>

              </div>
            ))}
          </div>

          {filteredSubjects.length === 0 && (
            <div className="subjects-empty">
              <h3>No subjects found</h3>
              <p>Try searching with another subject name.</p>
            </div>
          )}

        </section>

      </main>
    </div>
  );
}

export default MySubjects;
