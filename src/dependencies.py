"""
EngAI — JWT dependency funksiyalari
Himoyalangan endpointlar uchun current user olish
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.services.auth_service import decode_token
from src.services.user_service import get_user_by_id
from src.models.user import User

# Bearer token sxemasi
bearer_scheme = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    """
    JWT tokendan joriy foydalanuvchini olish.
    Himoyalangan har bir endpointda ishlatiladi.
    """
    token = credentials.credentials
    payload = decode_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token yaroqsiz yoki muddati tugagan",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token ichida foydalanuvchi ID topilmadi",
        )

    user = await get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Foydalanuvchi topilmadi",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Foydalanuvchi faol emas",
        )

    return user


async def get_current_admin(current_user: User = Depends(get_current_user)) -> User:
    """Faqat admin foydalanuvchilar uchun."""
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bu amal faqat adminlar uchun",
        )
    return current_user


# Ixtiyoriy auth — token bo'lsa oladi, bo'lmasa None qaytaradi
async def get_optional_user(
    db: AsyncSession = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(
        HTTPBearer(auto_error=False)
    ),
) -> User | None:
    """Token ixtiyoriy — bo'lmasa None qaytaradi."""
    if not credentials:
        return None
    try:
        payload = decode_token(credentials.credentials)
        if not payload:
            return None
        user_id = payload.get("sub")
        return await get_user_by_id(db, user_id) if user_id else None
    except Exception:
        return None
