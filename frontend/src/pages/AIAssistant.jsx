import { useState } from "react";
import {
  GraduationCap,
  MessageCircle,
  BookOpen,
  Brain,
  Send,
  Plus,
  FileText,
  Sparkles,
  User,
  ChevronDown,
  Menu,
  Trash2
} from "lucide-react";

import { Link } from "react-router-dom";
import SideBar from "../components/SideBar";
import "./AIAssistant.css";

function AIAssistant() {
  const [subject, setSubject] = useState("Data Structures");
  const [answerType, setAnswerType] = useState("Detailed Explanation");
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [showSubjects, setShowSubjects] = useState(false);

  const subjects = [
    "Data Structures",
    "Operating Systems",
    "Database Management",
    "Computer Networks",
    "Software Engineering"
  ];

  const suggestions = [
    "Explain the concept of Stack and Queue.",
    "What is the difference between BFS and DFS?",
    "Explain Binary Search Tree with an example.",
    "Give me important 10-mark questions."
  ];

  const sendMessage = (text) => {
    const message = text.trim();

    if (!message) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", text: message }
    ]);

    setQuestion("");

    // Temporary frontend response.
    setTimeout(() => {
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: "Your question has been received! Once we connect the AI backend and uploaded study materials, Prepzyra will generate a source-based answer here."
        }
      ]);
    }, 500);
  };

  return (
    <div className="ai-layout">

      {/* Sidebar */}
      <aside className="">
        <SideBar/>
            
      </aside>

      {/* Main Chat */}
      <main className="ai-main">

        <header className="ai-header">
          <div>
            <h2>AI Study Assistant</h2>
            <p>Learn smarter with your personal AI tutor.</p>
          </div>

          <div className="ai-header-right">
            <span className="ai-status">
              <span></span> AI Assistant
            </span>
          </div>
        </header>

        <div className="ai-chat-content">

          <div className="ai-subject-selector">
            <span>Current Subject</span>

            <button onClick={() => setShowSubjects(!showSubjects)}>
              <BookOpen size={17} />
              {subject}
              <ChevronDown size={17} />
            </button>

            {showSubjects && (
              <div className="ai-subject-dropdown">
                {subjects.map((item) => (
                  <button
                    key={item}
                    onClick={() => {
                      setSubject(item);
                      setShowSubjects(false);
                    }}
                  >
                    {item}
                  </button>
                ))}
              </div>
            )}
          </div>

          {messages.length === 0 ? (
            <div className="ai-welcome">
              <div className="ai-welcome-icon">
                <Brain size={34} />
                <Sparkles size={17} />
              </div>

              <h1>What would you like to learn today?</h1>

              <p>
                Ask questions about your subjects and get clear,
                student-friendly explanations.
              </p>

              <div className="suggestion-heading">
                <Sparkles size={16} /> Suggested Questions
              </div>

              <div className="suggestion-grid">
                {suggestions.map((item, index) => (
                  <button
                    key={index}
                    onClick={() => sendMessage(item)}
                  >
                    <span>{item}</span>
                    <MessageCircle size={17} />
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="ai-messages">
              {messages.map((message, index) => (
                <div
                  className={`ai-message ${message.role}`}
                  key={index}
                >
                  <div className="message-avatar">
                    {message.role === "user" ? (
                      <User size={18} />
                    ) : (
                      <Brain size={18} />
                    )}
                  </div>

                  <div className="message-body">
                    <strong>
                      {message.role === "user" ? "You" : "Prepzyra AI"}
                    </strong>
                    <p>{message.text}</p>
                  </div>
                </div>
              ))}
            </div>
          )}

        </div>

        {/* Input Area */}
        <div className="ai-input-section">

          <div className="answer-type">
            <label htmlFor="answerType">Answer Format</label>

            <select
              id="answerType"
              value={answerType}
              onChange={(e) => setAnswerType(e.target.value)}
            >
              <option>Detailed Explanation</option>
              <option>2-Mark Answer</option>
              <option>5-Mark Answer</option>
              <option>10-Mark Answer</option>
              <option>Simple Explanation</option>
            </select>
          </div>

          <div className="ai-input-box">
            <textarea
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder={`Ask anything about ${subject}...`}
              rows={2}
              onKeyDown={(e) => {
                if (e.key === "Enter" && !e.shiftKey) {
                  e.preventDefault();
                  sendMessage(question);
                }
              }}
            />

            <button
              className="send-message-btn"
              onClick={() => sendMessage(question)}
              disabled={!question.trim()}
              aria-label="Send message"
            >
              <Send size={19} />
            </button>
          </div>

          <p className="ai-disclaimer">
            <Sparkles size={13} />
            AI-generated answers will be connected to your uploaded study materials.
          </p>

        </div>
      </main>
    </div>
  );
}

export default AIAssistant;
