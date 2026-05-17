"""
EngAI — Test konfiguratsiyasi (Windows & JWT moslashtirilgan)
"""
import pytest
import pytest_asyncio
import sys
import os
import uuid

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"  # Fayl o'rniga tezkor xotira (RAM) ishlatamiz!
os.environ["JWT_SECRET_KEY"] = "test-super-secret-key-7bosqich"
os.environ["ANTHROPIC_API_KEY"] = "test-key-placeholder"

from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from main import app
from database import Base, get_db

TEST_DB_URL = "sqlite+aiosqlite:///:memory:"
test_engine = create_async_engine(TEST_DB_URL, echo=False)
TestSessionLocal = async_sessionmaker(test_engine, expire_on_commit=False)

async def override_get_db():
    async with TestSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise

app.dependency_overrides[get_db] = override_get_db

@pytest_asyncio.fixture(scope="session", autouse=True)
async def setup_db():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest_asyncio.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c

@pytest_asyncio.fixture
async def registered_user(client):
    # Har safar takrorlanmas (unique) email yaratish orqali dublikat xatosini yo'qotamiz
    unique_email = f"muhandis_{uuid.uuid4().hex[:6]}@engai.uz"
    r = await client.post("/auth/register", json={
        "name": "Test Muhandis",
        "email": unique_email,
        "password": "secure123"
    })
    return r.json()

@pytest_asyncio.fixture
async def auth_headers(registered_user):
    token = registered_user["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest_asyncio.fixture
async def sample_project(client, auth_headers):
    r = await client.post("/projects/", json={
        "name": "Ko'prik loyihasi",
        "description": "Beton ko'prik qurilishi",
        "type": "civil"
    }, headers=auth_headers)
    return r.json()
