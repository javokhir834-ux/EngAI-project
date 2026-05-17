"""
EngAI — Health va Root testlari
"""
import pytest


class TestHealth:
    @pytest.mark.asyncio
    async def test_health_ok(self, client):
        r = await client.get("/health/")
        assert r.status_code == 200
        data = r.json()
        assert data["status"] == "healthy"
        assert data["service"] == "EngAI"
        assert "time" in data

    @pytest.mark.asyncio
    async def test_ping(self, client):
        r = await client.get("/health/ping")
        assert r.status_code == 200
        assert r.json() == {"ping": "pong"}


class TestRoot:
    @pytest.mark.asyncio
    async def test_root_returns_version(self, client):
        r = await client.get("/")
        assert r.status_code == 200
        data = r.json()
        assert "version" in data
        assert "message" in data

    @pytest.mark.asyncio
    async def test_docs_available(self, client):
        r = await client.get("/docs")
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_openapi_json(self, client):
        r = await client.get("/openapi.json")
        assert r.status_code == 200
        data = r.json()
        assert data["info"]["title"] == "EngAI API"
