"""
EngAI — Servis funksiyalar unit testlari
DB ga bog'liq bo'lmagan testlar
"""
import pytest
from services.auth_service import hash_password, verify_password, create_access_token, decode_token


class TestPasswordHashing:
    """Parol xeshlash testlari."""

    def test_hash_password_creates_hash(self):
        hashed = hash_password("mypassword123")
        assert hashed != "mypassword123"
        assert len(hashed) > 20

    def test_verify_correct_password(self):
        hashed = hash_password("correct_pass")
        assert verify_password("correct_pass", hashed) is True

    def test_verify_wrong_password(self):
        hashed = hash_password("correct_pass")
        assert verify_password("wrong_pass", hashed) is False

    def test_same_password_different_hashes(self):
        """Har safar boshqa hash — bcrypt salt."""
        h1 = hash_password("same_pass")
        h2 = hash_password("same_pass")
        assert h1 != h2
        # Lekin ikkisi ham to'g'ri tekshirilishi kerak
        assert verify_password("same_pass", h1)
        assert verify_password("same_pass", h2)


class TestJWTTokens:
    """JWT token testlari."""

    def test_create_and_decode_token(self):
        token = create_access_token({"sub": "user-123", "email": "test@engai.uz"})
        payload = decode_token(token)
        assert payload is not None
        assert payload["sub"] == "user-123"
        assert payload["email"] == "test@engai.uz"

    def test_invalid_token_returns_none(self):
        result = decode_token("bu.yolgon.token")
        assert result is None

    def test_empty_token_returns_none(self):
        result = decode_token("")
        assert result is None

    def test_token_has_expiry(self):
        token = create_access_token({"sub": "test"})
        payload = decode_token(token)
        assert "exp" in payload

    def test_token_with_custom_data(self):
        data = {"sub": "abc", "email": "x@y.com", "role": "engineer"}
        token = create_access_token(data)
        payload = decode_token(token)
        assert payload["role"] == "engineer"


class TestAIService:
    """AI servis unit testlari."""

    def test_get_available_models(self):
        from services.ai_service import get_available_models
        models = get_available_models()
        assert len(models) >= 1
        assert any(m["provider"] == "Anthropic" for m in models)
        assert any(m.get("recommended") for m in models)

    def test_models_have_required_keys(self):
        from services.ai_service import get_available_models
        for model in get_available_models():
            assert "id" in model
            assert "name" in model
            assert "provider" in model
            assert "description" in model
