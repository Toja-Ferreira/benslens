# Decisions, and the evidence for each

Every choice of method goes here: what was chosen, what it was compared with, the evidence, and what is still
unproven. A comparison has its question and pass rule committed **before** it runs. A choice with no evidence is
listed as unproven, not left out.

Strength of evidence:
- **Measured**: a comparison in this repo, with counts.
- **Observed**: seen in particular documents, not measured against an alternative.
- **Unproven**: a judgement. It should be tested or dropped.

## Register

| # | Choice | Strength | Evidence | Not proven |
|---|---|---|---|---|
| 1 | Two blind labellers from different vendors made the reference answers, a person settled the disputes | Observed | 39 sampled agreed fields all correct (`data/labels/compare-local/agreement.md`); six wrong limits found later (`data/caveats.json`) | That one labeller, or another pair, would have been worse |
| 2 | Gemini Flash is the default reader for new documents | Measured, small | 38/43 exact limits and charges, DeepSeek 31/45 (`data/eval/`), 6 documents, rules v2, one run each | That it holds under rules v3, on new insurers, or on a second run |
| 3 | DeepSeek reads parsed pages, not plain text | Measured, too close to call | 31/45 against 30/45 | Any real difference: one field, one run |
| 4 | Rules v3 for new plans | Unproven | v3 closes gaps found in v2 disputes (`LABELLING.md` §12) | That v3 gives more accurate plans: it has no score |
| 5 | Every quote must be on its cited page before a plan is saved | Observed | Rejected a misquoting plan (Novobanco Açores) | It cannot catch a real quote read wrongly: it missed six wrong plans in the run of 2026-12-25 |
| 6 | Six DeepSeek plans were held back and five published | Observed | Compared with the PDFs by Claude, not by a person | That the five have no error left |
| 7 | Table rows read by pdfplumber are given to DeepSeek | Under test | Trial 1 below | |
| 8 | pdfplumber as the table reader | Observed | Gave usable rows on all 8 Irish development documents and 2 withheld ones; free, MIT, no upload | That another extractor would not do better: none was compared |
| 9 | Claude labels and DeepSeek reviews | Unproven, not adopted | None. It was proposed as the best option without a measurement | Everything. Claude helped write the reference answers, so they cannot score it |

## Trial 1: table rows read without a model

Written 2026-12-25, before the first run. Script: `scripts/trial_tables.py`. Result: `data/eval/tables-trial.md`.

**Question.** DeepSeek put values on the wrong benefit in two Irish plans. Does giving it the rows of each ruled
table, read by pdfplumber, prevent that better than its own PDF parsing (`--files`)?

**Arms.** `files`: plain text plus DeepSeek's parsing, as used until now. `tables`: plain text plus table rows.
Same model, rules, settings and one correction in both. The arms run side by side, because a mistake that goes
away on a rerun may only have been bad luck.

**Stage 1: the known mistakes.** Three documents, three runs per arm.
- Target, 4 checks a run: Optimise Silver's Digital Doctor must not get "50% x 4"; MyPlan Family's diagnostics,
  therapies and mental health must not get the €125 excess.
- Guard, 5 checks a run: the excess must still be on the areas that do have it. Otherwise dropping every excess
  would look like success.
- Prose, 6 checks a run: AXA VIP, whose mistake is in a paragraph. Tables should make no difference here. If they
  do, something other than table rows is at work.

**Stage 2: harm elsewhere.** The eight Irish development documents, one run per arm, against the reference
answers. They were made with rules v2 and these readings use v3, so the counts are not a score. Only the
difference between the arms is used.

**Pass rule.** Use table rows for documents with ruled tables only if all of these hold:
1. Target checks: `tables` gets at least 3 more right than `files`, out of 12.
2. Guard checks: `tables` gets no fewer right than `files`.
3. No more documents rejected than with `files`.
4. Stage 2, limits and charges: `tables` gets at least as many right as `files`.

If `files` itself gets 11 or 12 target checks right, the first mistakes were bad luck and the trial is
**inconclusive**. Stage 2 runs only if 1 to 3 hold after stage 1. A failed trial is reported and the option removed.

**Limits.** The three documents were picked because they failed, and the checks were written by someone who had
seen the failures. A pass is evidence for Irish tables with this model, not for other insurers or models.
**Cost.** Off-peak only, and the script stops sending at $1.
