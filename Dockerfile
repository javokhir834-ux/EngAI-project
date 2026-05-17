# EngAI — Backend Dockerfile
# Multi-stage build: kichik va tez image

# ── 1-bosqich: Kutubxonalar o'rnatish ────────────────
FROM python:3.11-slim AS builder

WORKDIR /build

# Tizim paketlari
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Kutubxonalarni o'rnatish
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir --prefix=/install -r requirements.txt


# ── 2-bosqich: Ishchi image ───────────────────────────
FROM python:3.11-slim AS runner

WORKDIR /app

# Tizim paketlari (runtime uchun)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Kutubxonalarni builder dan ko'chirish
COPY --from=builder /install /usr/local

# Ilovani ko'chirish
COPY src/ ./src/

# Logs va uploads papkalarini yaratish
RUN mkdir -p logs uploads temp

# Root bo'lmagan foydalanuvchi (xavfsizlik)
RUN groupadd -r engai && useradd -r -g engai engai
RUN chown -R engai:engai /app
USER engai

# Port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD curl -f http://localhost:8000/health/ || exit 1

# Ishga tushirish
CMD ["python", "-m", "uvicorn", "main:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "2", \
     "--log-level", "info"]
