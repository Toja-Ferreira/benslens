# Experiment: validate-and-repair after single-pass extraction

**Status: not run.** The test split has since been read for error analysis, so it could no longer decide this
fairly: it would need the fresh documents in `docs/holdout-v3.md`.

Fixed before any code is written. Time cap: two days. One change, one measurement, one CV line.
Out of scope: new features, layout parsing, OCR, multi-pass architectures.

## Question
Does sending fields that fail our own checks back to the model once, with the failure reason and the
cited page text, improve extraction over plain single-pass Gemini Flash?

## Baseline
`data/eval/gemini-flash-eval-test.md` (same model, same prompt, same rules hash). The baseline already
retries the whole document once when Pydantic rejects it, so a stored label always passes the schema.
That whole-document retry stays in both arms.

## The change
1. Pass 1: extract as now. For the test split the stored `data/labels/gemini-flash-eval/` outputs are the
   pass-1 results, so both arms share the same extraction and run-to-run noise cannot decide the result.
2. Validate each item with checks the repo already has:
   - schema rules (`backend/app/schema.py`), including contradictions such as "no limit" with an amount;
   - quote check (`scripts/check_quotes.py`): the quote must appear on the cited page.
3. A **field** is one limit, cost share, waiting period or exclusion with its evidence. A field that fails
   is sent back once with the failure reason and the text of the cited page. The model returns a corrected
   field. No second retry. If its answer still fails, the original is kept and counted as not repaired.

## Rules for measuring
- Develop and debug on `data/splits/dev.txt` only. Test-split scores are not looked at while developing.
- Run the test split once, at the end, with `scripts/score.py` against the same reference answers.
- Report counts next to percentages, plus: fields that failed validation, fields repaired, repairs that
  made a field wrong where it was right before, and repairs that made it right.
- Record the extra cost: calls and tokens of the repair step, next to those of pass 1.
- Numbers in the README come from the scorer and the run log, never typed by hand.

## Decision rule (written before the test run)
Adopt the repair step only if all hold on the test split, compared with the baseline:
1. "Limits and cost shares" has at least one more correct item than the baseline.
2. Every other measure in the score table keeps its correct count or loses at most one item, and invented
   cover and invented values do not increase.
3. Repairs that made a field wrong are fewer than repairs that made one right.
4. The repair step adds at most 25% to the tokens of pass 1.

If fewer than five fields fail validation on the test split, the result is **inconclusive**: report it as
that, with the counts, and do not adopt. If it does not help, that is a valid result and is reported as is.

## Known limit, stated up front
The checks only catch evidence that cannot be found and schema contradictions. A wrong value with a
correct quote passes unnoticed, so the step can only help where a bad quote signals a bad value. The
number of failing fields on the test split is expected to be small.
