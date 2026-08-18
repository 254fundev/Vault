from fastapi import FastAPI
from app.api import auth
from app.core.config import settings
from app.core.logging import setup_logging

app = FastAPI(title="Knowledge Vault - Backend (Phase 1)")

setup_logging(app)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

@app.get("/api/health")
async def health():
    return {"status": "ok"}
