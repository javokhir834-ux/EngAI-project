"""
EngAI — Loyihalar router (8-bosqich: Docker & PostgreSQL moslashtirilgan)
Faqat o'z loyihalarini ko'rish va boshqarish
"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

# To'g'rilangan mutloq importlar (src. qo'shimchasi bilan)
from src.database import get_db
from src.models.user import User
from src.dependencies import get_current_user
from src.services.project_service import (
    create_project, get_all_projects, get_project_by_id,
    update_project, delete_project,
)

router = APIRouter(prefix="/projects", tags=["Loyihalar"])

# ── Pydantic modellari ────────────────────────────────

class ProjectCreate(BaseModel):
    title: str
    description: Optional[str] = None


class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None


class ProjectResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    owner_id: str
    created_at: str


# ── Endpointlar ───────────────────────────────────────

@router.post("/", response_model=ProjectResponse)
async def create_new_project(
    data: ProjectCreate, 
    current_user: User = Depends(get_current_user), 
    db: AsyncSession = Depends(get_db)
):
    """Yangi loyiha yaratish — 🔒 Himoyalangan."""
    project = await create_project(db, title=data.title, description=data.description, owner_id=current_user.id)
    return ProjectResponse(
        id=project.id,
        title=project.title,
        description=project.description,
        owner_id=project.owner_id,
        created_at=str(project.created_at)
    )


@router.get("/", response_model=list[ProjectResponse])
async def list_my_projects(
    current_user: User = Depends(get_current_user), 
    db: AsyncSession = Depends(get_db)
):
    """Foydalanuvchining barcha loyihalarini olish — 🔒 Himoyalangan."""
    projects = await get_all_projects(db, owner_id=current_user.id)
    return [
        ProjectResponse(
            id=p.id, title=p.title, description=p.description,
            owner_id=p.owner_id, created_at=str(p.created_at)
        ) for p in projects
    ]


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_single_project(
    project_id: str, 
    current_user: User = Depends(get_current_user), 
    db: AsyncSession = Depends(get_db)
):
    """Bitta loyihani ID bo'yicha olish — 🔒 Himoyalangan."""
    project = await get_project_by_id(db, project_id=project_id)
    if not project or project.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Loyiha topilmadi yoki kirish taqiqlangan")
    return ProjectResponse(
        id=project.id, title=project.title, description=project.description,
        owner_id=project.owner_id, created_at=str(project.created_at)
    )


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_my_project(
    project_id: str, 
    data: ProjectUpdate, 
    current_user: User = Depends(get_current_user), 
    db: AsyncSession = Depends(get_db)
):
    """Loyihani tahrirlash — 🔒 Himoyalangan."""
    project = await get_project_by_id(db, project_id=project_id)
    if not project or project.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Loyiha topilmadi yoki tahrirlash taqiqlangan")
    
    updated = await update_project(db, project_id=project_id, title=data.title, description=data.description)
    return ProjectResponse(
        id=updated.id, title=updated.title, description=updated.description,
        owner_id=updated.owner_id, created_at=str(updated.created_at)
    )


@router.delete("/{project_id}")
async def delete_my_project(
    project_id: str, 
    current_user: User = Depends(get_current_user), 
    db: AsyncSession = Depends(get_db)
):
    """Loyihani o'chirish — 🔒 Himoyalangan."""
    project = await get_project_by_id(db, project_id=project_id)
    if not project or project.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Loyiha topilmadi yoki o'chirish taqiqlangan")
    
    await delete_project(db, project_id=project_id)
    return {"message": "Loyiha muvaffaqiyatli o'chirildi 🗑️"}