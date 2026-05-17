"""
EngAI — Birinchi testlar
Ishga tushirish: pytest tests/
"""

import pytest
from fastapi.testclient import TestClient
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from main import app

client = TestClient(app)


def test_root_endpoint():
    """Asosiy endpoint ishlayotganini tekshirish."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "EngAI" in data["message"]


def test_health_check():
    """Server sog'ligi tekshiruvi."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "EngAI"


def test_docs_available():
    """API dokumentatsiyasi mavjudligini tekshirish."""
    response = client.get("/docs")
    assert response.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
