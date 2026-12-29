# benslens

**[Open the site](https://toja-ferreira.github.io/benslens/)** (in Portuguese, with an English switch)

![The site: an example value beside the insurer's own words, then the list of plans](docs/live.png)

Health insurers explain what they cover in PDFs that are long and all different. benslens turns 74 of those plans, 32 of them
Portuguese, into one format. **Every value it states carries the page and the sentence it came from.** You can look up one benefit across all
Portuguese plans, compare plans side by side, and see what public healthcare already covers.

It is a personal project and gives information, not advice. Most of the data has not been checked by a person.

## The problem worth solving
Reading a PDF with a language model is easy. Knowing when it is wrong is not. So two models from different companies read each
document without seeing each other's answers, and a value is accepted only where they agree.

```mermaid
flowchart LR
  A[Insurer PDF] --> B[Claude reads it]
  A --> C[DeepSeek reads it]
  B --> D{Same answer?}
  C --> D
  D -->|yes| F[Quote checked on the page]
  D -->|no| E[Settled from the PDF and marked, or shown as not confirmed]
  E --> F
  F --> G[Site]
```

## Results
| On 20 documents with known answers | Figures right |
|---|---|
| One model alone (DeepSeek) | 137 of 201 (68%) |
| Two models, where they agree | 133 of 138 (96%) |

- The price: about a third of the figures were left out.
- On the 6 documents kept apart for testing, agreement was right on 36 of 40 (90%).
- The known answers were made with models too, and only partly checked by a person.

## What went wrong
- **Two models can agree and both be wrong.** In four Spanish plans, both gave the charge for using your own doctor as the charge for all
  care. One was live for some hours.
- **A true quote can support a false claim.** Of 30 areas shown as excluded, 13 were excluded only in part of the plan. The
  quotes were real; the conclusion was not.
- **Many early disagreements came from my rules, not the models.** Does "covered" mean no limit? Which of five rows is "the" dental limit?
  Those had to be decided in writing before anything could be scored.
- **Settling disagreements with a model is weaker than agreement.** Claude settled most of them by going back to the PDF. I then tested that
  blind: 52 of 63 figures right (83%), and 14 of 19 (74%) on Portuguese and Spanish documents. Keeping Claude's first reading would have
  scored 55. The site marks every such value and gives the score.

## How it is built
| Part | Where |
|---|---|
| Data format, which rejects contradictions | `backend/app/schema.py` (Pydantic) |
| Rules the models follow | `LABELLING.md` |
| Pairing, quote checks and scoring | `scripts/` |
| Daily check for changed documents | `scripts/watch.py`, GitHub Actions |
| Chat with sources, on your own computer only | `backend/app/agent.py` (FastAPI) |
| Site | `frontend/` (React, TypeScript) |

More: [how it works, all limits and scores](docs/details.md) · [every decision and its evidence](docs/decisions.md)

## Run it
```bash
make up                                      # API and Postgres
make test                                    # ruff, mypy, pytest
cd frontend && npm install && npm run dev    # the site
```
The chat needs a model key: `cp .env.example .env` and fill in `LLM_*`. To check every quote against the PDFs: `make download check-quotes`.

## Licence
The code is under the [MIT licence](LICENSE). It does not cover the insurers' documents or the short quotes from them in `data/`.
