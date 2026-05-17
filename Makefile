# EngAI — Test buyruqlari

.PHONY: test test-v test-cov test-unit test-fast clean-test

# Barcha testlar
test:
	pytest tests/ -v

# Batafsil natija
test-v:
	pytest tests/ -v --tb=short

# Coverage bilan
test-cov:
	pytest tests/ -v --cov=src --cov-report=term-missing --cov-report=html:htmlcov
	@echo "\n📊 HTML hisobot: htmlcov/index.html"

# Faqat unit testlar (DB siz)
test-unit:
	pytest tests/test_services.py tests/test_health.py -v

# Tez tekshirish (verbose emas)
test-fast:
	pytest tests/ -q --tb=no

# Muayyan test fayl
test-auth:
	pytest tests/test_auth.py -v

test-projects:
	pytest tests/test_projects.py -v

test-ai:
	pytest tests/test_ai.py -v

# Test DB ni tozalash
clean-test:
	rm -f test_engai_7.db
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -f .coverage
	@echo "✅ Test fayllari tozalandi"
