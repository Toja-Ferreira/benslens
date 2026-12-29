# benslens

**Live: https://toja-ferreira.github.io/benslens/** (in Portuguese, with an English switch)

![A Portuguese plan next to what the SNS covers](docs/live.png)

Health insurance documents are hard to compare: each insurer lays them out its own way. benslens turns them into one
format where **every value carries the page and the quote it came from**, puts each plan next to what public healthcare
already covers, and measures how often the models that read the documents are right.

It is information, not advice. Confirm with the insurer before deciding anything.

## What it does
- **74 plans**: 32 from Portugal, which the site opens on, then Spain (17), France (5), Italy (3) and Ireland (17). Another 10
  are listed by name and link only.
- **15 benefit areas a plan**: what is covered, limits, what you pay and waiting periods, each with its source.
- **Next to public healthcare**: the SNS in Portugal, and the public system of each other country, from official sources.
- **Compares plans side by side**, links to the insurer's own PDF, and has a "report a mistake" link on each benefit.
- **A chat** answers questions about the plans, on your own computer only. The public site does not have it.

## Results
| What was measured | Result |
|---|---|
| Figures two models agree on, 20 documents with known answers | 133 of 138 right (96%) |
| Figures from DeepSeek alone, same documents | 137 of 201 right (68%) |
| Figures two models agree on, the 6 test documents only | 36 of 40 right (90%) |
| Quotes in the published data found on the page they cite | all (`data/eval/quote-check.md`) |

The price of agreement: about a third of the figures were left out, and the site says "not confirmed" and links to the PDF. In the 41
automatic plans outside Ireland Claude then went back to the PDFs and settled what it could (280 unconfirmed values became 24); **how often those
decisions are right has not been measured**, and the site marks each one. The known answers
were themselves made with models and only partly checked by a person. Details are below.

## Limits
- **Most of what you see has not been checked by a person.** 48 of the 74 plans were read by two models and reviewed by
  nobody; the site flags each one. The other 26 are reference answers, partly checked by hand.
- **Both models can make the same mistake.** It was found in 4 of the 48, all Spanish, and one of them had been
  live for some hours. There may be others.
  Another: of the 30 areas shown as excluded, 13 were not excluded for the whole plan. Those became "not confirmed".
- **France and Italy are new ground.** The method was never tested on French or Italian documents, and their public
  healthcare data has no score. In the Italian plans the models differed on most points, and Claude settled those.
- **Every plan found is shown, with flags, even when little of it could be confirmed.** A value the models disagree on, one
  known to be wrong, one whose quote cannot be checked and one the format cannot hold show as "not confirmed", with a link
  to the PDF. They count for nothing in the comparison or next to public healthcare. Outside Ireland each one says why.
- **Values settled by Claude rest on one model's judgement**, not on two agreeing. Some quotes were read on a picture of the page,
  where the PDF's text is garbled, and no program can check those.
- **Ten plans are only a name and a link**, because nobody could read their document: the site refuses downloads, the
  link is dead, or the file is on another company's site.
- **There is no test set for the current rules.** The one being built was given up so that no plan is hidden
  (`docs/holdout-v3.md`).
- **No prices**, and no plan whose document is not public. Some documents are old: one Generali sheet is
  from 2018. Files last changed more than two years ago are labelled with their year, and with "still published by the insurer"
  when the daily check found the same document at the link.
- **French amounts given as a share of the state tariff are not recorded**: the format cannot hold them
  (`docs/proposals/state-tariff.md`).
- No native reader has checked the Portuguese of the site.
- Only each area's **first row** is recorded; other rows are noted in `ambiguities`, not evaluated. Rules v3
  add a place for them (`other_rows`), still empty for every document. This
  can keep the less useful number, such as emergency dental instead of routine visits.
- Only **one tier** per document: the first that includes outpatient cover.
- The public baseline describes one person: a working adult with no medical card, exemption or long-term illness.
  It leaves out waiting times, and no person has checked it.
- The database is not used yet, and extraction is a command, not a service. The agent reads the data files directly.
- Labels refer to the file whose sha256 is in `data/manifest.json`, not to the URL. Some insurers generate
  PDFs on request, so downloads can differ in bytes.
