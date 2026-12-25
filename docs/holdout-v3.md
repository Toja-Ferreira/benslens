# Holdout for rules v3

**Status: given up on 2026-12-25, by the owner's decision. There is no v3 test set and no v3 score. A future score
needs newly chosen documents that nobody has read.**

Four documents had been drawn (`es_acunsa_global`, `fr_essenza_praeconis`, `pt_multicare_dental`,
`pt_victoria_base_vic3`), and seven look-alikes were kept out of the app with them. Nobody had read or scored any. The
owner decided that no plan is hidden, so two models have now read all eleven and the app shows them
(`docs/decisions.md`, rows 35 and 36). They can never be a fair test again, nor can other editions of them.

What follows is how they were chosen and the rules for the next set. The next one has to be chosen among documents that
are not in the app, and stay out of it until it is scored, which needs the owner's agreement.

### How the four were chosen (written before any file was downloaded)
- Pool: `data/collected.yaml`, every document found on an insurer's own site. The Multicare, Aegon Santander and
  DKV files reserved earlier in `data/candidates.yaml` go back into the pool. Nobody had read them.
- A file can be drawn if it has readable text, at most 60 pages, and a likeness under 0.2 to every document
  already in the project. Likeness here is the share of the smaller document's five-word runs.
- Files with a likeness of 0.2 or more to each other form a family. `scripts/collect.py draw` picks families at
  random (seed 20261225): 4 for Portugal, 3 for Spain, 3 for Italy, 2 for France. One random document of each is
  the test. The rest of its family is kept out of the app too.
- **Changed after the download and before the draw:** 2 for Portugal, 1 for Spain, 1 for France, none for Italy.
  The files that qualified form only 4 families in Portugal, 3 in Spain, 3 in France and 1 in Italy. The first
  numbers would have kept every new Portuguese insurer out of the app. What was known at this point: page counts,
  likeness and families, not what any file says.
- Four documents were not enough for a score. The rule below asks for 12.
- Ireland gets no new documents, so "four per country" no longer applies.
- `data/collected.json` keeps their hashes, and under `was` what each file was before it was released.
- Seen before the draw: only the titles and short excerpts that web searches returned.

The six v2 test documents were read on 2026-12-22 to explain Gemini's misses, and some v3 rules came from
that reading. They stay as they are, for the scores already published. Any claim about v3, a new prompt or a
new model needs documents nobody has read.

## Choosing the documents
1. At least 12 documents, four per country, chosen by insurer and document type from the insurers' sites
   without opening them beyond checking that the file is the right kind. None may be another edition of a
   document in `dev.txt` or `test.txt`.
   `data/candidates.yaml` lists what was found, with how alike each file is to documents already read. Prefer
   a likeness under 0.2. Two of the six v2 test documents share most of their wording with a development
   document (Asisa 0.67, Vhi 0.78), so a different product name is not enough.
2. Add them to `data/sources.yaml` and pin them (`make download`). List the ids in
   `data/splits/holdout-v3.txt` and commit that before anything is labelled. A test rejects ids already in use.
3. Freeze the rules, prompt and model to be scored in the same commit. A later change needs another holdout.

## Reference answers
1. A model that will be scored may not label, settle disagreements or suggest decisions. `scripts/score.py`
   refuses a holdout score for Claude and for the labeller named in `data/gold/VENDOR`.
2. A person decides every disagreement from the PDF, one at a time, without seeing the scored model's output.
3. A person checks at least 60 agreed fields against the PDFs, sampled by script. Publish the error count.
   Finding none in 60 still allows an error rate of about 5% (rule of three).

## Scoring
1. Run each model once, then `scripts/score.py NAME --split=holdout-v3` once. Publish whatever it says, with
   the counts and the range between documents.
2. Do not run or write an error listing for the holdout. `scripts/errors.py` has no option for it. Reading the
   misses turns it into development data: say so here, with the date, and choose new documents.
3. Twelve documents are still few. Report counts, and make no claim about a difference that one document
   could reverse.

Reference answers in `data/gold/` also appear in the app and the chat, so commit them after the score.
