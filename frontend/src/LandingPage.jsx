import { Link } from "react-router-dom";
import {
  GraduationCap,
  BookOpen,
  Brain,
  FileText,
  Lightbulb,
  ArrowRight,
  Upload,
  Search,
  Sparkles,
  Menu,
  X,
  CheckCircle2,
  BarChart3,
  MessageCircle,
  Target
} from "lucide-react";

import { useState } from "react";
import "./App.css";

function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <nav className="navbar">
      <a href="#home" className="logo">
        <div className="logo-icon">
          <GraduationCap size={25} />
        </div>
        <span>Prepzyra</span>
      </a>

      <div className={`nav-links ${menuOpen ? "active" : ""}`}>
        <a href="#home" onClick={() => setMenuOpen(false)}>Home</a>
        <a href="#features" onClick={() => setMenuOpen(false)}>Features</a>
        <a href="#how-it-works" onClick={() => setMenuOpen(false)}>How It Works</a>
        <a href="#about" onClick={() => setMenuOpen(false)}>About</a>
      </div>

      <div className="nav-actions">
        <Link to="/login" className="login-btn primary-btn nav-cta">
          Login
        </Link>

        <Link to="/register" className="primary-btn nav-cta">
          Get Started <ArrowRight size={16} />
        </Link>
      </div>

      <button
        className="menu-btn"
        onClick={() => setMenuOpen(!menuOpen)}
        aria-label="Toggle navigation"
      >
        {menuOpen ? <X /> : <Menu />}
      </button>
    </nav>
  );
}

function Hero() {
  return (
    <section className="hero" id="home">
      <div className="hero-content">
        <div className="eyebrow">
          <Sparkles size={15} />
          Your Semester, Smarter
        </div>

        <h1>
          Your Personal
          <span> AI Study Assistant </span>
          for Every Semester.
        </h1>

        <p>
          Upload your study materials, analyze previous year
          question papers, and get AI-powered answers and
          important topic recommendations — all in one place.
        </p>

        <div className="hero-buttons">
          <Link to="/register" className="primary-btn">
            Get Started Free <ArrowRight size={18} />
          </Link>

          <a href="#how-it-works" className="secondary-btn">
            Explore Features
          </a>
        </div>

        <div className="hero-points">
          <span><CheckCircle2 size={16} /> Syllabus-based answers</span>
          <span><CheckCircle2 size={16} /> Smart PYQ analysis</span>
        </div>
      </div>

      <div className="hero-visual">
        <div className="visual-glow"></div>

        <div className="dashboard-preview">
          <div className="preview-header">
            <div className="mini-logo">
              <GraduationCap size={20} /> Prepzyra
            </div>
            <div className="avatar">S</div>
          </div>

          <div className="preview-welcome">
            <span>Welcome back 👋</span>
            <h3>Your learning dashboard</h3>
          </div>

          <div className="preview-stats">
            <div className="stat-card purple">
              <BookOpen />
              <strong>05</strong>
              <small>Subjects</small>
            </div>

            <div className="stat-card blue">
              <FileText />
              <strong>12</strong>
              <small>Materials</small>
            </div>
          </div>

          <div className="ai-card">
            <div className="ai-icon"><Brain size={22} /></div>
            <div>
              <strong>AI Study Assistant</strong>
              <p>Ask anything about your subjects</p>
            </div>
            <ArrowRight size={18} />
          </div>

          <div className="preview-bottom">
            <div>
              <BarChart3 />
              <span>PYQ Analysis</span>
            </div>
            <div>
              <Target />
              <span>Important Topics</span>
            </div>
          </div>
        </div>

        <div className="floating-card floating-one">
          <Sparkles size={18} />
          <div>
            <strong>AI Powered</strong>
            <small>Smart answers</small>
          </div>
        </div>

        <div className="floating-card floating-two">
          <CheckCircle2 size={18} />
          <div>
            <strong>Study Smarter</strong>
            <small>Prepare better</small>
          </div>
        </div>
      </div>
    </section>
  );
}

const features = [
  {
    icon: Upload,
    title: "Study Material Upload",
    description: "Upload PDFs, notes and textbooks to create your personal academic knowledge base."
  },
  {
    icon: Brain,
    title: "AI Question Answering",
    description: "Ask academic questions and receive easy-to-understand answers from your materials."
  },
  {
    icon: BarChart3,
    title: "PYQ Analysis",
    description: "Analyze previous year papers to identify repeated questions and examination trends."
  },
  {
    icon: Lightbulb,
    title: "Important Topic Prediction",
    description: "Discover potentially important topics using historical patterns and syllabus coverage."
  },
  {
    icon: MessageCircle,
    title: "Simplified Explanations",
    description: "Understand difficult concepts through clear, structured and student-friendly explanations."
  },
  {
    icon: Target,
    title: "Personalized Study Plan",
    description: "Organize your preparation and focus on topics that need more attention."
  }
];

