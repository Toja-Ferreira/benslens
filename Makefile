.PHONY: up test download check-quotes

up:
	docker compose up --build

.venv/.installed: pyproject.toml
	python3 -m venv .venv
	.venv/bin/pip install -q -e ".[dev]"
	touch $@

test: .venv/.installed
	.venv/bin/ruff check .
	.venv/bin/mypy --strict
	.venv/bin/pytest

download: .venv/.installed
	.venv/bin/python scripts/download.py

# Run before committing labels or gold. Needs the PDFs (make download).
check-quotes: .venv/.installed
	.venv/bin/python scripts/check_quotes.py
