from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import async_session
from app.schemas.auth import RegisterRequest, LoginRequest, TokenResponse, UserRead
from app.models.user import User
from app.services.auth_service import hash_password, verify_password
from app.services.jwt import create_access_token, create_refresh_token, decode_token

router = APIRouter()

async def get_db():
    async with async_session() as session:
        yield session

@router.post("/register", response_model=UserRead)
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    user = User(email=req.email, hashed_password=hash_password(req.password))
    db.add(user)
    try:
        await db.commit()
        await db.refresh(user)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="EMAIL_ALREADY_EXISTS")
    return user

@router.post("/login", response_model=TokenResponse)
async def login(req: LoginRequest, response: Response, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(User).where(User.email == req.email))
    user = q.scalars().first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="INVALID_CREDENTIALS")
    access_token = create_access_token(str(user.id))
    refresh_token = create_refresh_token(str(user.id))
    # Set refresh token in httpOnly cookie
    response.set_cookie(key="refresh_token", value=refresh_token, httponly=True, secure=False, samesite="lax")
    return {"access_token": access_token, "expires_in": 60 * settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES}

@router.post("/refresh", response_model=TokenResponse)
async def refresh(response: Response, db: AsyncSession = Depends(get_db), refresh_token: str | None = None):
    # read cookie
    from fastapi import Request
    raise HTTPException(status_code=501, detail="Not implemented")
