"""
EngAI — AI servis (10-bosqich: metrikalar bilan)
Har AI chaqiruv metrikada qayd etiladi
"""
import os
from typing import Optional
import anthropic
from loguru import logger
from src.core.metrics import metrics

_client: Optional[anthropic.Anthropic] = None


def get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY", "")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY .env faylida topilmadi!")
        _client = anthropic.Anthropic(api_key=api_key)
    return _client


ENGAI_SYSTEM_PROMPT = """Siz EngAI — muhandislik sohasida ixtisoslashgan AI yordamchisiz.

## Imkoniyatlaringiz:
- Fuqarolik, elektr, mexanik va dasturiy ta'minot muhandisligi bo'yicha maslahat
- Muhandislik hisob-kitoblarida yordam
- Loyiha hujjatlarini tahlil qilish
- Standartlar va normativlar (SNiP, GOST, ISO)

## Qoidalar:
- O'zbek tilida javob bering
- Aniq va professional bo'ling
- Hisob-kitoblar uchun formulalarni ko'rsating
- Bilmasangiz, "bilmayman" deying
"""


async def chat_with_ai(
    message: str,
    history: list[dict] = None,
    system_extra: str = "",
    max_tokens: int = 2048,
    model: str = "claude-sonnet-4-20250514",
) -> dict:
    client = get_client()
    system = ENGAI_SYSTEM_PROMPT
    if system_extra:
        system += f"\n\n## Qo'shimcha kontekst:\n{system_extra}"

    messages = list(history or [])
    messages.append({"role": "user", "content": message})

    logger.debug(f"AI chat → model={model}, xabar uzunligi={len(message)}")

    response = client.messages.create(
        model=model, max_tokens=max_tokens,
        system=system, messages=messages,
    )

    total_tokens = response.usage.input_tokens + response.usage.output_tokens

    # Metrikani qayd etish
    metrics.record_ai_call(model=model, tokens=total_tokens, call_type="chat")

    logger.info(f"AI chat ← {total_tokens} token, model={response.model}")

    return {
        "reply": response.content[0].text,
        "model": response.model,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "total_tokens": total_tokens,
    }


async def analyze_document(text: str, question: str) -> dict:
    client = get_client()
    prompt = f"""Muhandislik hujjatini tahlil qiling:\n\n## Hujjat:\n{text[:8000]}\n\n## Savol:\n{question}"""

    logger.debug(f"Hujjat tahlili → hujjat uzunligi={len(text)}")

    response = client.messages.create(
        model="claude-sonnet-4-20250514", max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )
    tokens = response.usage.input_tokens + response.usage.output_tokens
    metrics.record_ai_call(model=response.model, tokens=tokens, call_type="analyze")
    logger.info(f"Hujjat tahlili ← {tokens} token")

    return {
        "analysis": response.content[0].text,
        "model": response.model,
        "tokens": tokens,
    }


async def calculate_engineering(formula_request: str) -> dict:
    client = get_client()
    prompt = f"""Muhandislik hisob-kitobini bajaring:\n\n{formula_request}\n\nJavob tuzilmasi:\n1. Berilgan ma'lumotlar\n2. Formulalar\n3. Hisob-kitob jarayoni\n4. Natija va birlik\n5. Standartlar (SNiP/GOST)"""

    logger.debug(f"Hisob-kitob → {formula_request[:80]}...")

    response = client.messages.create(
        model="claude-sonnet-4-20250514", max_tokens=3000,
        messages=[{"role": "user", "content": prompt}],
    )
    tokens = response.usage.input_tokens + response.usage.output_tokens
    metrics.record_ai_call(model=response.model, tokens=tokens, call_type="calculate")
    logger.info(f"Hisob-kitob ← {tokens} token")

    return {
        "calculation": response.content[0].text,
        "model": response.model,
        "tokens": tokens,
    }


def get_available_models() -> list[dict]:
    return [
        {"id": "claude-sonnet-4-20250514", "name": "Claude Sonnet 4",
         "provider": "Anthropic", "description": "Tezkor va aqlli", "recommended": True},
        {"id": "claude-opus-4-5", "name": "Claude Opus 4",
         "provider": "Anthropic", "description": "Eng kuchli", "recommended": False},
    ]