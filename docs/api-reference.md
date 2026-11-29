# 🔌 Thinkly — API Reference

Internal module APIs used throughout the codebase.

---

## `llm/groq_client.py`

### `GroqClient`

```python
from llm.groq_client import GroqClient

client = GroqClient(api_key="gsk_...", model="llama3-8b-8192")
```

#### `chat(messages, temperature, max_tokens) → str`

Send a chat completion request to Groq.

| Parameter | Type | Default | Description |
|---|---|---|---|
| `messages` | `list[dict]` | — | OpenAI-style message list `[{"role": "user", "content": "..."}]` |
| `temperature` | `float` | `0.7` | Sampling temperature |
| `max_tokens` | `int` | `2048` | Maximum response tokens |

**Returns:** The assistant's reply as a plain string.

---

## `rag/rag_pipeline.py`

### `RAGPipeline`

```python
from rag.rag_pipeline import RAGPipeline

pipeline = RAGPipeline()
```

#### `ingest_document(file_path, user_id) → str`

Process and index a document.

| Parameter | Type | Description |
|---|---|---|
| `file_path` | `str` | Absolute path to the uploaded file |
| `user_id` | `str` | Owner user ID (for namespacing) |

**Returns:** Document ID string.

#### `retrieve(query, user_id, top_k) → list[str]`

Retrieve the most relevant chunks for a query.

| Parameter | Type | Default | Description |
|---|---|---|---|
| `query` | `str` | — | Natural language query |
| `user_id` | `str` | — | Scope retrieval to this user's documents |
| `top_k` | `int` | `5` | Number of chunks to return |

**Returns:** List of chunk strings, ranked by relevance.

---

## `mcq/mcq_generator.py`

### `MCQGenerator`

```python
from mcq.mcq_generator import MCQGenerator

gen = MCQGenerator(rag_pipeline, groq_client)
questions = gen.generate(topic="photosynthesis", user_id="u1", num_questions=5)
```

#### `generate(topic, user_id, num_questions) → list[dict]`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `topic` | `str` | — | Topic or query to generate questions about |
| `user_id` | `str` | — | Used to scope RAG retrieval |
| `num_questions` | `int` | `5` | Number of MCQs to generate |

**Returns:** List of question dicts:

```json
[
  {
    "question": "What is the primary product of photosynthesis?",
    "options": ["Oxygen", "Glucose", "CO₂", "Water"],
    "answer": "Glucose",
    "explanation": "..."
  }
]
```

---

## `written/written_generator.py`

### `WrittenGenerator`

#### `generate(topic, user_id, num_questions) → list[dict]`

**Returns:**

```json
[
  {
    "question": "Explain the light-dependent reactions.",
    "model_answer": "...",
    "marks": 5
  }
]
```

#### `evaluate(question, student_answer, model_answer) → dict`

**Returns:**

```json
{
  "score": 4,
  "max_score": 5,
  "feedback": "Good explanation. You missed mentioning ATP synthesis.",
  "suggestions": ["Include ATP production", "Mention NADPH"]
}
```

---

## `viva/viva_generator.py`

### `VivaGenerator`

#### `start_session(topic, user_id) → str`

Initialises a viva session. Returns a `session_id`.

#### `respond(session_id, user_message) → str`

Sends a student message to the viva and returns the examiner's next response.

---

## `database/db_manager.py`

### `DatabaseManager`

```python
from database.db_manager import DatabaseManager

db = DatabaseManager()
```

#### Key Methods

| Method | Description |
|---|---|
| `create_user(email, password_hash, role)` | Register a new user |
| `get_user(email)` | Fetch user record by email |
| `save_quiz_result(user_id, mode, score, total)` | Persist a quiz result |
| `get_user_results(user_id)` | Retrieve all results for a user |
| `get_all_users()` | Admin: list all users |

---

## `auth/authentication.py`

### `AuthManager`

#### `login(email, password) → dict | None`

Returns the user dict on success, `None` on failure.

#### `register(email, password, name) → bool`

Creates a new user. Returns `True` on success.

#### `is_admin(user) → bool`

Returns `True` if the user has the `admin` role.

