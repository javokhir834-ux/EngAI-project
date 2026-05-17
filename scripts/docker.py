#!/usr/bin/env python3
"""
EngAI — Docker boshqaruv skripti
Ishga tushirish: python scripts/docker.py [buyruq]
"""
import subprocess
import sys
import os


def run(cmd, desc=""):
    print(f"\n▶ {desc or cmd}")
    result = subprocess.run(cmd, shell=True)
    return result.returncode == 0


def start_dev():
    """Development muhitini ishga tushirish."""
    print("🚀 EngAI development muhiti ishga tushmoqda...")
    if not os.path.exists(".env"):
        print("⚠️  .env fayl topilmadi! .env.example dan nusxa oling.")
        return
    run("docker compose up --build -d", "Konteynerlarni ishga tushirish")
    print("""
✅ Tayyor! Quyidagi manzillar mavjud:

  🌐 Frontend:  http://localhost:3000
  🔧 Backend:   http://localhost:8000
  📖 API Docs:  http://localhost:8000/docs
  🗄️  Adminer:  http://localhost:8080
     (Server: postgres, User: engai, Pass: engai_pass)
""")


def stop():
    """Konteynerlarni to'xtatish."""
    run("docker compose down", "To'xtatish")
    print("✅ Barcha konteynerlar to'xtatildi")


def restart():
    """Qayta ishga tushirish."""
    run("docker compose restart", "Qayta ishga tushirish")


def logs(service=""):
    """Loglarni ko'rish."""
    cmd = f"docker compose logs -f {service}" if service else "docker compose logs -f"
    run(cmd, f"Loglar: {service or 'hammasi'}")


def status():
    """Konteynerlar holati."""
    run("docker compose ps", "Konteynerlar holati")


def rebuild():
    """Image ni qayta qurish."""
    run("docker compose down", "To'xtatish")
    run("docker compose build --no-cache", "Qayta qurish")
    run("docker compose up -d", "Ishga tushirish")


def clean():
    """Hamma narsani tozalash (ma'lumotlar ham o'chadi!)."""
    confirm = input("⚠️  BARCHA MA'LUMOTLAR O'CHADI! Davom etasizmi? (ha/yo'q): ")
    if confirm.lower() == "ha":
        run("docker compose down -v --remove-orphans", "To'liq tozalash")
        print("✅ Tozalandi")
    else:
        print("Bekor qilindi")


def shell(service="backend"):
    """Konteyner ichiga kirish."""
    run(f"docker compose exec {service} /bin/bash", f"{service} shelliga kirish")


COMMANDS = {
    "start":   (start_dev, "Development muhitini ishga tushirish"),
    "stop":    (stop,      "To'xtatish"),
    "restart": (restart,   "Qayta ishga tushirish"),
    "logs":    (logs,      "Loglarni ko'rish"),
    "status":  (status,    "Holat"),
    "rebuild": (rebuild,   "Qayta qurish"),
    "clean":   (clean,     "Tozalash (xavfli!)"),
    "shell":   (shell,     "Konteyner shelliga kirish"),
}


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print("\n📦 EngAI Docker boshqaruv skripti\n")
        print("Buyruqlar:")
        for cmd, (_, desc) in COMMANDS.items():
            print(f"  python scripts/docker.py {cmd:<10} — {desc}")
        print()
        sys.exit(0)

    cmd = sys.argv[1]
    args = sys.argv[2:]
    COMMANDS[cmd][0](*args)
