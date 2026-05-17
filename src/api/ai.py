"""
EngAI — AI router (8-bosqich: Docker & PostgreSQL moslashtirilgan)
Barcha AI endpointlar JWT bilan himoyalangan
"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta

# To'g'rilangan mutloq importlar (src. qo'shimchasi bilan)
from src.database import get_db
from src.models.user import User
from src.dependencies import get_current_user
from src.services.ai_service import (
    chat_with_ai, analyze_document,
    calculate_engineering, get_available_models,
)
from src.services.chat_service import save_message, get_chat_history, get_last_n_messages

router = APIRouter(prefix="/ai", tags=["AI"])


class ChatRequest(BaseModel):
    message: str
    project_id: Optional[str] = None
    max_tokens: int = 2048
    use_history: bool = True


class ChatResponse(BaseModel):
    reply: str
    model: str
    input_tokens: int
    output_tokens: int
    total_tokens: int


class DocumentAnalysisRequest(BaseModel):
    document_text: str
    question: str


class CalculationRequest(BaseModel):
    request: str
    project_id: Optional[str] = None


@router.post("/chat", response_model=ChatResponse)
async def chat(
    req: ChatRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),   # 🔒 Himoyalangan
):
    """Claude bilan suhbat — 🔒 Token kerak."""
    try:
        history = []
        if req.use_history and req.project_id:
            history = await get_last_n_messages(db, project_id=req.project_id, n=10)

        result = await chat_with_ai(message=req.message, history=history, max_tokens=req.max_tokens)

        await save_message(db, role="user", content=req.message,
                           project_id=req.project_id, user_id=current_user.id)
        await save_message(db, role="assistant", content=result["reply"],
                           project_id=req.project_id, user_id=current_user.id,
                           model=result["model"], tokens_used=result["total_tokens"])

        return ChatResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI xatosi: {str(e)}")


@router.get("/history")
async def get_history(
    project_id: Optional[str] = None,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),   # 🔒 Himoyalangan
):
    """Chat tarixi — 🔒 Token kerak."""
    chats = await get_chat_history(db, project_id=project_id, limit=limit)
    return [
        {
            "id": c.id, "role": c.role, "content": c.content,
            "model": c.model, "tokens_used": c.tokens_used,
            "created_at": str(c.created_at), "project_id": c.project_id,
        }
        for c in chats
    ]


@router.post("/analyze")
async def analyze(
    req: DocumentAnalysisRequest,
    current_user: User = Depends(get_current_user),   # 🔒 Himoyalangan
):
    """Hujjat tahlili — 🔒 Token kerak."""
    try:
        return await analyze_document(text=req.document_text, question=req.question)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Tahlil xatosi: {str(e)}")


@router.post("/calculate")
async def calculate(
    req: CalculationRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),   # 🔒 Himoyalangan
):
    """Muhandislik hisob-kitoblari — 🔒 Token kerak."""
    try:
        result = await calculate_engineering(req.request)
        await save_message(db, role="user",
                           content=f"[HISOB-KITOB] {req.request}",
                           project_id=req.project_id, user_id=current_user.id)
        await save_message(db, role="assistant",
                           content=result["calculation"],
                           project_id=req.project_id, user_id=current_user.id,
                           model=result["model"], tokens_used=result["tokens"])
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Hisob-kitob xatosi: {str(e)}")


@router.get("/models")
async def list_models():
    """Mavjud AI modellar — ochiq endpoint."""
    return {"models": get_available_models()}
