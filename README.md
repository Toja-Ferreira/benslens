# benslens

Comparing health insurance plans means reading insurer PDFs in different languages, each laid out its own
way. benslens turns those documents (Portugal, Spain, Ireland) into one structured format where **every
value carries the page and quote it came from**, and measures how well a model can do that.

A portfolio project, still in progress.

![Comparing plans](docs/compare.png)

## What the data looks like
One of 15 benefit areas in one plan, shortened:

```json
{
  "area": "emergency",
  "status": "covered",
  "limits": [{ "money": { "amount": 50, "currency": "EUR" }, "basis": "per_visit" }],
  "cost_sharing": [
    { "kind": "coinsurance", "member_pct": 50, "basis": "per_visit" },
    { "kind": "excess", "money": { "amount": 10, "currency": "EUR" }, "basis": "per_year" }
  ],
  "evidence": [{ "page": 2, "quote": "Hospital casualty charge: 50% of costs up to €50 per visit" }]
}
```

The format keeps apart things that look alike on the page: "not covered", "not stated", "no limit" and
"limit of X". An amount with no period is recorded as `unspecified`, never guessed.

## How it works
```
insurer PDFs ──> two models label each one blind ──> agreements accepted
                                                 └─> disagreements settled by written rules ──> data/gold
                                                                                                    │
                                     another model labels the test documents ──> scripts/score.py <─┘
```

- **Schema** (`backend/app/schema.py`, Pydantic): rejects contradictions such as "no limit" with an amount.
- **Rules** (`LABELLING.md`): the labelling prompt is built from them, and each label records its hash,
  so a label made with older rules is not silently reused.
- **Quote check** (`scripts/check_quotes.py`): each quote must appear on the page it cites.
- **Test split** (`data/splits/`): 6 of the 26 documents, fixed before any extraction prompt existed.
- **Frontend** (`frontend/`, React and TypeScript): plan list, comparison, and the source of each value.

## What I found
The two labellers (Claude, and Qwen running locally) agreed on most questions but not on the numbers
(`data/labels/compare-local/agreement.md`, 26 documents):

| Field | Agreement |
|---|---|
| Is the area covered? | 93% |
| Exact limits | 34% |
| Exact charges | 34% |

Many of the largest groups of disputes were gaps in the rules rather than misreadings: does "Covered"
mean no limit? Is "up to €80 per month" a yearly figure? Which of five rows is "the" dental limit? Each had
to be decided in writing before any model could be scored on it.

### Scores on the 6 test documents

| Measure | Gemini 3.8 Flash | Qwen (local) |
|---|---|---|
| Is the area covered? | 95.6% | 92.2% |
| Is a limit, charge or waiting period stated? | 98.1% | 90.4% |
| Exact limits and charges | 88.4% (38/43) | 44.4% (24/54) |
| Waiting periods | 100% (7/7) | 57.1% (4/7) |
| Exclusions (F1) | 100% | 94.3% |

Gemini is the fairer figure, as it had no part in the reference answers. The totals differ between models
because a field counts when either the reference or the model has a value. From `data/eval/`, written by
`scripts/score.py`. Six documents is a small sample, so treat every figure as indicative.

One of Gemini's 188 quotes is not word for word (it wrote "correcção" for "correção"). The default quote check
skips model test outputs, so run `scripts/check_quotes.py data/labels/gemini-flash-eval` to see it.

## How far to trust the reference answers
They are **model-assisted, not hand-labelled ground truth**:
- Claude wrote the recommendations for the disagreements and a person approved them, mostly in groups.
  Most went Claude's way, so Claude models are not scored against these answers.
- Qwen's scores are not independent, because it helped write them.
- Fields where both labellers agreed have not been audited, so shared mistakes may remain.

## Run it
```bash
make up                  # API (health check only) and Postgres
make test                # ruff, mypy, pytest
make download check-quotes
.venv/bin/python scripts/score.py gemini-flash-eval
cd frontend && npm install && npm run dev
```

## Limitations
- Only each area's **first row** is recorded; other rows are noted in `ambiguities`, not evaluated. This
  can keep the less useful number, such as emergency dental instead of routine visits.
- Only **one tier** per document: the first that includes outpatient cover.
- No "per month" or "per 24 months" period in the format.
- The frontend shows Claude's labels, not the reference answers. Its "public healthcare baseline" and gap
  flags are placeholders, marked as such on screen.
- The database is not used yet, and there is no extraction service or agent.
- Labels refer to the file whose sha256 is in `data/manifest.json`, not to the URL. Some insurers generate
  PDFs on request, so downloads can differ in bytes.
- CI does not download insurer PDFs, so quotes are checked locally.
