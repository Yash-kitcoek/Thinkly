# 🌐 Thinkly — Deployment Guide

Thinkly can be deployed to multiple platforms. Choose the one that fits your needs.

---

## Option 1 — Streamlit Community Cloud (Free, Easiest)

1. Push the repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Select the repo and set the entry point to `app.py`.
4. Under **Secrets**, paste:

```toml
GROQ_API_KEY = "gsk_..."
ADMIN_PASSWORD = "your_password"
```

5. Click **Deploy**. Done! ✅

> [!NOTE]
> Free tier sleeps after 7 days of inactivity. Upgrade for always-on hosting.

---

## Option 2 — Docker (Self-Hosted)

### Quick Start

```bash
# Clone
git clone https://github.com/Pranavkapratwar10/thinkly.git
cd thinkly

# Set secrets
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit secrets.toml with your GROQ_API_KEY

# Build and run
docker compose up --build -d
```

App is live at **http://localhost:8501**.

### Stop / Restart

```bash
docker compose down          # Stop
docker compose up -d         # Start (without rebuild)
docker compose up --build -d # Rebuild and start
```

### Environment Variables (Alternative to secrets.toml)

```bash
docker run -d \
  -p 8501:8501 \
  -e GROQ_API_KEY=gsk_... \
  -e ADMIN_PASSWORD=admin123 \
  -v $(pwd)/data:/app/data \
  --name thinkly \
  thinkly:latest
```

---

## Option 3 — AWS EC2

### Automated Setup

```bash
# On your EC2 instance (Ubuntu 22.04 recommended)
curl -sSL https://raw.githubusercontent.com/Pranavkapratwar10/thinkly/main/setup-aws-ec2.sh | bash
```

### Manual Steps

```bash
# 1. Install dependencies
sudo apt update && sudo apt install -y python3-pip python3-venv git nginx

# 2. Clone & install
git clone https://github.com/Pranavkapratwar10/thinkly.git
cd thinkly
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# 3. Configure secrets
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
nano .streamlit/secrets.toml

# 4. Run as a systemd service
sudo cp thinkly.service /etc/systemd/system/
sudo systemctl enable thinkly
sudo systemctl start thinkly
```

> [!TIP]
> Use Nginx as a reverse proxy to serve on port 80/443 with SSL via Certbot.

---

## Option 4 — Jenkins CI/CD Pipeline

The `Jenkinsfile` in the repo automates:

1. Checkout from GitHub.
2. Build Docker image.
3. Push to Docker Hub (`pranavkapratwar10/thinkly`).
4. SSH deploy to production server.

### Pipeline Stages

```
Checkout → Build Image → Run Tests → Push to Registry → Deploy
```

### Required Jenkins Credentials

| Credential ID | Type | Description |
|---|---|---|
| `docker-hub-credentials` | Username/Password | Docker Hub login |
| `production-server-ssh` | SSH Key | SSH key for the target server |
| `groq-api-key` | Secret Text | Groq API key |
| `admin-password` | Secret Text | Thinkly admin password |

---

## Option 5 — PythonAnywhere

See the detailed guide: [PYTHONANYWHERE_DEPLOYMENT.md](../PYTHONANYWHERE_DEPLOYMENT.md)

---

## Health Check

After any deployment, verify the app is working:

```bash
curl -f http://localhost:8501/_stcore/health
```

Expected response: `ok`

---

## Security Checklist

- [ ] `secrets.toml` is **not** committed to git (check `.gitignore`)
- [ ] Admin password is changed from the default
- [ ] HTTPS/SSL is configured for production
- [ ] `data/` directory is backed up regularly
- [ ] Groq API key is rotated periodically

