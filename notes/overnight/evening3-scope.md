# Evening 3: scope proposal (a draft, not a decision)

`CLAUDE.md` says scope is fixed per evening and to ask before adding features. This is the menu; you pick.

## What the repo has today (verified tonight)
- Schema (`backend/app/schema.py`), labelling rules (LABELLING.md), 26 documents, two reference labellers, comparison and adjudication scripts, 121 tests, CI.
- `backend/app/main.py` is only a health endpoint. `db/init.sql` and Postgres+pgvector exist in docker compose; nothing writes to them yet.
- **There is no Baseline anywhere.** "Statutory baseline" appears in `CLAUDE.md` and the schema docstring only. No file, no schema, no data. This is the biggest unknown for gap flags.
- `data/gold/` has no final gold files yet (one draft). The eval needs gold first.
- No extraction pipeline exists. The labellers are LLM prompts, not a pipeline that CI runs.

## The three pieces

### 1. Gap flags from Plan + Baseline
- Needs a **Baseline definition first**. Decide what it is: for each country (PT, ES, IE), the public-system benefits a private plan is compared against, as numbers per area (covered or not, typical cost share)? Who writes it, and from which source? I cannot invent it; wrong data here would look authoritative in the demo.
- Smallest honest version: a hand-written `baseline.yaml` with one entry per (country, area): `statutory: covered | partly | not_covered`, a one-line source, and a flag rule per area: `gap` if the plan is `excluded`/`not_stated`/`optional_addon` and the baseline says covered; `limit_below` where a number exists; `info` otherwise.
- Gap flags are computed, never stored in `Plan` (rule in `CLAUDE.md`). A function `flags(plan, baseline) -> list[Flag]` with tests; no database needed.
- Effort: small once the baseline exists; unbounded if it must be researched properly.

### 2. Extraction pipeline against gold
- Goal in the README sense: run an extractor on the 26 PDFs, score it against gold with scripts (never hand-edited numbers).
- Needs: final gold (your adjudication), a held-out test split (LABELLING.md §9: the split is committed in `data/splits/test.txt` and `dev.txt`; never look at extraction outputs on the test documents while iterating prompts), a scorer (area status, slot status, value match with basis, evidence page overlap), and a runner that reuses `label_local.py`-style calls.
- `label_local.py` already is a working extractor against a local model. The scorer is the new part: reuse `compare.py`'s `compare()` (it already returns agreed and disagreed fields) as the field-level metric.
- Effort: medium. Depends on gold being finished, so it cannot start before your adjudication.

### 3. React frontend
- A prototype exists on `overnight-review` in `frontend/` (see `notes/overnight/frontend-design.md`). Static JSON from the label files; gap flags are mocked and marked as mocked.
- To become real: a data step that exports gold (not Claude's labels), the Baseline from piece 1, and a decision on whether to serve from FastAPI or stay static.

## Suggested order
1. Finish adjudication and audit (yours). Everything evaluative depends on it.
2. Define the Baseline (a short design conversation, then a small file).
3. `flags()` plus tests.
4. Scorer plus the first extractor run on the **train** split only.
5. Wire the frontend to real gold and real flags.

## Questions for you (nothing blocked on them tonight)
- What is the statutory baseline, and who owns its content?
- Is the demo static (GitHub Pages/Vercel) or served from FastAPI and Postgres? `make up` currently starts the backend and database only.
- Gold: Claude × Qwen (requires the `merge_gold.py --vendor` change in gold-flow.md) or something else?
- Is the frontend for hiring managers (portfolio) or for working analysts? The design note assumes a portfolio reviewer who has 90 seconds.
- The held-out split exists (`data/splits/test.txt`, `dev.txt`, committed). Confirm it is still the split you want before any model run (§9).
