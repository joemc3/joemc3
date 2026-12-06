PY := .venv/bin/python

.PHONY: check tidy

check:
	$(PY) -m pytest

tidy:
	rm -rf .pytest_cache
	find . -name __pycache__ -not -path "./.venv/*" -type d -prune -exec rm -rf {} +
