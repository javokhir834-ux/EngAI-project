# 1-Bosqich: Muhitni Sozlash — To'liq Qo'llanma

## Maqsad
Python, VS Code va GitHub muhitini to'liq sozlash va loyiha skeletini yaratish.

---

## A. Python O'rnatish

### Windows
1. [python.org](https://python.org/downloads) ga o'ting
2. **Python 3.11.x** yoki yuqorisini yuklab oling
3. O'rnatishda **"Add Python to PATH"** katakchani belgilang ✅
4. Tekshirish:
```
python --version
# Python 3.11.x
```

### macOS
```bash
# Homebrew bilan (tavsiya etiladi)
brew install python@3.11

# Tekshirish
python3 --version
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

---

## B. VS Code O'rnatish

1. [code.visualstudio.com](https://code.visualstudio.com) dan yuklab oling
2. O'rnating
3. Quyidagi extensions larni o'rnating:

| Extension | Maqsad |
|-----------|--------|
| Python (Microsoft) | Python qo'llab-quvvatlash |
| Black Formatter | Kod formatlash |
| Pylance | Type hints, autocomplete |
| GitLens | Git tarixi |
| GitHub Copilot | AI yordamchi |
| Error Lens | Xatolarni inline ko'rsatish |

**Tezkor o'rnatish** (terminal orqali):
```bash
code --install-extension ms-python.python
code --install-extension ms-python.black-formatter
code --install-extension eamodio.gitlens
```

---

## C. Git & GitHub Sozlash

### Git O'rnatish
```bash
# Windows: https://git-scm.com dan yuklab oling
# macOS:
brew install git
# Linux:
sudo apt install git
```

### Git Sozlash
```bash
git config --global user.name "Ismingiz"
git config --global user.email "email@example.com"
git config --global core.editor "code --wait"
```

### SSH Kalit Yaratish
```bash
# Kalit yaratish
ssh-keygen -t ed25519 -C "email@example.com"

# Agentga qo'shish
ssh-add ~/.ssh/id_ed25519

# Ochiq kalitni nusxa olish
cat ~/.ssh/id_ed25519.pub
```

**GitHub.com → Settings → SSH Keys → New SSH Key** ga nusxalang.

### GitHub Repo Yaratish
```bash
# GitHub da yangi repo yarating: engai

# Mahalliy loyihani ulash
git init
git add .
git commit -m "feat: 1-bosqich - loyiha skeleti yaratildi"
git branch -M main
git remote add origin git@github.com:USERNAME/engai.git
git push -u origin main
```

---

## D. Loyiha Sozlash

```bash
# Reponi klonlang (yoki yuqoridagi git init qiling)
git clone git@github.com:USERNAME/engai.git
cd engai

# Sozlash skriptini ishga tushiring
python scripts/setup.py

# Virtual muhitni faollashtiring
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Kutubxonalarni o'rnating
pip install -r requirements.txt

# Serverni ishga tushiring
python src/main.py
```

### Muvaffaqiyatli o'rnatish belgisi:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
```

Brauzerda: **http://localhost:8000/docs** — FastAPI Swagger UI

---

## E. Tekshirish

```bash
# Testlarni ishga tushiring
pytest tests/ -v

# Kutilgan natija:
# tests/test_main.py::test_root_endpoint PASSED
# tests/test_main.py::test_health_check PASSED
# tests/test_main.py::test_docs_available PASSED
```

---

## Yaratilgan Fayllar

```
engai/
├── src/
│   ├── __init__.py
│   └── main.py              ← FastAPI asosi
├── tests/
│   └── test_main.py         ← Birinchi testlar
├── config/
│   └── settings.py          ← Sozlamalar moduli
├── scripts/
│   └── setup.py             ← Sozlash skripti
├── docs/
│   └── 01-setup.md          ← Shu fayl
├── .vscode/
│   ├── settings.json        ← VS Code sozlamalari
│   └── extensions.json      ← Tavsiya etilgan extensions
├── .github/
│   └── workflows/
│       └── ci.yml           ← GitHub Actions
├── requirements.txt         ← Python kutubxonalar
├── .env.example             ← Muhit o'zgaruvchilari namunasi
├── .gitignore               ← Git istisnolar
└── README.md                ← Loyiha hujjati
```

---

## Keyingi Bosqich

**2-bosqich**: FastAPI asosi — routerlar, modellar, middleware
