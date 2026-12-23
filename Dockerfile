
FROM python:3.12-slim

WORKDIR /app

# Update Debian OS packages
RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Python environment settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Create application data directory
RUN mkdir -p /app/data

# Install Python dependencies
COPY requirements.txt .

RUN python -m pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY app/ ./app/

# Create non-root application user
RUN useradd --create-home appuser && \
    chown -R appuser:appuser /app

USER appuser

ENV DATABASE_URL=sqlite:////app/data/ecommerce.db

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
