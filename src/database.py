"""
EngAI — Ma'lumotlar bazasi (8-bosqich: PostgreSQL qo'llab-quvvatlash)
SQLite (development) + PostgreSQL (production/docker)
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
import os

# DB URL muhit o'zgaruvchisidan
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite+aiosqlite:///./engai.db"   # Default: SQLite
)

# PostgreSQL uchun sozlamalar
connect_args = {}
engine_kwargs = {
    "echo": os.getenv("DB_ECHO", "false").lower() == "true",
    "future": True,
}

# SQLite uchun qo'shimcha sozlama
if "sqlite" in DATABASE_URL:
    connect_args["check_same_thread"] = False
else:
    # PostgreSQL connection pool
    engine_kwargs.update({
        "pool_size": int(os.getenv("DB_POOL_SIZE", "5")),
        "max_overflow": int(os.getenv("DB_MAX_OVERFLOW", "10")),
        "pool_pre_ping": True,     # Uzilgan ulanishlarni avtomatik tiklash
    })

engine = create_async_engine(DATABASE_URL, connect_args=connect_args, **engine_kwargs)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    db_type = "PostgreSQL" if "postgresql" in DATABASE_URL else "SQLite"
    print(f"✓ {db_type} jadvallari yaratildi")


async def check_db_connection() -> bool:
    """DB ulanishini tekshirish."""
    try:
        async with engine.connect() as conn:
            await conn.execute(__import__("sqlalchemy").text("SELECT 1"))
        return True
    except Exception as e:
        print(f"✗ DB ulanish xatosi: {e}")
        return False
