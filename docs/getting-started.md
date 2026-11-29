# 🚀 Getting Started with Thinkly

This guide walks you through running Thinkly locally in under five minutes.

---

## Prerequisites

| Requirement | Minimum Version |
|---|---|
| Python | 3.9+ |
| pip | 22+ |
| Groq API Key | [Get one free](https://console.groq.com) |

---

## 1. Clone the Repository

```bash
git clone https://github.com/Pranavkapratwar10/thinkly.git
cd thinkly
```

---

## 2. Create a Virtual Environment

```bash
# macOS / Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment

Copy the example secrets file and fill in your credentials:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edit `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "gsk_your_key_here"
ADMIN_PASSWORD = "your_admin_password"
```

> [!IMPORTANT]
> Never commit `secrets.toml` to version control. It is already listed in `.gitignore`.

---

## 5. Run the App

```bash
# Windows one-click
run.bat

# macOS / Linux
bash run.sh

# Manual
streamlit run app.py
```

The app opens at **http://localhost:8501**.

---

## 6. Create the Admin Account

On first launch, register a user with the email `admin@thinkly.local`, or run:

```bash
python create_admin.py
```

---

## Quick-Start with Docker

```bash
# Build and start
docker compose up --build

# Stop
docker compose down
```

The app will be available at **http://localhost:8501**.

---

## Folder Structure After Setup

```
THINKLY - Major Project/
├── app.py                 # Entry point
├── requirements.txt
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml       # ← your credentials (git-ignored)
├── data/
│   ├── uploads/           # Uploaded study materials
│   └── chroma_db/         # Vector database
└── ...
```

---

## Next Steps

- 📖 Read [Architecture](./architecture.md) to understand how modules fit together.
- ⚙️ See [Configuration](./configuration.md) for all tuneable settings.
- 🌐 Ready to deploy? See [Deployment](./deployment.md).

