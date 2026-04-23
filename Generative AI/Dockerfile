FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Install system dependencies (optional, if needed for some Python packages)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements.txt first (for caching)
COPY requirements.txt .

# Upgrade pip and install dependencies
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Now copy the rest of the application
COPY . .

# Default command
CMD ["rq", "worker", "--url", "redis://valkey:6379"]
