# 🐳 Docker Commands Quick Reference for Thinkly

## 📦 Build & Run

### **Build Docker Image**
```bash
# Navigate to project directory
cd d:\pranav__all_projects\rag_chatbot

# Build image
docker build -t thinkly:latest .

# Build with custom tag
docker build -t thinkly:v1.0 .
```

### **Run Container**
```bash
# Basic run
docker run -d --name thinkly -p 8501:8501 thinkly:latest

# With environment variables
docker run -d \
  --name thinkly \
  -p 8501:8501 \
  -e GROQ_API_KEY="gsk_your_key_here" \
  -e ADMIN_PASSWORD="admin123" \
  thinkly:latest

# With volume mount (persist data)
docker run -d \
  --name thinkly \
  -p 8501:8501 \
  -e GROQ_API_KEY="gsk_your_key_here" \
  -v ${PWD}/data:/app/data \
  thinkly:latest
```

### **Using Docker Compose**
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Restart services
docker-compose restart

# Rebuild and start
docker-compose up -d --build
```

---

## 🔍 Inspect & Debug

### **Check Running Containers**
```bash
# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Show container details
docker inspect thinkly
```

### **View Logs**
```bash
# View logs
docker logs thinkly

# Follow logs (real-time)
docker logs -f thinkly

# Last 100 lines
docker logs --tail 100 thinkly
```

### **Access Container Shell**
```bash
# Access bash shell
docker exec -it thinkly /bin/bash

# Run single command
docker exec thinkly ls -la /app

# Check Python version
docker exec thinkly python --version
```

### **Resource Usage**
```bash
# View CPU/Memory usage
docker stats thinkly

# All containers
docker stats
```

---

## 🛑 Stop & Remove

### **Stop Container**
```bash
# Stop gracefully
docker stop thinkly

# Force stop
docker stop -t 0 thinkly

# Stop all running containers
docker stop $(docker ps -q)
```

### **Remove Container**
```bash
# Remove stopped container
docker rm thinkly

# Force remove (even if running)
docker rm -f thinkly

# Remove all stopped containers
docker container prune
```

### **Remove Images**
```bash
# Remove specific image
docker rmi thinkly:latest

# Remove all unused images
docker image prune -a

# Remove everything
docker system prune -a
```

---

## 🔄 Update & Restart

### **Update to New Version**
```bash
# Stop old container
docker stop thinkly
docker rm thinkly

# Pull new image (if from registry)
docker pull pranavkapratwar10/thinkly:latest

# Run new container
docker run -d \
  --name thinkly \
  -p 8501:8501 \
  -e GROQ_API_KEY="your_key" \
  -v ${PWD}/data:/app/data \
  pranavkapratwar10/thinkly:latest
```

### **Restart Container**
```bash
# Restart
docker restart thinkly

# Restart with different restart policy
docker update --restart unless-stopped thinkly
```

---

## 📤 Push to Docker Hub

### **Login to Docker Hub**
```bash
docker login
# Enter username and password
```

### **Tag Image**
```bash
# Tag with your Docker Hub username
docker tag thinkly:latest pranavkapratwar10/thinkly:latest
docker tag thinkly:latest pranavkapratwar10/thinkly:v1.0
```

### **Push Image**
```bash
# Push to Docker Hub
docker push pranavkapratwar10/thinkly:latest
docker push pranavkapratwar10/thinkly:v1.0
```

### **Pull Image**
```bash
# Pull from Docker Hub
docker pull pranavkapratwar10/thinkly:latest
```

---

## 💾 Data Management

### **Backup Data**
```bash
# Backup volume data
docker cp thinkly:/app/data ./backup/

# Create tar archive
tar -czf thinkly-backup-$(date +%Y%m%d).tar.gz data/
```

### **Restore Data**
```bash
# Restore from backup
docker cp ./backup/data thinkly:/app/

# Restart container
docker restart thinkly
```

### **Volume Management**
```bash
# List volumes
docker volume ls

# Create volume
docker volume create thinkly-data

# Inspect volume
docker volume inspect thinkly-data

# Remove unused volumes
docker volume prune
```

---

## 🌐 Networking

### **Check Port Mapping**
```bash
# Show port mappings
docker port thinkly

# Check if port is in use
netstat -ano | findstr :8501
```

### **Network Commands**
```bash
# List networks
docker network ls

