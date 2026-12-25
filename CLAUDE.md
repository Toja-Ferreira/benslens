# benslens

Portfolio demo: multilingual EU health/dental benefit docs →
structured, evaluated data + gaps vs statutory baseline.

## Rules
- backend/app/schema.py is the source of truth; LABELLING.md
  defines how values are labelled. Keep them in sync.
- Never commit PDFs, extracted text or secrets (see .gitignore).
- Exception: data/labels/, data/gold/ and data/baseline/ contain quotes
  of at most 25 words from their sources, needed for citations and eval.
  Run `make check-quotes` before committing the first two, and
  `make baseline` before committing data/baseline/.
- Extracted text goes only in data/extracted/.
- Repo must run with one command: `make up`.
- Every new module gets tests; CI (ruff, mypy, pytest) must pass.
- Eval numbers come only from scripts, never hand-edited.
- Scope is fixed per evening; ask before adding features.
- Gap flags are computed from Plan + Baseline, never stored in Plan. The Baseline is data/baseline/, built by scripts/baseline.py.

## Stack
Python 3.12, FastAPI, SQLAlchemy, Postgres+pgvector, Docker,
React+TypeScript (frontend/), GitHub Actions.

## Models
Main: claude-opus-5-6. Review: reviewer agent (claude-opus-5-6). Search: Explore (haiku).
