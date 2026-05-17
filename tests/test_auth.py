"""
EngAI — Auth testlari (to'liq)
Register, Login, Me, Refresh, Logout, Admin
"""
import pytest


class TestRegister:
    """Ro'yxatdan o'tish testlari."""

    @pytest.mark.asyncio
    async def test_register_success(self, client):
        r = await client.post("/auth/register", json={
            "name": "Alisher Navoiy",
            "email": "alisher@engai.uz",
            "password": "navoi1441"
        })
        assert r.status_code == 200
        data = r.json()
        assert "access_token" in data
        assert data["email"] == "alisher@engai.uz"
        assert data["name"] == "Alisher Navoiy"
        assert "user_id" in data

    @pytest.mark.asyncio
    async def test_register_duplicate_email(self, client):
        payload = {"name": "A", "email": "dup_test@engai.uz", "password": "pass123"}
        await client.post("/auth/register", json=payload)
        r = await client.post("/auth/register", json=payload)
        assert r.status_code == 400
        assert "allaqachon" in r.json()["detail"]

    @pytest.mark.asyncio
    async def test_register_short_password(self, client):
        r = await client.post("/auth/register", json={
            "name": "Test", "email": "short_pw@engai.uz", "password": "12"
        })
        assert r.status_code == 400

    @pytest.mark.asyncio
    async def test_register_missing_fields(self, client):
        r = await client.post("/auth/register", json={"name": "Test"})
        assert r.status_code == 422   # Validation error


class TestLogin:
    """Login testlari."""

    @pytest.mark.asyncio
    async def test_login_success(self, client):
        await client.post("/auth/register", json={
            "name": "Login User", "email": "loginok@engai.uz", "password": "pass1234"
        })
        r = await client.post("/auth/login", json={
            "email": "loginok@engai.uz", "password": "pass1234"
        })
        assert r.status_code == 200
        data = r.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["email"] == "loginok@engai.uz"

    @pytest.mark.asyncio
    async def test_login_wrong_password(self, client):
        await client.post("/auth/register", json={
            "name": "Pw Test", "email": "pwtest@engai.uz", "password": "correct123"
        })
        r = await client.post("/auth/login", json={
            "email": "pwtest@engai.uz", "password": "WRONG_PASSWORD"
        })
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_login_nonexistent_user(self, client):
        r = await client.post("/auth/login", json={
            "email": "notexist@engai.uz", "password": "anypass"
        })
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_login_returns_user_info(self, client):
        await client.post("/auth/register", json={
            "name": "Info Test", "email": "infotest@engai.uz", "password": "pass1234"
        })
        r = await client.post("/auth/login", json={
            "email": "infotest@engai.uz", "password": "pass1234"
        })
        data = r.json()
        assert data["name"] == "Info Test"
        assert "user_id" in data


class TestProtectedEndpoints:
    """Himoyalangan endpointlar testlari."""

    @pytest.mark.asyncio
    async def test_me_without_token(self, client):
        r = await client.get("/auth/me")
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_me_with_valid_token(self, client, auth_headers):
        r = await client.get("/auth/me", headers=auth_headers)
        assert r.status_code == 200
        data = r.json()
        assert "id" in data
        assert "email" in data
        assert data["is_active"] is True

    @pytest.mark.asyncio
    async def test_me_with_invalid_token(self, client):
        r = await client.get("/auth/me", headers={"Authorization": "Bearer INVALID_TOKEN"})
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_me_with_malformed_header(self, client):
        r = await client.get("/auth/me", headers={"Authorization": "NotBearer token"})
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_refresh_token(self, client, auth_headers):
        r = await client.post("/auth/refresh", headers=auth_headers)
        assert r.status_code == 200
        assert "access_token" in r.json()

    @pytest.mark.asyncio
    async def test_logout(self, client, auth_headers):
        r = await client.post("/auth/logout", headers=auth_headers)
        assert r.status_code == 200
        assert "Xayr" in r.json()["message"]

    @pytest.mark.asyncio
    async def test_admin_endpoint_rejected_for_regular_user(self, client, auth_headers):
        r = await client.get("/auth/users", headers=auth_headers)
        assert r.status_code == 403
