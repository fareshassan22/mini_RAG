This is a mini implementation of the RAG model for question answering.

Quick start:

1. Install deps: `pip install -r requirements.txt`
2. Copy env: `cp .env.example .env` and fill keys
3. Start Mongo (docker): `cd docker && docker compose up -d`
4. Run API: `uvicorn main:app --reload --host 0.0.0.0 --port 5000`

Deployment (Docker Compose):

1. Build and start services
   - `cd docker`
   - `docker compose up -d --build`

2. API will be available at `http://localhost:5000`

Advanced (tut-017 style services):
- PostgreSQL + PgVector for vector storage
- Redis, Celery worker/beat, and Flower for async processing
- Prometheus + Grafana for monitoring
- Alembic for database migrations

Services:
- API: http://localhost:5000
- Flower (Celery dashboard): http://localhost:5555
- Grafana: http://localhost:3000 (admin/password from env)
- Prometheus: http://localhost:9090

Environment variables needed:
- DATABASE_URL=postgresql://postgres:password@postgres:5432/mini_rag
- REDIS_URL=redis://redis:6379/0
- POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD
- GRAFANA_PASSWORD (default: admin)

Notes:
- Ensure `.env` exists at project root with valid API keys and settings.
- MongoDB persists in `docker/mongodb`; Qdrant local storage in `database/qdrant_db`.

