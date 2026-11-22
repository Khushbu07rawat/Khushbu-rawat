import { useState } from "react";
import { Link, useLocation } from "react-router-dom";
import {
  GraduationCap,
  Mail,
  Lock,
  User,
  Eye,
  EyeOff,
  ArrowRight,
  BookOpen,
  Brain,
  FileText
} from "lucide-react";

import "./Auth.css";

function Auth() {
  const location = useLocation();
  const isRegister = location.pathname === "/register";

  const [showPassword, setShowPassword] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  function handleSubmit(e) {
    e.preventDefault();

    alert(
      isRegister
        ? "Registration UI completed! Backend integration is next step."
        : "Login UI completed! Backend integration is next step."
    );
  }

  return (
    <div className="auth-page">

      <div className="auth-left">
        <Link to="/" className="auth-logo">
          <GraduationCap size={30} />
          <span>Prepzyra</span>
        </Link>

        <div className="auth-message">
          <span className="auth-tag">YOUR SEMESTER, SMARTER</span>

          <h1>
            Prepare Smarter.
            <span> Achieve More.</span>
          </h1>

          <p>
            Your personal AI academic assistant to understand
            concepts, analyze question papers and prepare
            confidently for examinations.
          </p>

          <div className="auth-benefits">
            <div>
              <Brain />
              <span>AI-powered academic assistance</span>
            </div>

            <div>
              <FileText />
              <span>Smart previous year paper analysis</span>
            </div>

            <div>
              <BookOpen />
              <span>Personalized learning experience</span>
            </div>
          </div>
        </div>

        <div className="auth-bottom-text">
          © 2026 Prepzyra. All rights reserved.
        </div>
      </div>

      <div className="auth-right">
        <div className="auth-card">

          <div className="auth-mobile-logo">
            <GraduationCap size={28} />
            <span>Prepzyra</span>
          </div>

          <div className="auth-heading">
            <h2>
              {isRegister ? "Create Your Account" : "Welcome Back!"}
            </h2>

            <p>
              {isRegister
                ? "Start your smarter academic journey today."
                : "Login to continue your learning journey."}
            </p>
          </div>

          <form onSubmit={handleSubmit}>

            {isRegister && (
              <div className="form-group">
                <label>Full Name</label>
                <div className="input-wrapper">
                  <User size={18} />
                  <input
                    type="text"
                    placeholder="Enter your full name"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    required
                  />
                </div>
              </div>
            )}

            <div className="form-group">
              <label>Email Address</label>

              <div className="input-wrapper">
                <Mail size={18} />
                <input
                  type="email"
                  placeholder="Enter your email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                />
              </div>
            </div>

            <div className="form-group">
              <label>Password</label>

              <div className="input-wrapper">
                <Lock size={18} />

                <input
                  type={showPassword ? "text" : "password"}
                  placeholder="Enter your password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  minLength={6}
                  required
                />

                <button
                  type="button"
                  className="password-toggle"
                  onClick={() => setShowPassword(!showPassword)}
                  aria-label="Toggle password visibility"
                >
                  {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
                </button>
              </div>
            </div>

            {!isRegister && (
              <div className="forgot-password">
                <a href="mailto:support@prepzyra.example?subject=Password%20reset">
                  Forgot password?
                </a>
              </div>
            )}

            <button type="submit" className="auth-submit">
              {isRegister ? "Create Account" : "Login"}
              <ArrowRight size={18} />
            </button>

          </form>

          <div className="auth-divider">
            <span>or</span>
          </div>

          <button
            type="button"
            className="google-btn"
            onClick={() => alert("Google authentication will be added later.")}
          >
            <span className="google-icon">G</span>
            Continue with Google
          </button>

          <div className="auth-switch">
            {isRegister
              ? "Already have an account?"
              : "Don't have an account?"}

            {isRegister ? (
              <Link to="/login"> Login</Link>
            ) : (
              <Link to="/register"> Register</Link>
            )}
          </div>

        </div>
      </div>

    </div>
  );
}

export default Auth;
