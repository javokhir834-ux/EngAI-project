"""
EngAI — Loyihalar testlari (to'liq CRUD)
"""
import pytest


class TestProjectsAuth:
    """Autentifikatsiya tekshiruvi."""

    @pytest.mark.asyncio
    async def test_list_without_token(self, client):
        r = await client.get("/projects/")
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_create_without_token(self, client):
        r = await client.post("/projects/", json={"name": "Test", "type": "general"})
        assert r.status_code == 401


class TestProjectsCRUD:
    """CRUD operatsiyalar testlari."""

    @pytest.mark.asyncio
    async def test_create_project(self, client, auth_headers):
        r = await client.post("/projects/", json={
            "name": "Kamoliddin ko'prigi",
            "description": "Sirdaryo ustidagi ko'prik",
            "type": "civil"
        }, headers=auth_headers)
        assert r.status_code == 200
        data = r.json()
        assert data["name"] == "Kamoliddin ko'prigi"
        assert data["type"] == "civil"
        assert data["status"] == "active"
        assert "id" in data
        assert "owner_id" in data

    @pytest.mark.asyncio
    async def test_create_project_default_type(self, client, auth_headers):
        r = await client.post("/projects/", json={"name": "Oddiy loyiha"},
                              headers=auth_headers)
        assert r.status_code == 200
        assert r.json()["type"] == "general"

    @pytest.mark.asyncio
    async def test_list_projects(self, client, auth_headers, sample_project):
        r = await client.get("/projects/", headers=auth_headers)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) >= 1

    @pytest.mark.asyncio
    async def test_get_project_by_id(self, client, auth_headers, sample_project):
        pid = sample_project["id"]
        r = await client.get(f"/projects/{pid}", headers=auth_headers)
        assert r.status_code == 200
        assert r.json()["id"] == pid
        assert r.json()["name"] == sample_project["name"]

    @pytest.mark.asyncio
    async def test_get_nonexistent_project(self, client, auth_headers):
        r = await client.get("/projects/NOTEXIST", headers=auth_headers)
        assert r.status_code == 404

    @pytest.mark.asyncio
    async def test_update_project_name(self, client, auth_headers, sample_project):
        pid = sample_project["id"]
        r = await client.patch(f"/projects/{pid}",
                               json={"name": "Yangilangan Ko'prik"},
                               headers=auth_headers)
        assert r.status_code == 200
        assert r.json()["name"] == "Yangilangan Ko'prik"

    @pytest.mark.asyncio
    async def test_update_project_status(self, client, auth_headers, sample_project):
        pid = sample_project["id"]
        r = await client.patch(f"/projects/{pid}",
                               json={"status": "completed"},
                               headers=auth_headers)
        assert r.status_code == 200
        assert r.json()["status"] == "completed"

    @pytest.mark.asyncio
    async def test_update_nonexistent_project(self, client, auth_headers):
        r = await client.patch("/projects/FAKE_ID",
                               json={"name": "X"},
                               headers=auth_headers)
        assert r.status_code == 404

    @pytest.mark.asyncio
    async def test_delete_project(self, client, auth_headers):
        # Yangi loyiha yaratib o'chiramiz
        create = await client.post("/projects/",
                                   json={"name": "O'chiriladigan", "type": "general"},
                                   headers=auth_headers)
        pid = create.json()["id"]

        r = await client.delete(f"/projects/{pid}", headers=auth_headers)
        assert r.status_code == 200

        # Endi topilmasligi kerak
        r2 = await client.get(f"/projects/{pid}", headers=auth_headers)
        assert r2.status_code == 404

    @pytest.mark.asyncio
    async def test_delete_nonexistent_project(self, client, auth_headers):
        r = await client.delete("/projects/NOT_REAL", headers=auth_headers)
        assert r.status_code == 404


class TestProjectTypes:
    """Loyiha turlari testlari."""

    @pytest.mark.asyncio
    @pytest.mark.parametrize("ptype", ["general", "civil", "electrical", "mechanical", "software"])
    async def test_all_project_types(self, client, auth_headers, ptype):
        r = await client.post("/projects/",
                              json={"name": f"{ptype} loyiha", "type": ptype},
                              headers=auth_headers)
        assert r.status_code == 200
        assert r.json()["type"] == ptype
