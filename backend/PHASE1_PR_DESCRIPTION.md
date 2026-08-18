## Phase 1: Authentication and Infra

This PR adds the Phase 1 skeleton for the Knowledge Vault project, including:

- FastAPI backend scaffold with authentication (register/login) using Argon2 password hashing and JWT access/refresh token helpers.
- Alembic setup and initial migration for the users table.
- Async SQLAlchemy setup and Pydantic schemas.
- Next.js frontend skeleton with /login and /register pages that call the backend endpoints.
- Docker Compose to start backend, frontend, postgres (with pgvector image), redis, and a placeholder worker.
- .env.example and README with local run instructions.

Notes and next steps:
- The refresh endpoint is currently a stub; refresh tokens will be read from a secure httpOnly cookie.
- Tests included for basic register/login flows; CI and more tests will be added in subsequent PRs.
- Security hardening, CORS, CSRF protection, rate limiting, and additional config will be implemented in Phase 2.
