import pytest
from httpx import AsyncClient
from app.main import app
from app.db.session import Base, engine
import asyncio

@pytest.mark.asyncio
async def test_register_and_login():
    # create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/api/auth/register", json={"email":"test@example.com","password":"password123"})
        assert r.status_code == 200
        data = r.json()
        assert data["email"] == "test@example.com"

        r2 = await ac.post("/api/auth/login", json={"email":"test@example.com","password":"password123"})
        assert r2.status_code == 200
        token_data = r2.json()
        assert "access_token" in token_data
