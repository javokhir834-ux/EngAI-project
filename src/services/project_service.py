"""
EngAI — Loyiha CRUD operatsiyalar
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional

from src.models.project import Project


async def create_project(db: AsyncSession, name: str, description: Optional[str],
                         type: str = "general", owner_id: Optional[str] = None) -> Project:
    project = Project(name=name, description=description, type=type, owner_id=owner_id)
    db.add(project)
    await db.flush()
    return project


async def get_all_projects(db: AsyncSession) -> list[Project]:
    result = await db.execute(select(Project).order_by(Project.created_at.desc()))
    return list(result.scalars().all())


async def get_project_by_id(db: AsyncSession, project_id: str) -> Optional[Project]:
    result = await db.execute(select(Project).where(Project.id == project_id))
    return result.scalar_one_or_none()


async def update_project(db: AsyncSession, project_id: str, **kwargs) -> Optional[Project]:
    project = await get_project_by_id(db, project_id)
    if not project:
        return None
    for key, value in kwargs.items():
        if value is not None and hasattr(project, key):
            setattr(project, key, value)
    await db.flush()
    return project


async def delete_project(db: AsyncSession, project_id: str) -> bool:
    project = await get_project_by_id(db, project_id)
    if not project:
        return False
    await db.delete(project)
    return True
