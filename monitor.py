"""
EngAI — Monitoring router
Metrikalar, statistika, tizim holati
"""
import os
import sys
import psutil
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from loguru import logger

from core.metrics import metrics
from dependencies import get_current_admin
from models.user import User

router = APIRouter(prefix="/monitor", tags=["Monitoring"])

# Server ishga tushgan vaqt
_START_TIME = datetime.utcnow()


@router.get("/stats")
async def get_stats(admin: User = Depends(get_current_admin)):
    """
    Tizim statistikasi — 🔒 Faqat Admin.

    So'nggi 60 daqiqa ichidagi:
    - Request soni va xatolik darajasi
    - AI chaqiruv statistikasi
    - Tizim resurslari
    """
    stats = metrics.get_stats()

    # Tizim resurslari
    uptime_sec = (datetime.utcnow() - _START_TIME).total_seconds()
    stats["system"] = {
        "uptime_seconds":  int(uptime_sec),
        "uptime_human":    _format_uptime(uptime_sec),
        "cpu_percent":     psutil.cpu_percent(interval=0.1),
        "memory_percent":  psutil.virtual_memory().percent,
        "memory_used_mb":  round(psutil.virtual_memory().used / 1024 / 1024),
        "python_version":  sys.version.split()[0],
        "environment":     os.getenv("APP_ENV", "development"),
        "version":         os.getenv("APP_VERSION", "0.10.0"),
    }

    return stats


@router.get("/health/detailed")
async def detailed_health():
    """To'liq health check — barcha komponentlar."""
    from database import check_db_connection

    db_ok = await check_db_connection()

    # Redis tekshiruvi
    redis_ok = await _check_redis()

    # Disk joy
    disk = psutil.disk_usage("/")
    disk_ok = disk.percent < 90

    all_ok = db_ok and disk_ok
    status = "healthy" if all_ok else "degraded"

    return {
        "status": status,
        "timestamp": datetime.utcnow().isoformat(),
        "version": os.getenv("APP_VERSION", "0.10.0"),
        "checks": {
            "database": {"status": "ok" if db_ok else "error"},
            "redis":    {"status": "ok" if redis_ok else "unavailable"},
            "disk":     {
                "status":   "ok" if disk_ok else "warning",
                "used_pct": round(disk.percent, 1),
                "free_gb":  round(disk.free / 1024**3, 1),
            },
            "memory": {
                "status":   "ok" if psutil.virtual_memory().percent < 85 else "warning",
                "used_pct": psutil.virtual_memory().percent,
            },
        },
    }


@router.get("/logs/recent")
async def recent_logs(
    lines: int = 50,
    admin: User = Depends(get_current_admin),
):
    """So'nggi log qatorlari — 🔒 Faqat Admin."""
    log_file = "logs/errors.log"
    if not os.path.exists(log_file):
        return {"logs": [], "message": "Log fayl hali yaratilmagan"}

    try:
        with open(log_file, "r", encoding="utf-8") as f:
            all_lines = f.readlines()
        recent = all_lines[-lines:]
        return {
            "file": log_file,
            "total_lines": len(all_lines),
            "showing": len(recent),
            "logs": [line.strip() for line in recent],
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Log o'qish xatosi: {e}")


@router.post("/log-test")
async def test_logging(admin: User = Depends(get_current_admin)):
    """Logging tizimini test qilish — 🔒 Admin."""
    logger.debug("🔵 DEBUG test xabari")
    logger.info("🟢 INFO test xabari")
    logger.warning("🟡 WARNING test xabari")
    logger.error("🔴 ERROR test xabari (bu haqiqiy xato emas)")
    return {"message": "Barcha log darajalarida test xabarlar yuborildi ✅"}


# ── Yordamchi funksiyalar ─────────────────────────────

def _format_uptime(seconds: float) -> str:
    d, rem = divmod(int(seconds), 86400)
    h, rem = divmod(rem, 3600)
    m, s   = divmod(rem, 60)
    if d:    return f"{d}k {h}s {m}d"
    if h:    return f"{h}s {m}d"
    return f"{m}d {s}s"


async def _check_redis() -> bool:
    try:
        import redis.asyncio as aioredis
        url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
        r = aioredis.from_url(url, socket_connect_timeout=2)
        await r.ping()
        await r.aclose()
        return True
    except Exception:
        return False