- CI does not download insurer PDFs, so quotes are checked locally. `data/eval/quote-check.md` is the last run.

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
- **Rules** (`LABELLING.md`): the labelling prompt is built from them, and each label records its hash.
  The reference answers were made with v2 of the rules. Only the automatic plans use v3, and **v3 has no score yet**. The scorer refuses
  to compare labels made with different versions.
- **Quote check** (`scripts/check_quotes.py`): each quote must appear on the page it cites.
- **Automatic level** (`scripts/add_document.py`, `scripts/pair.py`, `data/automatic.yaml`): Claude and DeepSeek each
  read the document without seeing the other, and only what they agree on is shown. Nobody reviews it, the app marks
  it, and it is never used for scoring. See below.
- **Decisions** (`docs/decisions.md`): each choice of method, its evidence, and what is still unproven.
- **Test split** (`data/splits/`): 6 of the 26 documents, fixed before any extraction prompt existed, and since
  read for error analysis. New claims need newly chosen documents that nobody has read (`docs/holdout-v3.md`).
- **Agent** (`backend/app/agent.py`, `tools.py`, endpoint `POST /chat`): answers questions in plain words
  using four lookup tools over the reference answers and the automatic plans. See below.
- **Collecting** (`scripts/collect.py`, `data/collected.yaml`): public PDFs from insurers' own sites, where `robots.txt`
  allows it, with date and hash.
- **Frontend** (`frontend/`, React and TypeScript): the plan list, public healthcare, comparison, and the source of each
  value. GitHub Pages serves a build without the chat, from `main`.

## What I found
This part is about the 26 reference documents, from before the automatic plans.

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

| Measure | Gemini 3.8 Flash (PDF) | DeepSeek V4.1 Flash (parsed PDF and text) | DeepSeek V4.1 Flash (text) | Qwen, local (text) |
|---|---|---|---|---|
| Is the area covered? | 95.6% | 98.9% | 96.7% | 92.2% |
| Is a limit, charge or waiting period stated? | 98.1% | 98.5% | 97.4% | 90.4% |
| Exact limits and charges | 88.4% (38/43) | 68.9% (31/45) | 66.7% (30/45) | 44.4% (24/54) |
| Waiting periods | 100% (7/7) | 87.5% (7/8) | 75.0% (6/8) | 57.1% (4/7) |
| Exclusions (F1) | 100% | 100% | 100% | 94.3% |

Gemini and DeepSeek are the fairer figures, as they had no part in the reference answers. The totals differ between models
because a field counts when either the reference or the model has a value. From `data/eval/`, written by
`scripts/score.py`. Six documents are too few for a general claim: Gemini's
"exact limits and charges" runs from 50% to 100% between single documents.

**These scores do not show that Gemini is the better reader.** Most of its lead on exact amounts comes from one Vhi
plan; on the other five documents it has 23 of 27 and DeepSeek 21 of 27. Each document was read once, and DeepSeek
later gave different answers to the same document with the same settings. `docs/decisions.md` lists every choice
of method in this project with its evidence, including the ones that have none and the ideas that failed.

Letting DeepSeek's own parser read the PDF pages barely changed its exact limits and charges, so lost table
layout does not explain most of its gap to Gemini. Four of its 14 misses there are one real yearly cap that VHI
sets on a whole section, which it copied to each benefit in it; rules v3 now covers that case, and is not
scored yet. In the text run, VHI was run again before scoring, because the script's output cap had cut its
first reply short.

