"""
EngAI — Metrikalar moduli
Request statistikasi, AI ishlatilishi, DB so'rovlar
"""
import time
from collections import defaultdict, deque
from datetime import datetime, timedelta
from typing import Dict, List
import threading

# Thread-safe lock
_lock = threading.Lock()


class MetricsCollector:
    """Oddiy in-memory metrikalar yig'uvchi."""

    def __init__(self, window_minutes: int = 60):
        self.window = timedelta(minutes=window_minutes)
        self._requests: deque = deque()          # (timestamp, method, path, status, ms)
        self._ai_calls:  deque = deque()          # (timestamp, model, tokens, type)
        self._errors:    deque = deque()          # (timestamp, error_type, path)
        self._counters:  Dict[str, int] = defaultdict(int)

    def _cleanup(self, queue: deque):
        """Eski yozuvlarni o'chirish."""
        cutoff = datetime.utcnow() - self.window
        while queue and queue[0][0] < cutoff:
            queue.popleft()

    # ── Request metrikalar ────────────────────────────
    def record_request(self, method: str, path: str, status: int, duration_ms: float):
        with _lock:
            self._requests.append((datetime.utcnow(), method, path, status, duration_ms))
            self._counters["total_requests"] += 1
            if status >= 400:
                self._counters["error_requests"] += 1

    def record_error(self, error_type: str, path: str):
        with _lock:
            self._errors.append((datetime.utcnow(), error_type, path))
            self._counters["total_errors"] += 1

    # ── AI metrikalar ─────────────────────────────────
    def record_ai_call(self, model: str, tokens: int, call_type: str = "chat"):
        with _lock:
            self._ai_calls.append((datetime.utcnow(), model, tokens, call_type))
            self._counters["total_ai_calls"] += 1
            self._counters["total_tokens"] += tokens

    # ── Statistika olish ──────────────────────────────
    def get_stats(self) -> dict:
        with _lock:
            now = datetime.utcnow()
            cutoff = now - self.window

            # So'nggi N daqiqa requestlari
            self._cleanup(self._requests)
            recent_req = list(self._requests)

            # So'nggi AI chaqiruvlar
            self._cleanup(self._ai_calls)
            recent_ai = list(self._ai_calls)

            # So'nggi xatolar
            self._cleanup(self._errors)
            recent_err = list(self._errors)

            # Request statistikasi
            total = len(recent_req)
            errors = sum(1 for r in recent_req if r[3] >= 400)
            avg_ms = (sum(r[4] for r in recent_req) / total) if total else 0
            slow   = sum(1 for r in recent_req if r[4] > 2000)

            # Eng ko'p ishlatiladigan endpointlar
            path_counts: Dict[str, int] = defaultdict(int)
            for _, _, path, status, _ in recent_req:
                if not path.startswith("/health"):
                    path_counts[path] += 1
            top_endpoints = sorted(path_counts.items(), key=lambda x: -x[1])[:5]

            # AI statistika
            ai_total  = len(recent_ai)
            ai_tokens = sum(r[2] for r in recent_ai)
            ai_types: Dict[str, int] = defaultdict(int)
            for _, _, _, call_type in recent_ai:
                ai_types[call_type] += 1

            return {
                "window_minutes": int(self.window.total_seconds() / 60),
                "generated_at": now.isoformat(),
                "requests": {
                    "total": total,
                    "errors": errors,
                    "error_rate": round(errors / total * 100, 1) if total else 0,
                    "avg_response_ms": round(avg_ms, 1),
                    "slow_requests": slow,
                    "top_endpoints": [{"path": p, "count": c} for p, c in top_endpoints],
                },
                "ai": {
                    "total_calls": ai_total,
                    "total_tokens": ai_tokens,
                    "avg_tokens": round(ai_tokens / ai_total) if ai_total else 0,
                    "by_type": dict(ai_types),
                },
                "errors": {
                    "recent_count": len(recent_err),
                    "last_errors": [
                        {"time": r[0].isoformat(), "type": r[1], "path": r[2]}
                        for r in list(recent_err)[-5:]
                    ],
                },
                "lifetime": {
                    "total_requests": self._counters["total_requests"],
                    "total_ai_calls": self._counters["total_ai_calls"],
                    "total_tokens":   self._counters["total_tokens"],
                    "total_errors":   self._counters["total_errors"],
                },
            }


# Global metrika yig'uvchi
metrics = MetricsCollector(window_minutes=60)
