# benslens

Portfolio demo: multilingual EU health/dental benefit docs →
structured, evaluated data + gaps vs statutory baseline.

## Rules
- backend/app/schema.py is the source of truth; LABELLING.md
  defines how values are labelled. Keep them in sync.
- Never commit PDFs, extracted text or secrets (see .gitignore).
- Exception: data/labels/ and data/gold/ contain quotes of at most 25
  words from source PDFs, needed for citations and eval. Re-check before
  making the repo public. Run `make check-quotes` before committing
  either.
- Extracted text goes only in data/extracted/.
- Repo must run with one command: `make up`.
- Every new module gets tests; CI (ruff, mypy, pytest) must pass.
- Eval numbers come only from scripts, never hand-edited.
- Scope is fixed per evening; ask before adding features.
- Gap flags are computed from Plan + Baseline, never stored in Plan. The frontend mocks the Baseline until a real one exists.

## Stack
Python 3.12, FastAPI, SQLAlchemy, Postgres+pgvector, Docker,
React+TypeScript (frontend/), GitHub Actions.

## Models
Main: sonnet. Review: reviewer agent (opus). Search: Explore (haiku).
