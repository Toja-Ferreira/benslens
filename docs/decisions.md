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
| 2 | Gemini Flash is the default reader for new documents | Measured, small | 38/43 exact limits and charges, DeepSeek 31/45 (`data/eval/`), 6 documents, rules v2, one run each. Five of the seven fields between them come from one Vhi plan: without it, 23/27 against 21/27 | That Gemini is better at all: one document carries the lead. Nor that it holds under rules v3 or on a second run |
| 3 | DeepSeek reads parsed pages, not plain text | Measured, too close to call | 31/45 against 30/45 | Any real difference: one field, one run |
| 4 | Rules v3 for new plans | Unproven | v3 closes gaps found in v2 disputes (`LABELLING.md` §12) | That v3 gives more accurate plans: it has no score |
| 5 | Every quote must be on its cited page before a plan is saved | Observed | Rejected a misquoting plan (Novobanco Açores) | It cannot catch a real quote read wrongly: it missed six wrong plans in the run of 2026-12-25 |
| 6 | Six DeepSeek plans were held back and five published | Observed | Compared with the PDFs by Claude, not by a person | That the five have no error left |
| 7 | Table rows read by pdfplumber are given to DeepSeek | Measured, **rejected** | Trial 1: 3 of 12 known mistakes avoided, 9 of 12 with DeepSeek's own parsing | Why the rows did worse |
| 8 | One reading by DeepSeek is not enough to publish a plan | Measured, 3 documents | Trial 1, unchanged settings: the €125 excess was wrong in 1 run of 3, AXA's charges in 2 of 3 | How often this happens on other documents or with Gemini, which was not repeated |
| 9 | Claude labels and DeepSeek reviews | Unproven, not adopted | None. It was proposed as the best option without a measurement | Everything. Claude helped write the reference answers, so so they cannot score it |
| 10 | Two models from different vendors read each document, and only figures they agree on are shown | Under test | Trial 2 below | |

## Trial 1: table rows read without a model

Written 2026-12-25, before the first run. Script: `scripts/trial_tables.py` at commit ef39f27. Result: `data/eval/tables-trial.md`.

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

**Result, 2026-12-25: failed, option removed.** Target checks: `files` 9/12, `tables` 3/12. Guards: 15/15 both.
Prose: 6/18 and 0/18. Nothing was rejected in either arm. Condition 1 failed, so stage 2 was not run. Input fell
by a quarter but output, which is most of the bill, stayed the same: $0.24 against $0.23 for nine readings.
- The Digital Doctor mistake that prompted the trial did not come back in any of the six runs. It was bad luck,
  and one rerun with table rows would have looked like a fix.
- The same settings gave different answers on the same document. Every score in this repo comes from one run per
  document, so small differences between models mean little.

## Trial 2: only what two vendors agree on

Written 2026-12-25, before either model had read these documents with these settings.
Script: `scripts/consensus.py`. Result: `data/eval/consensus-gemini-flash-eval-deepseek-files-eval-dev.md`.

**Where the idea comes from.** On the six test documents, Gemini and DeepSeek agreed on 38 of 53 figures and 36 of
those were right. DeepSeek read twice agreed with itself on 42 of 54, and 33 were right. This was noticed after
looking at the data, on documents already read, so it is a guess to be tested and not a result.
It is also how the reference answers were made: two vendors, blind.

**Question.** If the app showed only figures that Gemini and DeepSeek both give, would it show fewer wrong ones
than Gemini alone, without hiding too many?

**Data.** The 20 development documents, against `data/gold`, with rules v2 for everything. Neither model helped
write those answers. Gemini reads the PDF, DeepSeek the parsed pages, one run each, same settings as in the
published scores.

**Pass rule.** All three must hold, and still hold when any one document is left out:
1. At least 90% of agreed figures are right.
2. Agreement shows at most half as many wrong figures as Gemini alone.
3. At least 60% of figures are agreed.

If it passes, both models read every new document, agreed figures are shown, and the others are marked as read
differently instead of being guessed. If it fails, that is reported and nothing changes in the app.

**Limits.** Both models can make the same mistake, and this cannot see it. The reference answers have mistakes too.
The rules were written with these documents at hand, so results may be better than on new ones, and the app uses
rules v3. A document that fails the automatic checks twice is run once more; if it fails again it is left out
and named.
**Cost.** DeepSeek about $0.03 a document off-peak. Gemini on its free daily limit, so it may take two days.
