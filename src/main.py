"""
EngAI — Asosiy kirish nuqtasi (10-bosqich)
Logging + Sentry + Metrics + Middleware
"""
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

load_dotenv()

# ── Monitoring (eng birinchi!) ────────────────────────
from src.core.logging import logger
from src.core.sentry import setup_sentry, capture_exception
from src.core.middleware import RequestLoggingMiddleware

# ── DB va modellar ────────────────────────────────────
from src.database import create_tables
import src.models  # noqa

# ── Routerlar ─────────────────────────────────────────
from src.api.health   import router as health_router
from src.api.auth     import router as auth_router
from src.api.ai       import router as ai_router
from src.api.projects import router as projects_router
from src.api.monitor  import router as monitor_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 EngAI server ishga tushmoqda...")

    # Sentry ulash
    setup_sentry()

    # DB jadvallar
    await create_tables()

    # API kalit tekshiruvi
    if os.getenv("ANTHROPIC_API_KEY"):
        logger.info("✅ Anthropic API kaliti topildi")
    else:
        logger.warning("⚠️  ANTHROPIC_API_KEY topilmadi!")

    logger.info(f"✅ EngAI {os.getenv('APP_VERSION', '0.10.0')} tayyor!")
    yield
    logger.info("👋 EngAI server to'xtatildi")


app = FastAPI(
    title="EngAI API",
    description="""
## EngAI — AI-powered Engineering Assistant

### 10-bosqich: Monitoring

**Yangi imkoniyatlar:**
- 📋 **Loguru** — professional logging (konsol + fayl + xatolar)
- 🚨 **Sentry** — xatolarni real-vaqtda kuzatish
- 📊 **Metrikalar** — request, AI, tizim statistikasi
- 🛡️ **Middleware** — har requestni avtomatik loglash
- 🔍 **`/monitor/stats`** — admin dashboard (token kerak)
- 🏥 **`/monitor/health/detailed`** — to'liq health check
    """,
    version="0.10.0",
    lifespan=lifespan,
)

# ── Middleware (tartib muhim!) ─────────────────────────
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Global xato handler ───────────────────────────────
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception(f"Kutilmagan xato: {request.method} {request.url.path} → {exc}")
    capture_exception(exc, {"path": str(request.url.path), "method": request.method})
    return JSONResponse(
        status_code=500,
        content={"detail": "Server ichki xatosi. Muammo qayd etildi."},
    )

# ── Routerlar ─────────────────────────────────────────
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(ai_router)
app.include_router(projects_router)
app.include_router(monitor_router)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "EngAI API ishlamoqda! 🚀",
        "version": "0.10.0",
        "bosqich": "10 — Monitoring",
        "monitoring": {
            "stats":   "/monitor/stats (admin token kerak)",
            "health":  "/monitor/health/detailed",
            "logs":    "/monitor/logs/recent (admin token kerak)",
        },
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)