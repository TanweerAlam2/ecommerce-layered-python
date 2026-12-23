# Stage 1: Python base image
FROM python:3.12-slim

# Stage 2: Set working directory
WORKDIR /app

# Stage 3: Create persistent data directory
RUN mkdir -p /app/data

# Stage 4: Copy requirements
COPY requirements.txt .

# Stage 5: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Stage 6: Copy application source
COPY app/ ./app/

# Stage 7: Set database location
ENV DATABASE_URL=sqlite:////app/data/ecommerce.db

# Stage 8: Expose application port
EXPOSE 8000

# Stage 9: Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]