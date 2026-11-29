# 🏗️ Thinkly — Architecture

This document describes the internal architecture of Thinkly: how modules communicate, how data flows, and what responsibilities each layer owns.

---

## High-Level Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                        Streamlit UI                            │
│  app.py  │  pages/mcq_page.py  │  pages/viva_page.py  │  ...  │
└────────────────────┬───────────────────────────────────────────┘
                     │
        ┌────────────▼────────────┐
        │      Auth Layer         │
        │  auth/authentication.py │
        └────────────┬────────────┘
                     │
        ┌────────────▼────────────┐
        │    Business Logic        │
        │  mcq/   written/  viva/ │
        └────────────┬────────────┘
                     │
        ┌────────────▼────────────┐
        │      RAG Pipeline       │
        │  rag/rag_pipeline.py    │
        │  rag/document_processor │
        │  rag/vector_store.py    │
        └──────┬──────────┬───────┘
               │          │
   ┌───────────▼──┐  ┌────▼──────────┐
   │  Groq LLM    │  │  ChromaDB     │
   │  llm/        │  │  data/chroma_ │
   │  groq_client │  │  db/          │
   └──────────────┘  └───────────────┘
               │
   ┌───────────▼──────────────┐
   │  Database (SQLite)       │
   │  database/db_manager.py  │
   │  database/models.py      │
   └──────────────────────────┘
```

---

## Module Breakdown

### `app.py` — Entry Point
- Initialises the Streamlit app, sets page config and global CSS.
- Routes between the login/register flow and the main learning dashboard.
- Orchestrates sidebar navigation between MCQ, Written, and Viva modes.

### `auth/` — Authentication
| File | Responsibility |
|---|---|
| `authentication.py` | Login, registration, session management, password hashing (bcrypt), admin bootstrap |

### `config/` — Configuration
| File | Responsibility |
|---|---|
| `settings.py` | Centralised constants: app title, DB path, model names, chunk sizes, etc. |

### `database/` — Persistence
| File | Responsibility |
|---|---|
| `db_manager.py` | CRUD operations against SQLite (users, sessions, quiz results) |
| `models.py` | Schema definitions (User, Session, QuizResult) |

### `rag/` — Retrieval-Augmented Generation
| File | Responsibility |
|---|---|
| `document_processor.py` | Parses PDF/text, splits into overlapping chunks |
| `vector_store.py` | Wraps ChromaDB — embed, upsert, similarity search |
| `rag_pipeline.py` | End-to-end pipeline: ingest document → store → retrieve relevant chunks |

### `llm/` — Language Model Client
| File | Responsibility |
|---|---|
| `groq_client.py` | Thin wrapper around the Groq API (chat completions, retries) |
| `prompts.py` | Prompt templates for MCQ, written, and viva generation |

### `mcq/`, `written/`, `viva/` — Question Generators
Each module exposes a single generator class that:
1. Receives retrieved context chunks from the RAG pipeline.
2. Fills the relevant prompt template.
3. Calls `groq_client` and parses the structured response.

### `pages/` — Streamlit Pages
| File | UI Page |
|---|---|
| `mcq_page.py` | MCQ quiz UI: render questions, capture answers, show score |
| `written_page.py` | Written practice UI: submit answers, display AI feedback |
| `viva_page.py` | Viva chat UI: multi-turn conversation |
| `admin_dashboard.py` | Admin stats, user management, system health |

### `utils/` — Shared Helpers
Utility functions used across modules (text cleaning, formatting, logging helpers).

---

## Data Flow — Document Upload to Question

```
1. User uploads PDF/text
2. document_processor splits into chunks
3. vector_store embeds chunks → stored in ChromaDB
4. User selects mode (MCQ / Written / Viva)
5. User topic query → vector_store.search() → top-k chunks
6. Chunks + prompt template → groq_client.chat()
7. LLM response parsed → rendered in Streamlit UI
8. Result saved to SQLite via db_manager
```

---

## Technology Stack

| Layer | Technology |
|---|---|
| UI | Streamlit |
| LLM | Groq (Llama 3 / Mixtral) |
| Vector DB | ChromaDB |
| Relational DB | SQLite |
| Embeddings | Sentence-Transformers (via ChromaDB default) |
| Auth | bcrypt + Streamlit session state |
| Containerisation | Docker / Docker Compose |
| CI/CD | Jenkins |

