"""
EngAI — AI yadro servisi
Anthropic Claude bilan to'liq integratsiya
"""
import os
from typing import Optional, AsyncGenerator
import anthropic

# Anthropic klienti
_client: Optional[anthropic.Anthropic] = None


def get_client() -> anthropic.Anthropic:
    """Anthropic klientini olish (singleton)."""
    global _client
    if _client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY", "")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY .env faylida topilmadi!")
        _client = anthropic.Anthropic(api_key=api_key)
    return _client


# EngAI tizim prompti
ENGAI_SYSTEM_PROMPT = """Siz EngAI — muhandislik sohasida ixtisoslashgan AI yordamchisiz.

## Imkoniyatlaringiz:
- Fuqarolik, elektr, mexanik va dasturiy ta'minot muhandisligi bo'yicha maslahat
- Muhandislik hisob-kitoblarida yordam
- Loyiha hujjatlarini tahlil qilish
- Standartlar va normativlar bo'yicha ma'lumot (SNiP, GOST, ISO)
- Kod yozish va texnik muammolarni hal qilish

## Qoidalar:
- O'zbek tilida javob bering (agar foydalanuvchi boshqa tilda so'ramasa)
- Aniq va professional bo'ling
- Hisob-kitoblar uchun formulalarni ko'rsating
- Xavfsizlikka alohida e'tibor bering
- Bilmasangiz, "bilmayman" deying — taxmin qilmang
"""


async def chat_with_ai(
    message: str,
    history: list[dict] = None,
    system_extra: str = "",
    max_tokens: int = 2048,
    model: str = "claude-sonnet-4-20250514",
) -> dict:
    """
    Claude bilan suhbat.

    Args:
        message: Foydalanuvchi xabari
        history: Oldingi suhbat tarixi [{"role": "user/assistant", "content": "..."}]
        system_extra: Qo'shimcha tizim konteksti
        max_tokens: Maksimal javob uzunligi
        model: AI modeli

    Returns:
        {"reply": str, "model": str, "input_tokens": int, "output_tokens": int}
    """
    client = get_client()

    # Tizim prompti
    system = ENGAI_SYSTEM_PROMPT
    if system_extra:
        system += f"\n\n## Qo'shimcha kontekst:\n{system_extra}"

    # Xabarlar tarixi
    messages = list(history or [])
    messages.append({"role": "user", "content": message})

    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=messages,
    )

    return {
        "reply": response.content[0].text,
        "model": response.model,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "total_tokens": response.usage.input_tokens + response.usage.output_tokens,
    }


async def analyze_document(text: str, question: str) -> dict:
    """
    Hujjatni tahlil qilish.

    Args:
        text: Hujjat matni
        question: Hujjat haqida savol
    """
    client = get_client()

    prompt = f"""Quyidagi muhandislik hujjatini tahlil qiling va savolga javob bering.

## Hujjat:
{text[:8000]}  

## Savol:
{question}

Javobingizda:
1. Asosiy xulosalar
2. Muhim raqamlar va parametrlar
3. Xavf va ogohlantirishlar (agar mavjud bo'lsa)
4. Tavsiyalar
"""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )

    return {
        "analysis": response.content[0].text,
        "model": response.model,
        "tokens": response.usage.input_tokens + response.usage.output_tokens,
    }


async def calculate_engineering(formula_request: str) -> dict:
    """
    Muhandislik hisob-kitoblarini bajarish.

    Args:
        formula_request: Hisob-kitob talabi (masalan: "10m uzunlik, 200kg/m2 yuk uchun to'sinni hisoblang")
    """
    client = get_client()

    prompt = f"""Muhandislik hisob-kitobini bajaring:

{formula_request}

Javobingiz tuzilmasi:
1. **Berilgan ma'lumotlar** — nima berilgan
2. **Formulalar** — qaysi formulalar ishlatiladi (LaTeX formatida)
3. **Hisob-kitob jarayoni** — bosqichma-bosqich
4. **Natija** — aniq qiymat va birlik
5. **Tekshirish** — natija mantiqiymi?
6. **Standartlar** — qaysi SNiP/GOST ga mos

O'zbek tilida, professional va aniq javob bering.
"""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=3000,
        messages=[{"role": "user", "content": prompt}],
    )

    return {
        "calculation": response.content[0].text,
        "model": response.model,
        "tokens": response.usage.input_tokens + response.usage.output_tokens,
    }


def get_available_models() -> list[dict]:
    """Mavjud AI modellar ro'yxati."""
    return [
        {
            "id": "claude-sonnet-4-20250514",
            "name": "Claude Sonnet 4",
            "provider": "Anthropic",
            "description": "Tezkor va aqlli — kundalik vazifalar uchun",
            "recommended": True,
        },
        {
            "id": "claude-opus-4-5",
            "name": "Claude Opus 4",
            "provider": "Anthropic",
            "description": "Eng kuchli — murakkab tahlillar uchun",
            "recommended": False,
        },
    ]
