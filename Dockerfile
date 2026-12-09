# Dockerfile for Thinkly Streamlit Application

# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for caching)
COPY requirements.txt .

# Install CPU-only PyTorch first to avoid ~4GB of NVIDIA CUDA packages in container
RUN pip install --no-cache-dir --default-timeout=100 --index-url https://download.pytorch.org/whl/cpu torch

# Install Python dependencies
RUN pip install --no-cache-dir --default-timeout=100 -r requirements.txt

# Copy application code
COPY . .

# Create data directories
RUN mkdir -p data/uploads data/chroma_db

# Expose Streamlit default port
EXPOSE 8501

# Set environment variables
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Health check (uses PORT env var, defaults to 8501)
HEALTHCHECK CMD sh -c "curl --fail http://localhost:${PORT:-8501}/_stcore/health || exit 1"

# Run Streamlit app (defaults to port 8501; respects platform PORT env var)
CMD sh -c "streamlit run app.py --server.port=${PORT:-8501} --server.address=0.0.0.0 --server.headless=true"
