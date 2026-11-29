# 📋 Thinkly — Changelog

All notable changes to this project are documented here.  
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/). Versioning follows [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

### Added
- `docs/` folder with full project documentation
- Rebranded from StudyBot → **Thinkly** throughout the codebase

---

## [1.0.0] — 2025-01-01

### Added
- Initial release of the AI-powered study assistant
- **MCQ Generator**: Auto-generate multiple-choice questions from uploaded PDFs
- **Written Practice**: Open-ended question generation with AI-graded feedback
- **Viva Simulator**: Multi-turn conversational oral exam simulation
- **RAG Pipeline**: ChromaDB-backed semantic search over uploaded study material
- **Authentication**: User registration, login, and session management
- **Admin Dashboard**: User management, session monitoring, and system health
- **Docker Support**: `Dockerfile` and `docker-compose.yml` for containerised deployment
- **Jenkins CI/CD**: `Jenkinsfile` for automated build, test, and deploy pipeline
- **Multi-platform Deployment**: Guides for AWS EC2, Streamlit Cloud, PythonAnywhere, and Docker
- Groq LLM integration (Llama 3, Mixtral models)
- SQLite persistence for users, sessions, and quiz results
- Streamlit-based dark-themed UI

### Configuration
- Centralised settings via `config/settings.py`
- Secrets management via `.streamlit/secrets.toml`

---

## Versioning Policy

| Bump | When |
|---|---|
| **MAJOR** (X.0.0) | Breaking changes to the public API or database schema |
| **MINOR** (1.X.0) | New features, backwards-compatible |
| **PATCH** (1.0.X) | Bug fixes and minor improvements |

