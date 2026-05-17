"""
EngAI — Auth router (8-bosqich: Docker & PostgreSQL moslashtirilgan)
Register, Login, Me, Refresh, Logout
"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta

# To'g'rilangan mutloq importlar (src. qo'shimchasi bilan)
from src.database import get_db
from src.models.user import User
from src.services.user_service import create_user, authenticate_user, get_all_users
from src.services.auth_service import create_access_token
from src.dependencies import get_current_user, get_current_admin

router = APIRouter(prefix="/auth", tags=["Auth"])


# ── Pydantic modellari ────────────────────────────────

class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    email: str
    name: str
    expires_in: int = 1800          # 30 daqiqa (sekund)


class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    is_active: bool
    is_admin: bool
    created_at: str


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


# ── Endpointlar ───────────────────────────────────────

@router.post("/register")
async def register(data: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """Yangi foydalanuvchi ro'yxatdan o'tkazish."""
    if len(data.password) < 6:
        raise HTTPException(status_code=400, detail="Parol kamida 6 ta belgi bo'lishi kerak")

    try:
        user = await create_user(db, name=data.name, email=data.email, password=data.password)
        # Ro'yxatdan o'tgandan keyin darhol token berish
        token = create_access_token({"sub": user.id, "email": user.email})
        return {
            "message": "Ro'yxatdan o'tish muvaffaqiyatli! ✅",
            "access_token": token,
            "token_type": "bearer",
            "user_id": user.id,
            "email": user.email,
            "name": user.name,
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    """Login — JWT token qaytaradi."""
    user = await authenticate_user(db, email=data.email, password=data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Email yoki parol noto'g'ri")

    token = create_access_token(
        data={"sub": user.id, "email": user.email},
        expires_delta=timedelta(minutes=30),
    )
    return TokenResponse(
        access_token=token,
        user_id=user.id,
        email=user.email,
        name=user.name,
    )


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """Joriy foydalanuvchi ma'lumotlari — 🔒 Token kerak."""
    return UserResponse(
        id=current_user.id,
        name=current_user.name,
        email=current_user.email,
        is_active=current_user.is_active,
        is_admin=current_user.is_admin,
        created_at=str(current_user.created_at),
    )


@router.post("/refresh")
async def refresh_token(current_user: User = Depends(get_current_user)):
    """Yangi token olish — 🔒 Token kerak."""
    new_token = create_access_token(
        data={"sub": current_user.id, "email": current_user.email},
        expires_delta=timedelta(minutes=30),
    )
    return {
        "access_token": new_token,
        "token_type": "bearer",
        "message": "Token yangilandi ✅",
    }


@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    """Chiqish — 🔒 Token kerak. (Client tokenni o'chiradi)"""
    return {
        "message": f"Xayr, {current_user.name}! Chiqish muvaffaqiyatli 👋",
        "user_id": current_user.id,
    }


@router.get("/users", response_model=list[UserResponse])
async def list_users(admin: User = Depends(get_current_admin), db: AsyncSession = Depends(get_db)):
    """Barcha foydalanuvchilar — 🔒 Faqat Admin."""
    users = await get_all_users(db)
    return [
        UserResponse(
            id=u.id, name=u.name, email=u.email,
            is_active=u.is_active, is_admin=u.is_admin,
            created_at=str(u.created_at),
        )
        for u in users
    ]