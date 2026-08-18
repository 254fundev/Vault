from pydantic import BaseSettings, AnyUrl
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://vault_user:password@postgres:5432/vault"
    REDIS_URL: str = "redis://redis:6379/0"

    JWT_SECRET: str = "CHANGE_ME"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    UPLOAD_DIRECTORY: str = "./storage/uploads"
    MAX_UPLOAD_SIZE_MB: int = 100

    LLM_PROVIDER: str = "local"

    class Config:
        env_file = ".env"

settings = Settings()
