# prepzyra
AI-powered academic assistant and exam preparation platform featuring RAG-based document Q&amp;A, PYQ analytics, important topic prediction and personalized study planning.
# 🎓 Prepzyra

### AI-Powered Academic Assistant & Exam Preparation Platform

Prepzyra is an AI-powered academic workspace designed to simplify university exam preparation. It combines document intelligence, Retrieval-Augmented Generation (RAG), Previous Year Question Paper (PYQ) analysis, important topic identification and personalized study planning.

Unlike general-purpose AI chatbots, Prepzyra focuses on students' own academic materials to provide relevant, source-grounded answers with document and page references.

**Project Status:** Under Development 🚧

---

## 🎯 Our Vision

To make academic preparation smarter, more organized and accessible by combining students' learning materials with AI-powered assistance.

## 💡 Key Features

- **Student Workspace:** Organize semesters, subjects and academic resources.
- **Study Material Management:** Upload PDF, DOCX, TXT and scanned documents.
- **AI-Powered Q&A:** Ask questions from uploaded academic materials using RAG.
- **Source Citations:** Generate answers with relevant document and page references.
- **PYQ Analysis:** Analyze previous-year question papers and identify repeated questions.
- **Important Topics:** Identify high-priority topics using historical examination trends.
- **Study Planner:** Generate personalized daily and weekly revision schedules.
- **Collaborative Teams:** Share academic resources and collaborate with classmates.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, HTML, CSS, JavaScript |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL, SQLAlchemy |
| Vector Search | pgvector |
| AI & LLM | OpenAI API / Gemini API |
| Embeddings | Sentence Transformers |
| Document Processing | PyMuPDF, python-docx |
| OCR | Tesseract / PaddleOCR |
| Version Control | Git & GitHub |
| Deployment | Docker & Docker Compose |

## 🏗️ Project Architecture

```text
                  STUDENT
                     |
                     v
              REACT FRONTEND
                     |
                     v
              FASTAPI BACKEND
                     |
          +----------+----------+
          |          |          |
          v          v          v
       DOCUMENT     RAG        LLM
       PIPELINE    ENGINE     SERVICE
          |          |          |
          +----------+----------+
                     |
                     v
             POSTGRESQL + PGVECTOR
                     |
                     v
           GROUNDED AI RESPONSES
              WITH CITATIONS
```

## 📂 Project Modules

1. Authentication & Student Workspace
2. Overview Dashboard
3. Study Material Management
4. Source-Grounded Q&A Assistant
5. Previous Year Question Paper Analysis
6. Important Topics & Revision Priority
7. Personalized Study Planner
8. Collaborative Teams & Shared Resources

## 👥 Project Team

| Member | Role |
|---|---|
| Nikhil | Team Leader & RAG Architect |
| Aditya | AI & Prompt Engineer |
| Khushbu | Backend Developer |
| Shivani | Frontend Developer |
| Manan | Database Engineer |
| Anish | Document & PYQ Specialist |

## 🔀 Development Workflow

Prepzyra follows a collaborative Git workflow.

- `main` – Stable and tested project code.
- `develop` – Integration branch for completed features.
- `feature/*` – New feature development.
- `fix/*` – Bug fixes.
- `docs/*` – Documentation updates.

All contributions must be submitted through Pull Requests.

Direct commits to protected branches are not permitted.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before contributing.

## 📅 Development Roadmap

| Phase | Focus |
|---|---|
| Phase 1 | Architecture, database and project foundation |
| Phase 2 | Document processing and RAG implementation |
| Phase 3 | PYQ analysis and important topic identification |
| Phase 4 | Study planner, testing and deployment |

## 🤝 Contributing

We welcome contributions from all Prepzyra team members.

Before contributing:

1. Read the contribution guidelines.
2. Check existing GitHub Issues.
3. Create a separate feature branch.
4. Follow the project's coding conventions.
5. Test your changes.
6. Submit a Pull Request for review.

## 🔐 Security

- Never commit API keys, passwords or credentials.
- Keep environment variables in local `.env` files.
- Do not upload private student data.
- Follow the project's authentication and authorization guidelines.

## 📌 Project Information

- **Project Name:** Prepzyra
- **Project Type:** AI & Software Engineering
- **Team Size:** 6 Members
- **Project Lead:** Nikhil
- **Repository:** GitHub

---

*Building a smarter way to learn, prepare and succeed.* 🚀
