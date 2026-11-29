# 🤝 Contributing to Thinkly

Thank you for considering a contribution! This document explains the development workflow, coding standards, and PR process.

---

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/thinkly.git
   cd thinkly
   ```
3. Create a **feature branch**:
   ```bash
   git checkout -b feat/your-feature-name
   ```
4. Follow the [Getting Started](./getting-started.md) guide to set up your local environment.

---

## Development Workflow

```
fork → branch → code → test → commit → PR → review → merge
```

---

## Coding Standards

### Python

- Follow **PEP 8** (use `black` for auto-formatting).
- Type-hint all public functions.
- Docstrings on all public classes and methods (Google style).

```python
def generate(self, topic: str, user_id: str, num_questions: int = 5) -> list[dict]:
    """Generate MCQ questions from the user's uploaded documents.

    Args:
        topic: The subject or query to generate questions about.
        user_id: Scopes retrieval to this user's documents.
        num_questions: Number of questions to generate (1–20).

    Returns:
        List of question dicts with keys: question, options, answer, explanation.
    """
```

### Commits

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add viva session persistence
fix: handle empty PDF uploads gracefully
docs: update API reference for WrittenGenerator
refactor: extract chunk size to settings
test: add MCQ parser edge-case tests
```

---

## Running Tests

```bash
# All tests
python -m pytest

# Specific module
python -m pytest test_mcq_generation.py -v

# With coverage
python -m pytest --cov=. --cov-report=term-missing
```

Key test files:

| File | Tests |
|---|---|
| `test_mcq_generation.py` | MCQ generation and parsing |
| `test_written_practice.py` | Written Q&A generation and evaluation |
| `test_complete_flow.py` | End-to-end RAG → LLM → UI flow |
| `test_admin.py` | Admin dashboard and user management |
| `test_groq.py` | Groq client connectivity and retries |

---

## Pull Request Checklist

Before opening a PR, make sure:

- [ ] All existing tests pass (`pytest`)
- [ ] New functionality has tests
- [ ] Code is formatted (`black .`)
- [ ] Docstrings are updated
- [ ] `docs/` updated if behaviour changes
- [ ] `docs/changelog.md` has an entry

---

## Project Structure Conventions

```
thinkly/
├── <module>/
│   ├── __init__.py      # Public API exports
│   └── <module>.py      # Main implementation
├── pages/               # Streamlit page files only
├── tests/               # (future) consolidated test folder
└── docs/                # All documentation
```

---

## Reporting Issues

Use GitHub Issues with the appropriate label:

| Label | Use for |
|---|---|
| `bug` | Something broken |
| `enhancement` | New feature request |
| `documentation` | Docs gap or error |
| `question` | Usage questions |

Please include:
- Thinkly version (`APP_VERSION` in `settings.py`)
- Python version
- Steps to reproduce
- Expected vs actual behaviour

---

## Code of Conduct

Be respectful, inclusive, and constructive. We follow the [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).

