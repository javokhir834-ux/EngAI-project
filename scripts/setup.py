#!/usr/bin/env python3
"""
EngAI — Birinchi marta sozlash skripti
Ishga tushirish: python scripts/setup.py
"""

import os
import sys
import subprocess
from pathlib import Path


def print_step(step: str, status: str = "..."):
    print(f"\n{'='*50}")
    print(f"  {step}")
    print(f"{'='*50}")


def run_command(cmd: str, description: str = ""):
    print(f"  ▶ {description or cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  ✗ Xato: {result.stderr}")
        return False
    print(f"  ✓ Muvaffaqiyatli")
    return True


def setup():
    print("\n🤖 EngAI — Muhitni sozlash boshlanmoqda...\n")

    # 1. Python versiyasini tekshirish
    print_step("1. Python versiyasini tekshirish")
    py_version = sys.version_info
    if py_version.major < 3 or py_version.minor < 11:
        print(f"  ✗ Python 3.11+ kerak. Sizda: {sys.version}")
        sys.exit(1)
    print(f"  ✓ Python {py_version.major}.{py_version.minor}.{py_version.micro}")

    # 2. Virtual muhit yaratish
    print_step("2. Virtual muhit yaratish")
    if not Path(".venv").exists():
        run_command("python -m venv .venv", "Virtual muhit yaratilmoqda")
    else:
        print("  ✓ .venv allaqachon mavjud")

    # 3. .env fayl yaratish
    print_step("3. .env fayl tekshirish")
    if not Path(".env").exists():
        if Path(".env.example").exists():
            import shutil
            shutil.copy(".env.example", ".env")
            print("  ✓ .env fayl .env.example dan yaratildi")
            print("  ⚠  .env faylini oching va API kalitlarini kiriting!")
        else:
            print("  ✗ .env.example topilmadi")
    else:
        print("  ✓ .env fayl mavjud")

    # 4. Zarur papkalar
    print_step("4. Kerakli papkalarni yaratish")
    dirs = ["logs", "uploads", "temp"]
    for d in dirs:
        Path(d).mkdir(exist_ok=True)
        print(f"  ✓ {d}/ yaratildi")

    # 5. Tayyor!
    print("\n" + "="*50)
    print("  🎉 Sozlash tugadi!")
    print("="*50)
    print("""
  Keyingi qadamlar:

  1. Virtual muhitni faollashtiring:
     Windows:  .venv\\Scripts\\activate
     Mac/Linux: source .venv/bin/activate

  2. Kutubxonalarni o'rnating:
     pip install -r requirements.txt

  3. .env faylini tahrirlang:
     API kalitlarini kiriting

  4. Serverni ishga tushiring:
     python src/main.py

  5. Brauzerda oching:
     http://localhost:8000/docs
""")


if __name__ == "__main__":
    setup()
