# 📚 Thinkly — Project Overview

**Thinkly** is an AI-powered study assistant built with Streamlit and powered by the Groq LLM API. It enables students to upload study material and practice through three intelligent modes: MCQ quizzes, written practice, and viva (oral exam) simulation.

---

## 🎯 Purpose

Thinkly transforms passive reading into active learning. Students upload PDFs or text documents, and Thinkly generates context-aware questions using Retrieval-Augmented Generation (RAG), giving targeted, personalised practice at scale.

---

## ✨ Core Features

| Feature | Description |
|---|---|
| 📄 Document Upload | Upload PDF/text study material |
| 🧠 MCQ Generator | Auto-generate multiple-choice questions from your notes |
| ✍️ Written Practice | Open-ended questions with AI-graded feedback |
| 🎤 Viva Simulator | Conversational oral exam simulation |
| 🔐 Auth System | Secure user registration and login |
| 🛡️ Admin Dashboard | Monitor users, sessions, and system health |
| 🗄️ Vector Search | ChromaDB-backed semantic search over uploaded content |

---

## 🏗️ Architecture at a Glance

```
User ──► Streamlit UI (app.py)
           │
           ├── Auth Layer (auth/)
           ├── RAG Pipeline (rag/)  ◄──► ChromaDB
           ├── LLM Client (llm/)   ◄──► Groq API
           ├── MCQ Generator (mcq/)
           ├── Written Generator (written/)
           ├── Viva Generator (viva/)
           └── Database (database/) ◄──► SQLite
```

---

## 🔗 Related Docs

- [Architecture](./architecture.md)
- [Getting Started](./getting-started.md)
- [API Reference](./api-reference.md)
- [Configuration](./configuration.md)
- [Deployment](./deployment.md)
- [Contributing](./contributing.md)
- [Changelog](./changelog.md)

