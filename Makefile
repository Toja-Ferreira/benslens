.PHONY: up test download check-quotes add pair baseline watch reread reread-done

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

# make add   processes everything in data/automatic.yaml without a plan yet
# make add ID=es_x URL=https://... COUNTRY=ES [TYPE=table_of_cover]   sends the PDF to DeepSeek, costs money
add: .venv/.installed
	.venv/bin/python scripts/add_document.py $(if $(ID),$(ID) "$(URL)" $(COUNTRY)) $(if $(TYPE),--type=$(TYPE))

# Publishes what Claude and DeepSeek agree on (docs/decisions.md, trial 3)
pair: .venv/.installed
	.venv/bin/python scripts/pair.py

# Which documents changed at the insurers, checked from this computer. GitHub does it daily, but cannot reach Médis
watch: .venv/.installed
	.venv/bin/python scripts/watch.py

# make reread ID=pt_x [URL=https://...]   sends the new version to DeepSeek, costs about $0.03
# Then run the labeller agent in Claude Code on the id, and make reread-done
reread: .venv/.installed
	.venv/bin/python scripts/reread.py $(ID) $(if $(URL),"$(URL)")

reread-done: pair check-quotes
	.venv/bin/python scripts/document_dates.py
	.venv/bin/python scripts/watch.py pin

# Run before committing labels or gold. Needs the PDFs (make download).
check-quotes: .venv/.installed
	.venv/bin/python scripts/check_quotes.py

# Rebuilds data/baseline/ from the two readings. New sources: scripts/baseline.py fetch, then read (paid)
baseline: .venv/.installed
	.venv/bin/python scripts/baseline.py pair
