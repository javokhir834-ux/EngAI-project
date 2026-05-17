"""
EngAI — Health router (8-bosqich: Docker health check)
"""
from fastapi import APIRouter
from datetime import datetime
import os

from src.database import check_db_connection

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/")
async def health():
    """To'liq health check — Docker uchun."""
    db_ok = await check_db_connection()
    status = "healthy" if db_ok else "degraded"

    return {
        "status": status,
        "service": "EngAI",
        "version": os.getenv("APP_VERSION", "0.8.0"),
        "environment": os.getenv("APP_ENV", "development"),
        "time": datetime.utcnow().isoformat(),
        "checks": {
            "database": "ok" if db_ok else "error",
            "api": "ok",
        }
    }


@router.get("/ping")
async def ping():
    """Oddiy ping — tez tekshirish."""
    return {"ping": "pong"}


@router.get("/ready")
async def readiness():
    """Kubernetes/Docker readiness probe."""
    db_ok = await check_db_connection()
    if not db_ok:
        from fastapi import HTTPException
        raise HTTPException(status_code=503, detail="DB ulanmagan")
    return {"ready": True}
