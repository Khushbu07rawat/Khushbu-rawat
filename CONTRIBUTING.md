# Contributing to Prepzyra

Thank you for contributing to Prepzyra!

This document defines the development guidelines and collaboration workflow that every team member must follow while working on this project.

Our goal is to maintain clean, organized, understandable and maintainable code while allowing all team members to develop their modules independently.

---

## 1. Getting Started

Before starting development:

1. Make sure you have access to the Prepzyra GitHub repository.
2. Install Git and the required development tools.
3. Clone the repository to your local machine.

```bash
git clone https://github.com/YOUR_USERNAME/prepzyra.git

cd prepzyra
```

4. Switch to the development branch.

```bash
git checkout develop
git pull origin develop
```

---

## 2. Branch Management Rules

Prepzyra follows a feature-based branching strategy.

| Branch | Purpose |
|---|---|
| `main` | Stable and tested project code |
| `develop` | Main integration branch |
| `feature/*` | Development of new features |
| `fix/*` | Bug fixes |
| `docs/*` | Documentation updates |

### Branch Naming Convention

Use meaningful and descriptive branch names.

Examples:

```text
feature/user-authentication
feature/pdf-extraction
feature/rag-chunking
feature/pyq-analysis
feature/dashboard-ui

fix/login-validation
fix/document-upload

docs/api-documentation
docs/readme-update
```

Avoid names such as:

```text
new-branch
my-work
test123
final-code
```

### Creating a New Branch

Always create your branch from the latest `develop` branch.

```bash
git checkout develop

git pull origin develop

git checkout -b feature/your-feature-name
```

Do not directly develop features on `main` or `develop`.

---

## 3. Commit Guidelines

Write meaningful commit messages describing the changes.

Use the following prefixes:

| Prefix | Purpose |
|---|---|
| `feat:` | New functionality |
| `fix:` | Bug fixes |
| `docs:` | Documentation |
| `refactor:` | Code improvements |
| `test:` | Adding or updating tests |
| `chore:` | Configuration and maintenance |

Examples:

```bash
git commit -m "feat: implement PDF extraction"

git commit -m "fix: resolve login validation issue"

git commit -m "docs: update API documentation"

git commit -m "test: add RAG retrieval tests"
```

Avoid vague commit messages such as:

- updated code
- final changes
- latest work
- new files

---

## 4. Module Development Guidelines

Each developer is responsible for maintaining their assigned module.

Before creating a new module:

1. Check the existing repository structure.
2. Check whether the functionality already exists.
3. Coordinate with the relevant module owner.
4. Follow the agreed API and data formats.
5. Keep module-specific code in its designated directory.
6. Add appropriate tests and documentation.

### Module Ownership

| Directory | Responsible Member |
|---|---|
| `frontend/` | Shivani |
| `backend/` | Khushbu |
| `pipeline/` | Anish |
| `rag/` | Nikhil |
| `llm/` | Aditya |
| `db/` | Manan |

If a change affects another module, coordinate with its owner before implementation.

Module ownership does not prevent other team members from contributing to that module.

---

## 5. Pull Request (PR) Guidelines

All completed work must be submitted through a Pull Request.

### PR Workflow

1. Complete your work on your feature branch.
2. Test your changes locally.
3. Commit and push your code.
4. Open a Pull Request on GitHub.
5. Select `develop` as the base branch.
6. Provide a clear explanation of your changes.
7. Wait for review and approval.
8. Make any requested corrections.
9. Merge only after approval and successful required checks.

### Important Rules

- Never directly push to `main`.
- Never merge your own PR without the required approval.
- Do not submit unrelated changes in one PR.
- Resolve merge conflicts before requesting final approval.
- Link the related GitHub Issue in your PR.
- Include screenshots for significant frontend changes.
- Include tests for new backend and AI functionality where applicable.

---

## 6. Coding Guidelines

### General Rules

- Write readable and understandable code.
- Use meaningful variable and function names.
- Avoid unnecessary code duplication.
- Keep functions focused on specific responsibilities.
- Add comments where logic needs explanation.
- Remove unused code and debugging statements.
- Do not modify unrelated files.

### Python Guidelines

- Follow PEP 8 conventions.
- Use meaningful function and class names.
- Use type hints where appropriate.
- Handle exceptions properly.
- Use Pydantic schemas for API validation.

### React Guidelines

- Use reusable components.
- Keep components focused and organized.
- Separate API calls from UI components.
- Use meaningful component and variable names.
- Avoid unnecessary duplication.

### Database Guidelines

- Coordinate schema changes with the database engineer.
- Use SQLAlchemy models and Alembic migrations.
- Maintain proper relationships and constraints.
- Never make uncoordinated changes to shared database tables.

---

## 7. Security Guidelines

Every contributor must follow these rules:

1. Never commit API keys, passwords or database credentials.
2. Never upload `.env` files.
3. Use `.env.example` to document required environment variables.
4. Validate user inputs and uploaded files.
5. Do not expose sensitive student information.
6. Follow authentication and authorization requirements.

If you accidentally expose a secret, notify the project lead immediately and rotate the affected credential.

---

## 8. Communication and Coordination

- Discuss major technical changes with the project lead.
- Use GitHub Issues to report bugs and request features.
- Clearly communicate development blockers.
- Coordinate changes to shared APIs and database schemas.
- Keep your assigned Issues updated.
- Avoid duplicating work already assigned to another member.

---

## 9. Definition of Done

A task is considered complete only when:

- The implementation is finished.
- The code follows project conventions.
- Relevant tests have been performed.
- Documentation is updated where necessary.
- The Pull Request has been reviewed and approved.
- The changes have been merged into `develop`.

Writing code alone does not mean that a task is completed.

---

## 10. Final Note

Every team member is responsible for maintaining the quality and stability of Prepzyra.

We encourage collaboration, knowledge sharing, clean coding practices and responsible development.

**Follow the workflow, communicate clearly and build together.**

---

**Project:** Prepzyra  
**Project Lead:** Nikhil  
**Team Size:** 6 Members
