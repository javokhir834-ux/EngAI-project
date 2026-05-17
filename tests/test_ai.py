"""
EngAI — AI endpointlar testlari
Mock bilan Claude API ni almashtirish
"""
import pytest
from unittest.mock import patch, MagicMock


def make_mock_response(text="AI javobi bu yerda"):
    """Mock Claude response yaratish."""
    mock = MagicMock()
    mock.content = [MagicMock(text=text)]
    mock.model = "claude-sonnet-4-20250514"
    mock.usage.input_tokens = 25
    mock.usage.output_tokens = 50
    return mock


class TestAIModels:
    """AI modellari testlari (API kalitsiz ishlaydi)."""

    @pytest.mark.asyncio
    async def test_get_models_list(self, client):
        r = await client.get("/ai/models")
        assert r.status_code == 200
        data = r.json()
        assert "models" in data
        assert len(data["models"]) >= 1

    @pytest.mark.asyncio
    async def test_models_have_required_fields(self, client):
        r = await client.get("/ai/models")
        for model in r.json()["models"]:
            assert "id" in model
            assert "name" in model
            assert "provider" in model


class TestAIChat:
    """AI Chat testlari."""

    @pytest.mark.asyncio
    async def test_chat_without_token(self, client):
        r = await client.post("/ai/chat", json={"message": "Salom"})
        assert r.status_code == 403

    @pytest.mark.asyncio
    async def test_chat_with_mock(self, client, auth_headers):
        mock_resp = make_mock_response("Salom! Men EngAI yordamchisiman. 🤖")
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            r = await client.post("/ai/chat",
                                  json={"message": "Salom EngAI!", "use_history": False},
                                  headers=auth_headers)
        assert r.status_code == 200
        data = r.json()
        assert "reply" in data
        assert "model" in data
        assert "total_tokens" in data
        assert data["total_tokens"] == 75

    @pytest.mark.asyncio
    async def test_chat_saves_to_history(self, client, auth_headers):
        mock_resp = make_mock_response("Hisob-kitob javobi")
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            await client.post("/ai/chat",
                              json={"message": "Yukni hisoblang", "use_history": False},
                              headers=auth_headers)

        r = await client.get("/ai/history", headers=auth_headers)
        assert r.status_code == 200
        history = r.json()
        assert len(history) >= 2  # user + assistant xabarlari

    @pytest.mark.asyncio
    async def test_chat_history_filtered_by_project(self, client, auth_headers, sample_project):
        pid = sample_project["id"]
        mock_resp = make_mock_response("Loyiha javobi")
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            await client.post("/ai/chat",
                              json={"message": "Loyiha haqida", "project_id": pid, "use_history": False},
                              headers=auth_headers)

        r = await client.get(f"/ai/history?project_id={pid}", headers=auth_headers)
        assert r.status_code == 200
        for msg in r.json():
            assert msg["project_id"] == pid

    @pytest.mark.asyncio
    async def test_chat_response_structure(self, client, auth_headers):
        mock_resp = make_mock_response()
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            r = await client.post("/ai/chat",
                                  json={"message": "Test", "use_history": False},
                                  headers=auth_headers)
        data = r.json()
        assert set(["reply", "model", "input_tokens", "output_tokens", "total_tokens"]).issubset(data.keys())


class TestAICalculate:
    """Muhandislik hisob-kitob testlari."""

    @pytest.mark.asyncio
    async def test_calculate_without_token(self, client):
        r = await client.post("/ai/calculate", json={"request": "test"})
        assert r.status_code == 403

    @pytest.mark.asyncio
    async def test_calculate_beam(self, client, auth_headers):
        mock_resp = make_mock_response("## Natija\nTo'sin og'irligi: W = 500 kN·m")
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            r = await client.post("/ai/calculate",
                                  json={"request": "10m to'sin, 200 kN/m yuk"},
                                  headers=auth_headers)
        assert r.status_code == 200
        assert "calculation" in r.json()

    @pytest.mark.asyncio
    async def test_calculate_saved_to_history(self, client, auth_headers):
        mock_resp = make_mock_response("Natija: 42")
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            await client.post("/ai/calculate",
                              json={"request": "Qandaydir hisob"},
                              headers=auth_headers)
        r = await client.get("/ai/history", headers=auth_headers)
        messages = [m["content"] for m in r.json()]
        assert any("[HISOB-KITOB]" in m for m in messages)


class TestAIAnalyze:
    """Hujjat tahlili testlari."""

    @pytest.mark.asyncio
    async def test_analyze_without_token(self, client):
        r = await client.post("/ai/analyze",
                              json={"document_text": "test", "question": "?"})
        assert r.status_code == 403

    @pytest.mark.asyncio
    async def test_analyze_document(self, client, auth_headers):
        mock_resp = make_mock_response("Hujjatda 3 ta asosiy nuqta aniqlandi.")
        with patch("services.ai_service.get_client") as mock_client:
            mock_client.return_value.messages.create.return_value = mock_resp
            r = await client.post("/ai/analyze", json={
                "document_text": "Bu beton ko'prik loyihasining texnik shartlari...",
                "question": "Asosiy talablar qanday?"
            }, headers=auth_headers)
        assert r.status_code == 200
        assert "analysis" in r.json()
