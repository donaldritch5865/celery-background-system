# Celery Background Task System

This project demonstrates a distributed background task system using Celery and Redis.
The system is fully containerized using Docker and orchestrated locally using Docker Compose.
Flower is used to monitor task execution and worker status in real time.

## Components
- Celery: Background task execution
- Redis: Message broker and result backend
- Flower: Task monitoring dashboard
- Docker Compose: Local container orchestration

## How to Run
```bash
docker compose up --build
Monitoring

Access Flower dashboard at:
http://localhost:5555


Save & exit.

---

## 📦 Step 4: Stage Files

```bash
git add .


Check:

git status


You should see:

new file:   app/...
new file:   Dockerfile
new file:   docker-compose.yml
new file:   requirements.txt
new file:   README.md
new file:   .gitignore# celery-background-system
