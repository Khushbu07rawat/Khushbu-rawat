import React, { useState } from "react";
import { NavLink, Link } from "react-router-dom";
import "./SideBar.css";

import {
  GraduationCap,
  LayoutDashboard,
  BookOpen,
  Upload,
  Brain,
  BarChart3,
  CalendarDays,
  Menu,
  X
} from "lucide-react";

function SideBar() {
  const [menuOpen, setMenuOpen] = useState(false);

  const closeMenu = () => setMenuOpen(false);

  return (
    <>
      {/* Mobile hamburger button */}
      <button
        className="mobile-menu-btn"
        onClick={() => setMenuOpen(!menuOpen)}
        aria-label="Toggle sidebar"
      >
        {menuOpen ? <X size={24} /> : <Menu size={24} />}
      </button>

      {/* Background overlay */}
      {menuOpen && (
        <div className="sidebar-overlay" onClick={closeMenu}></div>
      )}

      {/* Sidebar */}
      <aside className={`sidebar ${menuOpen ? "mobile-open" : ""}`}>
        <div className="dashboard-logo">
          <GraduationCap size={28} />
          <span>Prepzyra</span>
        </div>

        <p className="sidebar-label">MENU</p>

        <nav className="sidebar-nav">
          <NavLink to="/dashboard" onClick={closeMenu}>
            <LayoutDashboard size={19} /> Dashboard
          </NavLink>

          <NavLink to="/subjects" onClick={closeMenu}>
            <BookOpen size={19} /> My Subjects
          </NavLink>

          <NavLink to="/upload" onClick={closeMenu}>
            <Upload size={19} /> Study Materials
          </NavLink>

          <NavLink to="/ai-assistant" onClick={closeMenu}>
            <Brain size={19} /> AI Assistant
          </NavLink>

          <NavLink to="/pyq-analysis" onClick={closeMenu}>
            <BarChart3 size={19} /> PYQ Analysis
          </NavLink>

          <NavLink to="/study-plan" onClick={closeMenu}>
            <CalendarDays size={19} /> Study Plan
          </NavLink>
        </nav>

        <div className="sidebar-bottom">
          <div className="sidebar-profile">
            <Link to="/settings" onClick={closeMenu}>
              <div className="profile-avatar">S</div>
            </Link>

            <div>
              <strong>Student</strong>
              <small>Free Account</small>
            </div>
          </div>
        </div>
      </aside>
    </>
  );
}

export default SideBar;