### Where Gemini misses
All 17 graded misses on the 6 test documents, by cause (`data/eval/gemini-flash-eval-test-errors.md`,
written by `scripts/errors.py`, which lists each one with the reference and the model's value):

| Cause | Misses | Example |
|---|---|---|
| Missed (reference says no limit or no charge, model says not stated) | 5 | 4 of them in one document: "100% cover" cells that mean no limit |
| Invented (reference says not stated, model gives a value or status) | 3 | an area marked covered or excluded that the document does not mention |
| Wrong row (another row of the same area) | 3 | picked "Home birth up to €4,000" where the reference takes the first row |
| Wrong period (right amount, other basis) | 2 | "per claim" where the reference says "per visit"; "per year" on a percentage with no period |
| Other (area status, insurer name, network model) | 4 | "ASISA" for the full insurer name |

No single cause dominates, and the largest group comes mostly from one document, so there is no cheap
fix aimed at one pattern. I checked the PDF page of each of the 5 misses in "exact limits and charges"
against LABELLING.md. One is a clear Gemini error and four are ambiguous (the reference answers are unchanged):
- Clear error: the 4D maternity row. The table lists "3 nights" first and "Home birth up to €4,000" second,
  and the rules take the first row.
- Ambiguous: Asisa mental health. The page lists "Hospitalización psiquiátrica: 50 días" before
  "Psicoterapia: 20 sesiones"; the reference took the psychotherapy row, Gemini the first row.
- Ambiguous: VHI optical. The reference took the eye test (€30), but the rules file puts eye consultations under
  specialist and defines optical as glasses and lenses, which is the €150 row Gemini took.
- Ambiguous: 4D optical. "50% up to €150 per policy year": the year can belong to the cap or to the percentage.
- Ambiguous: 4D pharmacy. "€20 x 5 prescriptions": a prescription is neither a "visit" nor a "claim" in the v2 rules.

Rules v3 settle the last two. That was learned from these documents, so it cannot be measured on them.

A planned step that sends
fields failing the schema or the quote check back to the model was not run: the baseline already retries
on schema errors, and only 1 quote in the 6 documents failed the check (`docs/repair-experiment.md`).
The test documents have now been read for this analysis, so a fix designed from it would need fresh
documents to be measured fairly.

One of Gemini's 188 quotes is not word for word: it wrote "correcção" for "correção". The quote check ignores
case, spacing and punctuation but not spelling or accents, so this counts as a failure. It is reported in
`data/eval/quote-check.md` and does not stop the check, because a model's scored output is not corrected.

## The agent
![Asking the agent: a lookup with sources, a request for advice it declines, a plan it does not have](docs/demo.gif)

Ask "which Laya plans cover emergency visits, and how much?" and it looks the answer up, then replies with
the amounts, the quotes and a link to the insurer's PDF at that page.

It is deliberately limited:
- **It can only read the 26 reference documents and the automatic ones**, through four tools: `list_plans`, `get_plan`,
  `get_benefit`, `compare`. No PDFs, no web, no outside knowledge. Asked about a plan it does not have, it
  says so.
- **It keeps "not stated" apart from "no limit"**, and an amount with no period stays "no period stated".
- **It is told to give no advice.** If a reply recommends a plan anyway, a word list in three languages
  catches common phrasings and the reply is replaced. Advice worded another way can get through.
- **Numbers are checked after the fact:** a number in an answer that the tools did not return is flagged on
  screen, not removed. A page number cannot vouch for an amount, and only a count returned by a tool can vouch
  for a number of documents. The check does not know which plan a number belongs to, and misses numbers
  written as words.

The model is any server that speaks the OpenAI chat protocol with tool calls (DeepSeek, Gemini, a local
model). Set `LLM_BASE_URL`, `LLM_MODEL` and `LLM_API_KEY` in `.env` (see `.env.example`).
`scripts/agent_eval.py` asks questions whose answers are known from the reference data and writes
`data/eval/agent-<model>.md`. DeepSeek passed 19 of 19 on 2026-12-25, in a single run before the latest
change to its prompt and tools, and 18 of
19 the day before: asked in Portuguese for the best plan for a small company, it listed the group plans and the
check found no clear refusal. The app's advice filter did not step in either, so expect this to happen again. The local Qwen has only an older run, 12 of 13, from before the
tools returned counts and before advice was tested. The Qwen run predates the automatic plans. The checks are mechanical and blunt.

`/chat` takes 10 questions a minute and 200 a day, from everyone together, counted in memory. That caps the
cost of a mistake. It is not enough to expose the endpoint publicly with a paid key.

## How far to trust the reference answers
They are **model-assisted, not hand-labelled ground truth**:
- Claude wrote the recommendations for the disagreements and a person approved them, mostly in groups.
  Most went Claude's way, so Claude models are not scored against these answers.
- Qwen's scores are not independent, because it helped write them.
- Fields where both labellers agreed were spot-checked by hand against the PDFs: 39 sampled fields (20 filled
  values and 20 of all values, one in both), all correct (`data/labels/compare-local/agreement.md`). The other
  ~1,370 agreed fields are unchecked, so shared mistakes may remain.
- Six recorded limits are known to be wrong and are listed in `data/caveats.json`. Five have the wrong period,
  mostly because the v2 rules had no better option. The sixth is a cap on treatment abroad recorded as the
  in-patient limit too. A person checked all six against the PDFs on 2026-12-24. The app and the chat show them
  corrected; the reference files and the scores are unchanged. The list is what turned up, not a full check.

## The automatic plans
```bash
make add ID=es_example URL=https://... COUNTRY=ES     # TYPE=table_of_cover for an Irish table
```
This sends the PDF to DeepSeek with your key (about $0.03). Then run the `labeller` agent of Claude Code on the same
id, and `make pair`. Where the two readings differ, the app says "Not confirmed" and links to the PDF; the quotes of both stay in
the source panel. Claude can then decide such a value from the PDF, or say why it stays open, in `data/settled.yaml`. The decisions
hold only for that version of the document, and `scripts/pair.py` refuses one for a value that is already confirmed.

**Why two readings:** on 20 documents with known answers, 133 of the 138 figures the two agreed on were right (96%),
against 137 of 201 for DeepSeek alone. The price is that about a third of the figures are not shown. On the six test
documents it was 36 of 40. The full test, and what speaks against it, is in `docs/decisions.md`.

**What it does not catch:** a mistake both models make. It was found in 4 of the 48 plans (two from AXA, Previsora
and Acunsa): each model gave the charge for using your own doctor as the charge for all care. Claude
has since replaced them with what the document says about the insurer's network (`data/settled.yaml`). They were found only because that mistake was already known. `docs/check-sheet.csv` has
58 values drawn at random to be checked against the documents; the owner has answered 41, all "right". The 20 test documents came from
Portuguese, Spanish and Irish insurers, and say little about a new one.

## Keeping up with the documents
Every day `scripts/watch.py` downloads each document again and compares its words with the ones we read. If they changed, or
the file is gone, the plan says so at the top. It also looks at 34 pages of Portuguese insurers for new health PDFs. What it
finds goes into one GitHub issue. **It does not read the new version by itself**, so no key is kept on GitHub: `make reread ID=...` has
DeepSeek read it, Claude Code's `labeller` agent reads it apart, and `make reread-done` publishes what they agree on. Allianz refuses
programs, Médis does not answer GitHub's servers (`make watch` checks it from a normal computer), and Victoria, Generali Tranquilidade, Crédito Agrícola and Millennium have no page it can search for new documents.

## Against public healthcare
Each plan is compared with what the public system of its country covers in the same 15 areas (`data/baseline/`). The answers
come from laws, health services, regulators and the European Commission's country guides, each with a quote and a link.
Claude and DeepSeek read those sources apart, and an answer they differ on shows as "Not confirmed".

A **gap** is an area the plan excludes and the public system does not fully cover. When either side is unclear, or the plan
has it only as an add-on, the app says "Check". A value that is not confirmed gives no flag. Flags are computed on screen and never stored. Today no plan
has a gap: plans rarely state an exclusion for the whole plan, so an area they leave out is a "Check".

For Portugal, Spain and Ireland the two agreed on 81 of 90 answers, and all 81 matched a key written before the readings were opened. Claude wrote
that key and is also one of the readers, so this is weak evidence. France and Italy have no key: the two agreed
on 23 of 30 answers in each. Details: `docs/decisions.md`, "Public baseline".
`make baseline` rebuilds the files from the two readings; it needs the source text (`scripts/baseline.py fetch`).

## Run it
The chat needs a model key; the rest does not.
```bash
make up                  # API and Postgres
make test                # ruff, mypy, pytest
make download check-quotes
.venv/bin/python scripts/score.py gemini-flash-eval
cp .env.example .env   # add LLM_* to enable the chat
cd frontend && npm install && npm run dev   # chat needs the backend: make up
```
