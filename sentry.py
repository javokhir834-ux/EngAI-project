"""
EngAI — Sentry integratsiyasi
Xatolarni real-vaqtda kuzatish
"""
import os
from loguru import logger


def setup_sentry():
    """Sentry SDK ni sozlash."""
    dsn = os.getenv("SENTRY_DSN", "")
    if not dsn:
        logger.info("ℹ️  Sentry DSN topilmadi — o'tkazib yuborildi")
        return

    try:
        import sentry_sdk
        from sentry_sdk.integrations.fastapi import FastApiIntegration
        from sentry_sdk.integrations.sqlalchemy import SqlalchemyIntegration
        from sentry_sdk.integrations.logging import LoggingIntegration
        import logging

        sentry_sdk.init(
            dsn=dsn,
            environment=os.getenv("APP_ENV", "development"),
            release=f"engai@{os.getenv('APP_VERSION', '0.10.0')}",
            traces_sample_rate=0.2,       # 20% requestlar kuzatiladi
            profiles_sample_rate=0.1,
            integrations=[
                FastApiIntegration(transaction_style="endpoint"),
                SqlalchemyIntegration(),
                LoggingIntegration(
                    level=logging.WARNING,
                    event_level=logging.ERROR,
                ),
            ],
            # Maxfiy ma'lumotlarni filtrlash
            before_send=_filter_sensitive_data,
        )
        logger.info("✅ Sentry ulandi")
    except Exception as e:
        logger.warning(f"⚠️  Sentry ulanmadi: {e}")


def _filter_sensitive_data(event, hint):
    """Sentry ga yuborilishdan oldin maxfiy ma'lumotlarni o'chirish."""
    # Request headerlardagi tokenlarni o'chirish
    if "request" in event:
        headers = event["request"].get("headers", {})
        if "Authorization" in headers:
            headers["Authorization"] = "[FILTERED]"
        if "X-Api-Key" in headers:
            headers["X-Api-Key"] = "[FILTERED]"

    # Extra dan parollarni o'chirish
    if "extra" in event:
        for key in ["password", "token", "api_key", "secret"]:
            if key in event["extra"]:
                event["extra"][key] = "[FILTERED]"

    return event


def capture_exception(error: Exception, context: dict = None):
    """Xatoni Sentry ga yuborish."""
    try:
        import sentry_sdk
        with sentry_sdk.push_scope() as scope:
            if context:
                for key, value in context.items():
                    scope.set_extra(key, value)
            sentry_sdk.capture_exception(error)
    except Exception:
        pass  # Sentry o'zi ishlamasa dastur to'xtamasin
