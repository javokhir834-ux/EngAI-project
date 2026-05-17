## EngAI — GitHub Secrets va Repo Sozlamalari

### 1. GitHub Secrets qo'shish
GitHub repo → Settings → Secrets and variables → Actions → New repository secret

#### Majburiy secrets:
| Secret nomi | Qiymat | Izoh |
|-------------|--------|------|
| `ANTHROPIC_API_KEY` | `sk-ant-...` | Anthropic API kaliti |
| `JWT_SECRET_KEY` | Tasodifiy uzun matn | `openssl rand -hex 32` |

#### Deploy uchun (server bo'lsa):
| Secret nomi | Qiymat |
|-------------|--------|
| `STAGING_HOST` | `123.45.67.89` |
| `STAGING_USER` | `ubuntu` |
| `STAGING_SSH_KEY` | SSH private key matni |
| `PROD_HOST` | Production server IP |
| `PROD_USER` | `ubuntu` |
| `PROD_SSH_KEY` | SSH private key matni |

---

### 2. Branch himoyasi (Branch Protection Rules)
GitHub repo → Settings → Branches → Add rule

**main branch uchun:**
- ✅ Require a pull request before merging
- ✅ Require status checks to pass before merging
  - `Backend Tests`
  - `Frontend Check`
- ✅ Require branches to be up to date
- ✅ Do not allow bypassing the above settings

---

### 3. Environments yaratish
GitHub repo → Settings → Environments

**staging:**
- Environment URL: `https://staging.engai.uz`
- Secrets: yuqoridagi STAGING_* secretlar

**production:**
- Environment URL: `https://engai.uz`
- ✅ Required reviewers: (o'zingizni qo'shing)
- ✅ Wait timer: 5 daqiqa
- Secrets: yuqoridagi PROD_* secretlar

---

### 4. Pre-commit o'rnatish (mahalliy)
```bash
pip install pre-commit
pre-commit install
pre-commit install --hook-type commit-msg

# Tekshirish
pre-commit run --all-files
```

---

### 5. Commit xabar formati (Conventional Commits)
```
feat: yangi imkoniyat qo'shildi
fix: xato tuzatildi
docs: hujjat yangilandi
test: test qo'shildi
refactor: kod qayta yozildi
chore: texnik ishlar
perf: tezlik oshirildi
```

Misol:
```bash
git commit -m "feat: AI calculate endpoint qo'shildi"
git commit -m "fix: JWT token muddati to'g'irlandi"
git commit -m "test: projects CRUD testlar qo'shildi"
```
