import { useState, useEffect } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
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

import { supabase } from "../supabase";
import "./Auth.css";

function Auth() {
  const location = useLocation();
  const navigate = useNavigate();

  const isRegister = location.pathname === "/register";

  const [showPassword, setShowPassword] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("");
  const [user, setUser] = useState(null);

  // Check existing session Manan
  useEffect(() => {
    let mounted = true;

    async function checkSession() {
      try {
        const { data, error } = await supabase.auth.getSession();

        if (error) throw error;

        if (mounted) {
          setUser(data.session?.user ?? null);
        }
      } catch (error) {
        console.error("Session error:", error.message);
      }
    }

    checkSession();

    const {
      data: { subscription },
    } = supabase.auth.onAuthStateChange((_event, session) => {
      if (mounted) {
        setUser(session?.user ?? null);
      }
    });

    return () => {
      mounted = false;
      subscription.unsubscribe();
    };
  }, []);

  // Message helper Manan
  function showMsg(text, type = "success") {
    setMessage(text);
    setMessageType(type);
  }

  // Register Manan
  async function handleRegister(e) {
    e.preventDefault();

    if (!name.trim()) {
      showMsg("Please enter your full name.", "error");
      return;
    }

    setLoading(true);
    setMessage("");

    try {
      const { data, error } = await supabase.auth.signUp({
        email: email.trim(),
        password,
        options: {
          data: {
            full_name: name.trim(),
          },
        },
      });

      if (error) throw error;

      if (data.session) {
        showMsg("Account created successfully!");
        navigate("/dashboard", { replace: true });
      } else {
        showMsg(
          "Registration successful! Please check your email to verify your account."
        );
      }
    } catch (error) {
      showMsg(error.message || "Registration failed.", "error");
    } finally {
      setLoading(false);
    }
  }

  // Login Manan
  async function handleLogin(e) {
    e.preventDefault();
    setLoading(true);
    setMessage("");

    try {
      const { data, error } = await supabase.auth.signInWithPassword({
        email: email.trim(),
        password,
      });

      if (error) throw error;

      setUser(data.user);
      showMsg("Login successful! Welcome back.");

      navigate("/dashboard", { replace: true });
    } catch (error) {
      showMsg(error.message || "Login failed.", "error");
    } finally {
      setLoading(false);
    }
  }

  // Logout Manan
  async function handleLogout() {
    setLoading(true);

    try {
      const { error } = await supabase.auth.signOut();

      if (error) throw error;

      setUser(null);
      setEmail("");
      setPassword("");
      showMsg("Logged out successfully.");
    } catch (error) {
      showMsg(error.message || "Logout failed.", "error");
    } finally {
      setLoading(false);
    }
  }

  // Google login Manan
  async function handleGoogleLogin() {
    setLoading(true);
    setMessage("");

    try {
      const { error } = await supabase.auth.signInWithOAuth({
        provider: "google",
        options: {
          redirectTo: `${window.location.origin}/`,
        },
      });

      if (error) throw error;
    } catch (error) {
      showMsg(error.message || "Google login failed.", "error");
      setLoading(false);
    }
  }

  // Forgot password Manan
  async function handleForgotPassword() {
    if (!email.trim()) {
      showMsg("Please enter your email address first.", "error");
      return;
    }

    setLoading(true);
    setMessage("");

    try {
      const { error } = await supabase.auth.resetPasswordForEmail(
        email.trim(),
        {
          redirectTo: `${window.location.origin}/reset-password`,
        }
      );

      if (error) throw error;

      showMsg("Password reset link sent. Please check your email.");
    } catch (error) {
      showMsg(error.message || "Unable to send reset email.", "error");
    } finally {
      setLoading(false);
    }
  }

  // Submit handler Manan
  function handleSubmit(e) {
    if (isRegister) {
      handleRegister(e);
    } else {
      handleLogin(e);
    }
  }

  return (
    <div className="auth-page">

      
      <div className="auth-left">

        <Link to="/" className="auth-logo">
          <GraduationCap size={30} />
          <span>Prepzyra</span>
        </Link>

        <div className="auth-message">
          <span className="auth-tag">
            YOUR SEMESTER, SMARTER
          </span>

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
              {isRegister
                ? "Create Your Account"
                : "Welcome Back!"}
            </h2>

          
          {message && (
            <div className={`auth-message-box ${messageType}`}>
              {message}
            </div>
          )}


            <p>
              {isRegister
                ? "Start your smarter academic journey today."
                : "Login to continue your learning journey."}
            </p>
          </div>

       
          {user ? (
            <div className="auth-logged-in">
              <h3>Welcome!</h3>

              <p>
                {user.user_metadata?.full_name || user.email}
              </p>

              <p>{user.email}</p>

              <button
                type="button"
                className="auth-submit"
                onClick={handleLogout}
                disabled={loading}
              >
                {loading ? "Logging out..." : "Logout"}
              </button>
            </div>
          ) : (
            <>
       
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
                        autoComplete="name"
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
                      autoComplete="email"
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
                      autoComplete={
                        isRegister
                          ? "new-password"
                          : "current-password"
                      }
                      required
                    />

                    <button
                      type="button"
                      className="password-toggle"
                      onClick={() =>
                        setShowPassword((prev) => !prev)
                      }
                      aria-label="Toggle password visibility"
                    >
                      {showPassword
                        ? <EyeOff size={18} />
                        : <Eye size={18} />}
                    </button>
                  </div>
                </div>

                {!isRegister && (
                  <div className="forgot-password">
                    <button
                      type="button"
                      onClick={handleForgotPassword}
                      disabled={loading}
                    >
                      Forgot password?
                    </button>
                  </div>
                )}

                
                <button
                  type="submit"
                  className="auth-submit"
                  disabled={loading}
                >
                  {loading
                    ? "Please wait..."
                    : isRegister
                    ? "Create Account"
                    : "Login"}

                  {!loading && <ArrowRight size={18} />}
                </button>
              </form>

            
              <div className="auth-divider">
                <span>or</span>
              </div>

              <button
                type="button"
                className="google-btn"
                onClick={handleGoogleLogin}
                disabled={loading}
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
            </>
          )}

         
        </div>
      </div>
    </div>
  );
}

export default Auth;
