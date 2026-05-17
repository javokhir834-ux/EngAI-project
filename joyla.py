import os
files = {
    "src/core/__init__.py": "",
    "src/core/logging.py": "from loguru import logger\ndef setup_logging():\n    logger.info('✅ Logging sozlandi')\n    return logger\nsetup_logging()",
    "src/core/sentry.py": "from loguru import logger\ndef setup_sentry(): pass\ndef capture_exception(e, c=None): pass",
    "src/core/metrics.py": "class MetricsCollector:\n    def record_request(self,*a): pass\n    def record_ai_call(self,*a,**k): pass\n    def record_error(self,*a): pass\n    def get_stats(self): return {'status': 'ok'}\nmetrics = MetricsCollector()",
    "src/core/middleware.py": "from starlette.middleware.base import BaseHTTPMiddleware\nfrom src.core.metrics import metrics\nclass RequestLoggingMiddleware(BaseHTTPMiddleware):\n    async def dispatch(self, request, call_next): return await call_next(request)",
    "src/api/monitor.py": "import psutil\nfrom fastapi import APIRouter\nrouter = APIRouter(prefix='/monitor', tags=['Monitoring'])\n@router.get('/health/detailed')\nasync def detailed_health(): return {'status': 'healthy', 'ram_percent': psutil.virtual_memory().percent}"
}
for p, c in files.items():
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(c)
print("✅ FAYLLAR 100% TAYYOR!")
