# Stage 1: Build the React frontend
FROM node:18 AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Stage 2: Build the Python backend
FROM python:3.10-slim
WORKDIR /app

# Set environment variables for production
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend source code
COPY backend/ ./backend/

# Copy compiled frontend
COPY --from=frontend-builder /app/frontend/dist ./frontend/dist

# Expose HTTP port (React App + API) and TCP port (Raw Redis)
EXPOSE 8080
EXPOSE 6379

# Drop privileges (Security Best Practice)
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Start the application using the orchestrator
CMD ["python", "-m", "backend.main"]
