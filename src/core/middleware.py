from starlette.middleware.base import BaseHTTPMiddleware
from src.core.metrics import metrics
class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next): return await call_next(request)