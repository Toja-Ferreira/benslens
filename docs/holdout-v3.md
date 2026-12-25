# Holdout for rules v3

**Status: not started. No documents chosen, so there is no v3 score.**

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
