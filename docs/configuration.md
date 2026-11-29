# ⚙️ Thinkly — Configuration Reference

All tuneable settings live in `config/settings.py`. Override sensitive values via `.streamlit/secrets.toml` or environment variables.

---

## `config/settings.py` — Full Reference

| Setting | Default | Description |
|---|---|---|
| `APP_TITLE` | `"📚 AI Study Assistant - Thinkly"` | Browser tab and page title |
| `APP_VERSION` | `"1.0.0"` | Displayed in sidebar footer |
| `DB_PATH` | `"data/thinkly.db"` | SQLite database file path |
| `CHROMA_PATH` | `"data/chroma_db"` | ChromaDB persistence directory |
| `UPLOAD_PATH` | `"data/uploads"` | Uploaded documents directory |
| `GROQ_MODEL` | `"llama3-8b-8192"` | Default Groq model ID |
| `MAX_TOKENS` | `2048` | Max tokens per LLM response |
| `TEMPERATURE` | `0.7` | LLM sampling temperature |
| `CHUNK_SIZE` | `1000` | Characters per document chunk |
| `CHUNK_OVERLAP` | `200` | Overlap between chunks |
| `TOP_K_RESULTS` | `5` | Top-k chunks retrieved per query |
| `MAX_MCQ_QUESTIONS` | `10` | Maximum MCQs generated per session |
| `ADMIN_EMAIL` | `"admin@thinkly.local"` | Default admin email |
| `SESSION_TIMEOUT` | `3600` | Session timeout in seconds |

---

## Secrets (`.streamlit/secrets.toml`)

```toml
# Required
GROQ_API_KEY = "gsk_..."

# Optional — overrides settings.py defaults
ADMIN_PASSWORD  = "change_me"
DB_PATH         = "data/thinkly.db"
```

---

## Environment Variables

You can also pass secrets as environment variables (useful for Docker/CI):

```bash
export GROQ_API_KEY="gsk_..."
export ADMIN_PASSWORD="change_me"
```

Or in `docker-compose.yml`:

```yaml
environment:
  - GROQ_API_KEY=${GROQ_API_KEY}
  - ADMIN_PASSWORD=${ADMIN_PASSWORD}
```

---

## Available Groq Models

| Model ID | Context | Best For |
|---|---|---|
| `llama3-8b-8192` | 8 192 tokens | Fast, everyday questions |
| `llama3-70b-8192` | 8 192 tokens | Higher accuracy |
| `mixtral-8x7b-32768` | 32 768 tokens | Long document context |
| `gemma-7b-it` | 8 192 tokens | Lightweight alternative |

Change the active model via `GROQ_MODEL` in `settings.py` or via the Admin Dashboard.

---

## Streamlit Config (`.streamlit/config.toml`)

```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#0f0f23"
secondaryBackgroundColor = "#1a1a3e"
textColor = "#ffffff"

[server]
maxUploadSize = 200   # MB
port = 8501
```

> [!TIP]
> Increase `maxUploadSize` for large PDF textbooks.

