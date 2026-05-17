"""
EngAI — Middleware
Har bir requestni loglash va metrika yig'ish
"""
import time
import uuid
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger
from core.metrics import metrics


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Har bir HTTP requestni loglash + metrika."""

    # Loglanmaydigan endpointlar
    SKIP_PATHS = {"/health/", "/health/ping", "/docs", "/redoc", "/openapi.json", "/favicon.ico"}

    async def dispatch(self, request: Request, call_next) -> Response:
        # Har requestga unikal ID
        request_id = str(uuid.uuid4())[:8]
        request.state.request_id = request_id

        start = time.perf_counter()
        path  = request.url.path

        # Skiplanuvchi endpointlar
        if path in self.SKIP_PATHS:
            return await call_next(request)

        # Foydalanuvchi IP
        client_ip = request.client.host if request.client else "unknown"
        user_agent = request.headers.get("user-agent", "")[:60]

        try:
            response = await call_next(request)
            duration_ms = (time.perf_counter() - start) * 1000
            status = response.status_code

            # Response ga request ID qo'shish
            response.headers["X-Request-ID"] = request_id

            # Metrika yozish
            metrics.record_request(request.method, path, status, duration_ms)

            # Log darajasini aniqlash
            if status >= 500:
                log = logger.error
            elif status >= 400:
                log = logger.warning
            elif duration_ms > 3000:
                log = logger.warning
            else:
                log = logger.info

            log(
                f"[{request_id}] {request.method} {path} "
                f"→ {status} | {duration_ms:.0f}ms | {client_ip}"
            )

            return response

        except Exception as exc:
            duration_ms = (time.perf_counter() - start) * 1000
            metrics.record_error(type(exc).__name__, path)
            metrics.record_request(request.method, path, 500, duration_ms)

            logger.exception(
                f"[{request_id}] {request.method} {path} → 500 | "
                f"{duration_ms:.0f}ms | EXCEPTION: {exc}"
            )
            raise
