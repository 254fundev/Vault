# README for Vault Phase 1

This repository contains Phase 1 implementation scaffold for Knowledge Vault.

To run locally with Docker Compose:

1. Copy .env.example to .env and customize values.
2. docker compose up --build

Services:
- backend: FastAPI app
- postgres: PostgreSQL with pgvector image
- redis: Redis
- frontend: Next.js placeholder
- worker: placeholder for Celery worker

