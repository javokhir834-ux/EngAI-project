"""
EngAI — Loyiha modeli
"""
from sqlalchemy import Column, String, Boolean, DateTime, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
import enum

from src.database import Base


class ProjectType(str, enum.Enum):
    general = "general"
    civil = "civil"
    electrical = "electrical"
    mechanical = "mechanical"
    software = "software"


class ProjectStatus(str, enum.Enum):
    active = "active"
    paused = "paused"
    completed = "completed"
    archived = "archived"


class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4())[:8])
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    type = Column(String(50), default="general")
    status = Column(String(50), default="active")
    owner_id = Column(String, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Bog'liq foydalanuvchi
    owner = relationship("User", back_populates="projects")

    # Bog'liq chat tarixi
    chats = relationship("ChatHistory", back_populates="project", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Project {self.name}>"
