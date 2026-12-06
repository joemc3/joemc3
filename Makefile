PY := .venv/bin/python

.PHONY: check tidy

check:
	$(PY) -m pytest

tidy:
	@echo "Nothing to tidy: this repository starts no containers or services."
