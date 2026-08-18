from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth
from app.core.config import settings
from app.core.logging import setup_logging

app = FastAPI(title="Knowledge Vault - Backend (Phase 1)")

setup_logging(app)

# Setup CORS for local dev (frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.FRONTEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

@app.get("/api/health")
async def health():
    return {"status": "ok"}
