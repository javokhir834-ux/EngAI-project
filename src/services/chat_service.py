"""
EngAI — Chat tarixi servisi
AI suhbatlarini DB ga saqlash
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional

from src.models.chat import ChatHistory


async def save_message(
    db: AsyncSession,
    role: str,
    content: str,
    project_id: Optional[str] = None,
    user_id: Optional[str] = None,
    model: Optional[str] = None,
    tokens_used: int = 0,
) -> ChatHistory:
    """Chat xabarini DB ga saqlash."""
    chat = ChatHistory(
        role=role,
        content=content,
        project_id=project_id,
        user_id=user_id,
        model=model,
        tokens_used=tokens_used,
    )
    db.add(chat)
    await db.flush()
    return chat


async def get_chat_history(
    db: AsyncSession,
    project_id: Optional[str] = None,
    limit: int = 50,
) -> list[ChatHistory]:
    """Chat tarixini olish."""
    query = select(ChatHistory).order_by(ChatHistory.created_at.asc()).limit(limit)
    if project_id:
        query = query.where(ChatHistory.project_id == project_id)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_last_n_messages(
    db: AsyncSession,
    project_id: Optional[str] = None,
    n: int = 10,
) -> list[dict]:
    """Oxirgi N ta xabarni AI konteksti uchun olish."""
    chats = await get_chat_history(db, project_id=project_id, limit=n)
    return [{"role": c.role, "content": c.content} for c in chats]
