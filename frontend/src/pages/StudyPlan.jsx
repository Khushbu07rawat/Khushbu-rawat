
import React, { useState } from "react";
import { Link } from "react-router-dom";
import "./StudyPlan.css";
import SideBar from "../components/SideBar";

function StudyPlan() {
  const [selectedDay, setSelectedDay] = useState("Monday");

  const [tasks, setTasks] = useState([
    { id: 1, subject: "Data Structures", topic: "Trees and Graphs", time: "9:00 AM", duration: "1 hour", done: false },
    { id: 2, subject: "Database Management", topic: "SQL and Normalization", time: "11:00 AM", duration: "1 hour", done: true },
    { id: 3, subject: "Operating Systems", topic: "Process Scheduling", time: "2:00 PM", duration: "1.5 hours", done: false },
    { id: 4, subject: "Computer Networks", topic: "Network Layers", time: "5:00 PM", duration: "1 hour", done: false },
  ]);

  const [newTask, setNewTask] = useState("");
  const [newSubject, setNewSubject] = useState("Data Structures");

  const days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

  const completedTasks = tasks.filter((task) => task.done).length;
  const progress = tasks.length
    ? Math.round((completedTasks / tasks.length) * 100)
    : 0;

  const toggleTask = (id) => {
    setTasks((previous) =>
      previous.map((task) =>
        task.id === id ? { ...task, done: !task.done } : task
      )
    );
  };

  const addTask = () => {
    if (!newTask.trim()) {
      alert("Please enter a topic.");
      return;
    }

    setTasks((previous) => [
      ...previous,
      {
        id: Date.now(),
        subject: newSubject,
        topic: newTask.trim(),
        time: "Not scheduled",
        duration: "1 hour",
        done: false,
      },
    ]);

    setNewTask("");
  };

  return (
    <div className="study-layout">
      <aside className="study-sidebar">
        
        <SideBar />
      </aside>

      <main className="study-main">
        <header className="study-header">
          <div>
            <h1>Study Planner</h1>
            <p>Organize your preparation and achieve your study goals.</p>
          </div>
          <Link to="/dashboard" className="study-header-btn">
            Dashboard
          </Link>
        </header>

        <section className="study-welcome">
          <div>
            <span>YOUR PREPARATION JOURNEY</span>
            <h2>Stay Consistent. Study Smarter.</h2>
            <p>Small daily steps lead to big academic achievements.</p>
          </div>
          <div className="study-welcome-icon">✦</div>
        </section>

        <section className="study-stats">
          <div className="study-stat-card">
            <span>Total Tasks</span>
            <h2>{tasks.length}</h2>
            <small>Planned study tasks</small>
          </div>
          <div className="study-stat-card">
            <span>Completed</span>
            <h2>{completedTasks}</h2>
            <small>Tasks finished</small>
          </div>
          <div className="study-stat-card">
            <span>Remaining</span>
            <h2>{tasks.length - completedTasks}</h2>
            <small>Tasks to complete</small>
          </div>
          <div className="study-stat-card">
            <span>Progress</span>
            <h2>{progress}%</h2>
            <small>Current completion</small>
          </div>
        </section>

        <section className="study-content-grid">
          <div className="study-panel">
            <div className="study-panel-heading">
              <div>
                <h3>Weekly Study Schedule</h3>
                <p>Select a day to view your study plan.</p>
              </div>
            </div>

            <div className="study-days">
              {days.map((day) => (
                <button
                  key={day}
                  className={selectedDay === day ? "selected" : ""}
                  onClick={() => setSelectedDay(day)}
                >
                  {day.slice(0, 3)}
                </button>
              ))}
            </div>

            <div className="study-task-list">
              {tasks.map((task) => (
                <div className={`study-task ${task.done ? "completed" : ""}`} key={task.id}>
                  <input
                    type="checkbox"
                    checked={task.done}
                    onChange={() => toggleTask(task.id)}
                  />

                  <div className="study-task-details">
                    <h4>{task.topic}</h4>
                    <p>{task.subject}</p>
                    <small>{task.time} · {task.duration}</small>
                  </div>

                  <span className={task.done ? "task-done" : "task-pending"}>
                    {task.done ? "Completed" : "Pending"}
                  </span>
                </div>
              ))}
            </div>
          </div>

          <div className="study-panel study-goal-panel">
            <div className="study-panel-heading">
              <div>
                <h3>Daily Progress</h3>
                <p>Your task completion overview.</p>
              </div>
            </div>

            <div className="study-progress-circle">
              <div>
                <strong>{progress}%</strong>
                <small>Completed</small>
              </div>
            </div>

            <p className="study-progress-text">
              You have completed {completedTasks} out of {tasks.length} study tasks.
              Keep going!
            </p>

            <div className="study-goal-summary">
              <span>Completed tasks</span>
              <strong>{completedTasks}/{tasks.length}</strong>
            </div>
          </div>
        </section>

        <section className="study-panel study-add-panel">
          <div className="study-panel-heading">
            <div>
              <h3>Add a Study Task</h3>
              <p>Create your own study goals.</p>
            </div>
          </div>

          <div className="study-add-form">
            <div>
              <label>Subject</label>
              <select
                value={newSubject}
                onChange={(e) => setNewSubject(e.target.value)}
              >
                <option>Data Structures</option>
                <option>Database Management</option>
                <option>Operating Systems</option>
                <option>Computer Networks</option>
              </select>
            </div>

            <div className="study-topic-input">
              <label>Topic to study</label>
              <input
                type="text"
                placeholder="e.g. Binary Search Trees"
                value={newTask}
                onChange={(e) => setNewTask(e.target.value)}
              />
            </div>

            <button onClick={addTask}>+ Add Task</button>
          </div>
        </section>
      </main>
    </div>
  );
}

export default StudyPlan;