function Features() {
  return (
    <section className="features section" id="features">
      <div className="section-heading">
        <span className="section-label">WHAT WE OFFER</span>
        <h2>Everything You Need to <span>Study Smarter</span></h2>
        <p>Powerful AI tools designed specifically for your semester preparation.</p>
      </div>

      <div className="feature-grid">
        {features.map((feature, index) => {
          const Icon = feature.icon;

          return (
            <div className="feature-card" key={index}>
              <div className="feature-icon">
                <Icon size={25} />
              </div>
              <h3>{feature.title}</h3>
              <p>{feature.description}</p>
              <a href="#how-it-works">
                Explore <ArrowRight size={15} />
              </a>
            </div>
          );
        })}
      </div>
    </section>
  );
}

function HowItWorks() {
  const steps = [
    {
      number: "01",
      icon: Upload,
      title: "Upload",
      description: "Upload your subject notes, PDFs and previous year question papers."
    },
    {
      number: "02",
      icon: Search,
      title: "Analyze",
      description: "Prepzyra processes your documents and identifies relevant information."
    },
    {
      number: "03",
      icon: Brain,
      title: "Learn",
      description: "Ask questions and get AI-powered answers with source references."
    },
    {
      number: "04",
      icon: GraduationCap,
      title: "Prepare",
      description: "Explore important topics and prepare confidently for your exams."
    }
  ];

  return (
    <section className="how-section section" id="how-it-works">
      <div className="section-heading">
        <span className="section-label">SIMPLE PROCESS</span>
        <h2>How <span>Prepzyra</span> Works</h2>
        <p>Your journey from study materials to exam preparation in four steps.</p>
      </div>

      <div className="steps-grid">
        {steps.map((step) => {
          const Icon = step.icon;

          return (
            <div className="step-card" key={step.number}>
              <span className="step-number">{step.number}</span>
              <div className="step-icon"><Icon size={27} /></div>
              <h3>{step.title}</h3>
              <p>{step.description}</p>
            </div>
          );
        })}
      </div>
    </section>
  );
}

function About() {
  return (
    <section className="about-section section" id="about">
      <div className="about-content">
        <span className="section-label">WHY PREPZYRA?</span>
        <h2>Not Just Another AI Chatbot. <span>Your Academic Partner.</span></h2>

        <p>
          Unlike general-purpose AI tools, Prepzyra focuses on
          university semester examinations. It combines your
          academic materials, syllabus and previous year papers
          to provide a more focused learning experience.
        </p>

        <ul>
          <li><CheckCircle2 /> University-oriented preparation</li>
          <li><CheckCircle2 /> Answers grounded in your documents</li>
          <li><CheckCircle2 /> Historical examination pattern analysis</li>
          <li><CheckCircle2 /> Exam-oriented answer formats</li>
        </ul>
      </div>

      <div className="about-visual">
        <div className="about-icon">
          <GraduationCap size={70} />
        </div>
        <h3>Learn Better. Prepare Smarter.</h3>
        <p>Your academic journey, powered by AI.</p>
      </div>
    </section>
  );
}

function CTA() {
  return (
    <section className="cta-section" id="get-started">
      <div className="cta-content">
        <Sparkles size={30} />
        <h2>Ready to Make Your Semester Smarter?</h2>
        <p>Bring your study materials. Let AI help you prepare better.</p>
        <Link to="/register" className="primary-btn">
            Get Started Free <ArrowRight size={18} />
        </Link>
      </div>
    </section>
  );
}

function Footer() {
  return (
    <footer className="footer">
      <a href="#home" className="logo">
        <div className="logo-icon"><GraduationCap /></div>
        <span>Prepzyra</span>
      </a>

      <p>Prepare Smart. Perform Better.</p>

      <div className="footer-links">
        <a href="#home">Home</a>
        <a href="#features">Features</a>
        <a href="#about">About</a>
        <a href="#how-it-works">How It Works</a>
      </div>

      <div className="copyright">
        © {new Date().getFullYear()} Prepzyra. All rights reserved.
      </div>
    </footer>
  );
}

function App() {
  return (
    <>
      <Navbar />
      <main>
        <Hero />
        <Features />
        <HowItWorks />
        <About />
        <CTA />
      </main>
      <Footer />
    </>
  );
}

export default App;
