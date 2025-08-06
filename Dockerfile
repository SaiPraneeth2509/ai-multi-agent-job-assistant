# Use Python base image
FROM python:3.10-bullseye

# Environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Install system packages needed for development
RUN apt-get update && apt-get install -y \
    build-essential \
    libpoppler-cpp-dev \
    git \
    curl \
    cmake \
    libopenblas-dev \
    libomp-dev \
    python3-dev \
    pkg-config \
    nano \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN pip install --upgrade pip setuptools wheel

# Copy all project files
COPY . /app/

# Expose Streamlit port
EXPOSE 8501

# Streamlit configuration
RUN mkdir -p ~/.streamlit && \
    echo "[server]\nheadless = true\nport = 8501\nenableCORS = false\n" > ~/.streamlit/config.toml

# Start with a bash shell (you can exec inside container)
CMD ["/bin/bash"]