# Create network
docker network create thinkly-network

# Connect container to network
docker network connect thinkly-network thinkly

# Inspect network
docker network inspect thinkly-network
```

---

## 🧪 Testing

### **Test Build**
```bash
# Build and test
docker build -t thinkly:test .

# Run tests in container
docker run --rm thinkly:test python -m pytest

# Health check
curl http://localhost:8501/_stcore/health
```

### **Interactive Testing**
```bash
# Run with shell access
docker run -it --rm thinkly:latest /bin/bash

# Test Python imports
docker run --rm thinkly:latest python -c "import streamlit; print(streamlit.__version__)"
```

---

## 🔧 Troubleshooting

### **Container Won't Start**
```bash
# Check logs for errors
docker logs thinkly

# Check if port is already in use
docker ps | grep 8501

# Run in foreground to see errors
docker run --rm -p 8501:8501 thinkly:latest
```

### **Build Fails**
```bash
# Clear build cache
docker builder prune

# Build without cache
docker build --no-cache -t thinkly:latest .

# Build with verbose output
docker build --progress=plain -t thinkly:latest .
```

### **Container is Slow**
```bash
# Check resource usage
docker stats thinkly

# Limit resources
docker run -d \
  --name thinkly \
  --memory="2g" \
  --cpus="1.5" \
  -p 8501:8501 \
  thinkly:latest
```

### **Can't Access Application**
```bash
# Check if container is running
docker ps

# Check container IP
docker inspect thinkly | grep IPAddress

# Test from inside container
docker exec thinkly curl http://localhost:8501
```

---

## 🚀 Production Best Practices

### **Run with Restart Policy**
```bash
docker run -d \
  --name thinkly \
  --restart unless-stopped \
  -p 8501:8501 \
  thinkly:latest
```

### **Run with Resource Limits**
```bash
docker run -d \
  --name thinkly \
  --memory="2g" \
  --cpus="2" \
  --restart unless-stopped \
  -p 8501:8501 \
  thinkly:latest
```

### **Run with Health Check**
```bash
docker run -d \
  --name thinkly \
  --health-cmd="curl -f http://localhost:8501/_stcore/health || exit 1" \
  --health-interval=30s \
  --health-retries=3 \
  -p 8501:8501 \
  thinkly:latest
```

---

## 📋 Complete Workflow Example

```bash
# 1. Build image
docker build -t thinkly:latest .

# 2. Test locally
docker run -d --name thinkly-test -p 8501:8501 thinkly:latest

# 3. Access and test
# Open http://localhost:8501

# 4. Stop test container
docker stop thinkly-test
docker rm thinkly-test

# 5. Tag for Docker Hub
docker tag thinkly:latest pranavkapratwar10/thinkly:latest

# 6. Push to Docker Hub
docker push pranavkapratwar10/thinkly:latest

# 7. Deploy to production server (SSH to server first)
docker pull pranavkapratwar10/thinkly:latest
docker run -d \
  --name thinkly \
  --restart unless-stopped \
  -p 8501:8501 \
  -e GROQ_API_KEY="your_key" \
  -v /var/thinkly/data:/app/data \
  pranavkapratwar10/thinkly:latest

# 8. Check health
curl http://localhost:8501/_stcore/health
docker logs -f thinkly
```

---

## 🎯 Quick Commands Cheat Sheet

| Task | Command |
|------|---------|
| Build | `docker build -t thinkly .` |
| Run | `docker run -d -p 8501:8501 thinkly` |
| Stop | `docker stop thinkly` |
| Start | `docker start thinkly` |
| Restart | `docker restart thinkly` |
| Logs | `docker logs -f thinkly` |
| Shell | `docker exec -it thinkly /bin/bash` |
| Remove | `docker rm -f thinkly` |
| Stats | `docker stats thinkly` |
| Compose Up | `docker-compose up -d` |
| Compose Down | `docker-compose down` |

---

## 💡 Tips

1. **Always use specific tags** (not just `latest`)
2. **Mount volumes** to persist data
3. **Set restart policies** for production
4. **Monitor resource usage** regularly
5. **Keep images small** (use `.dockerignore`)
6. **Use environment variables** for secrets
7. **Implement health checks**
8. **Regular backups** of volumes

---

**Need help? Check the main deployment guide: `JENKINS_DOCKER_DEPLOYMENT.md`**
