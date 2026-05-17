# EngAI 🤖

AI-powered engineering assistant — muhandislik jarayonlarini avtomatlashtirish uchun aqlli tizim.

## Loyiha haqida

EngAI — bu muhandislik sohasidagi hujjatlar, hisob-kitoblar va loyiha boshqaruvini AI yordamida avtomatlashtiradigan platforma.

## Texnologiyalar

- **Python 3.11+** — asosiy dasturlash tili
- **FastAPI** — REST API framework
- **OpenAI / Anthropic API** — AI imkoniyatlari
- **SQLAlchemy** — ma'lumotlar bazasi ORM
- **PostgreSQL** — asosiy ma'lumotlar bazasi
- **Redis** — keshlash va navbatlar
- **Docker** — konteynerizatsiya

## Tezkor boshlash

### Talablar
- Python 3.11 yoki yuqori
- Git
- VS Code (tavsiya etiladi)

### O'rnatish

```bash
# Reponi klonlash
git clone https://github.com/yourusername/engai.git
cd engai

# Virtual muhit yaratish
python -m venv .venv

# Aktivlashtirish (Windows)
.venv\Scripts\activate

# Aktivlashtirish (macOS/Linux)
source .venv/bin/activate

# Kutubxonalarni o'rnatish
pip install -r requirements.txt

# Muhit o'zgaruvchilarini sozlash
cp .env.example .env
# .env faylini tahrirlang va API kalitlarini kiriting

# Serverni ishga tushirish
python src/main.py
```

## Loyiha tuzilmasi

```
engai/
├── src/                    # Asosiy kod
│   ├── api/               # API endpointlar
│   ├── models/            # Ma'lumotlar modellari
│   ├── services/          # Biznes mantiq
│   └── utils/             # Yordamchi funksiyalar
├── tests/                 # Testlar
├── docs/                  # Hujjatlar
├── scripts/               # Skriptlar
├── config/                # Sozlamalar
├── requirements.txt       # Python kutubxonalar
├── .env.example           # Muhit o'zgaruvchilari namunasi
└── README.md              # Shu fayl
```

## Bosqichlar

- [x] **1-bosqich** — Muhitni sozlash (Python, VS Code, GitHub)
- [ ] **2-bosqich** — FastAPI asosi
- [ ] **3-bosqich** — Ma'lumotlar bazasi integratsiyasi
- [ ] **4-bosqich** — AI servis integratsiyasi
- [ ] **5-bosqich** — Autentifikatsiya tizimi
- [ ] **6-bosqich** — Frontend
- [ ] **7-bosqich** — Test qoplami
- [ ] **8-bosqich** — Docker
- [ ] **9-bosqich** — CI/CD
- [ ] **10-bosqich** — Monitoring
- [ ] **11-bosqich** — Deploy

## Hissa qo'shish

1. Fork qiling
2. Feature branch yarating (`git checkout -b feature/yangi-imkoniyat`)
3. O'zgarishlarni commit qiling (`git commit -m 'feat: yangi imkoniyat qo'shildi'`)
4. Branchni push qiling (`git push origin feature/yangi-imkoniyat`)
5. Pull Request oching

## Litsenziya

MIT License — batafsil [LICENSE](LICENSE) faylini ko'ring.
