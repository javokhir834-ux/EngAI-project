"""
EngAI — Sozlamalar moduli
Barcha muhit o'zgaruvchilari shu yerda boshqariladi.
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Ilova sozlamalari — .env faylidan o'qiladi."""

    # Ilova
    app_name: str = "EngAI"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = True
    secret_key: str = "change-this-in-production"

    # Server
    host: str = "0.0.0.0"
    port: int = 8000

    # AI
    anthropic_api_key: str = ""
    openai_api_key: str = ""
    ai_model: str = "claude-sonnet-4-20250514"
    ai_max_tokens: int = 4096

    # Ma'lumotlar bazasi
    database_url: str = "sqlite+aiosqlite:///./engai.db"

    # Redis
    redis_url: str = "redis://localhost:6379/0"
    cache_ttl: int = 3600

    # JWT
    jwt_secret_key: str = "change-this-jwt-secret"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Logging
    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Sozlamalarni bir marta yuklash (keshlash bilan)."""
    return Settings()


# Global sozlamalar ob'ekti
settings = get_settings()
