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
| 2 | Gemini Flash was the default reader for new documents. **Replaced** by 9 | Measured, small | 38/43 exact limits and charges, DeepSeek 31/45 (`data/eval/`), 6 documents, rules v2, one run each. Five of the seven fields between them come from one Vhi plan: without it, 23/27 against 21/27 | That Gemini is better at all: one document carries the lead. Nor that it holds under rules v3 or on a second run |
| 3 | DeepSeek reads parsed pages, not plain text | Measured, too close to call | 31/45 against 30/45 | Any real difference: one field, one run |
| 4 | Rules v3 for new plans | Unproven | v3 closes gaps found in v2 disputes (`LABELLING.md` §12) | That v3 gives more accurate plans: it has no score |
| 5 | Every quote must be on its cited page before a plan is saved | Observed | Rejected a misquoting plan (Novobanco Açores) | It cannot catch a real quote read wrongly: it missed six wrong plans in the run of 2026-12-25 |
| 6 | Six DeepSeek plans were held back and five published. **Replaced** by 9 and 12 | Observed | Compared with the PDFs by Claude, not by a person | That the five had no error left |
| 7 | Table rows read by pdfplumber are given to DeepSeek | Measured, **rejected** | Trial 1: 3 of 12 known mistakes avoided, 9 of 12 with DeepSeek's own parsing | Why the rows did worse |
| 8 | One reading by DeepSeek is not enough to publish a plan | Measured, 3 documents | Trial 1, unchanged settings: the €125 excess was wrong in 1 run of 3, AXA's charges in 2 of 3 | How often this happens on other documents or with Gemini, which was not repeated |
| 9 | Claude and DeepSeek both read each document, and only figures they agree on are shown | Measured, 20 documents | Trial 3: 133 of 138 agreed figures right (96%), DeepSeek alone 137 of 201 (68%) | New insurers, rules v3, and Claude Opus 5.6: the readings scored were made by the Opus version Claude Code used on 15-17 December |
| 10 | The same with Gemini and DeepSeek | **Dropped** | Trial 2: Gemini's free daily limit ran out after 14 of 20 documents | Whether it is accurate: not scored |
| 11 | Nothing new may depend on Gemini | Observed | Its daily limit stopped two runs on 2026-12-25 | |
| 12 | A document can be kept out of the app by hand (`hold`), with the reason. **Replaced** by 35 to 37 | Observed | Both models misread the same AXA paragraph in 2 of 19 documents, so agreement would have published it | That no other shared mistake is left: these were found because the mistake was already known |
| 13 | A held or rejected document is left out whole, not shown in part. **Replaced** by 35 to 37 | Unproven | A plan with its charges removed could look like a plan without charges | That readers would be misled |
| 14 | "differs" is in the published files but not in `schema.py` | Unproven | The schema says what a document can state; this is about our readings | |
| 15 | The public baseline uses official sources only: laws, health services, regulators and the European Commission's 2026 country guides | Observed | Portugal's ACSS fee list (February 2025) still shows consultation fees that Decreto-Lei 37/2022 ended, so even an official page can be out of date and is left out when a newer one contradicts it | That every source is current: the Estatuto do SNS is the 2022 text, without later changes |
| 16 | The baseline is for one person: a standard adult with no exemption | Unproven | Entitlement depends on income, age and illness, and one answer per area cannot show all of them | That most readers are like this person |
| 17 | The baseline is read like the plans: Claude and DeepSeek apart, only agreed answers shown | Measured, weak | 81 of 81 agreed answers matched the key, DeepSeek alone 82 of 90 (`data/eval/baseline.md`) | That a person would agree: the key was written by Claude, one of the two readers |
| 18 | DeepSeek reads the baseline sources as plain text | Measured, too close to call | 3 above: parsed pages gave 31/45 against 30/45, and most sources are web pages with no PDF to parse | |
| 19 | A gap is an area the plan excludes and the public system does not fully cover | Unproven | It is the case where a person may have no cover from either side. An area the plan leaves out but the public system covers is not flagged | That readers understand it this way |
| 20 | The public site has no chat | Observed | `/chat` spends the owner's model credit and its limits are counted in memory, which the README already calls not enough for the public | |
| 21 | GitHub Pages, deployed from `main` by a workflow that runs the frontend tests first | Unproven | The app reads its data at build time and needs no server; no new account or key | |
| 22 | Interface in European Portuguese by default, English one tap away, texts side by side in the code (`frontend/src/i18n.ts`) instead of a translation library | Unproven | The goal is people in Portugal; two languages do not need a library. Claude wrote the Portuguese and no native reader has checked it | |
| 23 | Quotes are never translated and carry their language, for screen readers | Unproven | A translated quote could no longer be found in the document | |
| 24 | "Report a mistake" opens a GitHub issue | Unproven | No server or account of ours is needed. The cost: the reader needs a GitHub account and the report is public, and both are said on the page | |
| 25 | Only files on insurers' own sites, and only where `robots.txt` allows it; a site that refuses or does not answer is left alone | Unproven | The owner's rule. It cost ASISA Essencial and Plus, Macif and Intériale (refused), and Real Vida and Lusitania (only on banks' and brokers' sites) | |
| 26 | Test set: 4 documents, each with its whole family of look-alikes kept out of the app. **Replaced** by 35 | Unproven | Counts were lowered after the download and before the draw, or no new Portuguese insurer could be shown (`docs/holdout-v3.md`) | |
| 27 | The draw stands although it hid Multicare, the largest health insurer in Portugal, and Victoria. **Replaced** by 35 | Unproven | Drawing again until the result is convenient would make it no test at all. **The owner can reverse this:** giving up `pt_multicare_dental` as a test document frees four plans (Multicare 1/2/3, 60+, Proteção Padrão, ok! saúde) | |
| 28 | France and Italy are added to the schema's countries, but the prompt text keeps its old list of three | Observed | The prompt hash is the same before and after (`61963c26`), so the published readings stay comparable. No reader fills in the country | |
| 29 | French and Italian plans use the same method, and the app says it was never tested on them | Unproven | All documents with known answers are Portuguese, Spanish or Irish | That the 96% holds in French or Italian |
| 30 | `fr_harmonie_idf` is left out. **Replaced** by 35 to 37 | Observed | It states its cover as a share of the state tariff: 76 mentions in 3 pages, and the schema cannot hold that. Proposal: `docs/proposals/state-tariff.md` | |
| 31 | `it_ca_persona_salute` is left out. **Replaced** by 35 | Unproven | 86 pages of full conditions. The method was tested on summaries of a few pages | That it would have been read badly |
| 32 | A document over 20 pages goes to DeepSeek as text, without the page files | Observed | DeepSeek refuses more than 20 files in a request. On the six test documents, text alone scored 30 of 45 exact figures and text with pages 31 of 45 | How either does on a long document: the tests were short ones |
| 33 | France's and Italy's public data have no answer key and no score | Unproven | See "France and Italy" below. The two readers agreed on 23 of 30 answers in each. One agreed Italian answer was held back because its quote does not support it (`data/baseline/rejected.yaml`) | How often the agreed answers are right |
| 34 | The check sheet draws from the automatic plans and the public data only, one value per document in turn, half of the plan values being figures | Unproven | 41 of the 58 have an answer from the owner, all "right". On documents with known answers the figures were wrong more often than the "covered" answers (README). So its result is not the error rate of all values | |
| 35 | **Owner's decision, 2026-12-25: no plan is hidden from the app. Every plan is shown and flagged.** It replaces rows 26, 27, 30 and 31, and the `hold` that kept the two AXA plans and Millennium out | Owner's decision | Written before any model read the released documents. The new test documents are given up in every country, so a future score needs newly chosen ones (`docs/holdout-v3.md`) | |
| 36 | **Owner's decision, same day: a flag does not make a wrong value acceptable.** A value known to be wrong, that the models disagree on, whose quote cannot be checked, or that the schema cannot hold is shown as "não confirmado" with a link to the PDF. It is left out of the comparison's conclusions and the public healthcare flags. A plan can be listed with only its name, flag and link | Owner's decision | | |
| 37 | How row 36 is applied: a script marks a value "not confirmed" when the two readings differ or when its quote is not in the PDF's text. `unconfirmed` in `data/automatic.yaml` does it by hand for a kind of value: charges in the two AXA plans and Previsora, and limits and charges in Acunsa (a known shared mistake: amounts for reimbursement recorded for all care), limits, charges and waiting periods in Millennium (the text lacks the amounts), limits and charges in Harmonie Mutuelle (state tariff) | Unproven | Before this, one uncheckable quote kept the whole document out. Now a reading whose quotes still fail after one correction is kept, and the values resting on them are not shown | That no other shared mistake is left. These were found by looking for a mistake already known. Previsora had been live with it for some hours |
| 38 | "Old document" means the PDF file was last changed more than two years ago (`data/document_dates.json`). A file without a date is flagged as undated | Unproven | These contracts are usually yearly, so two years is a guess at "probably replaced". The date is the file's own: one saved again later looks newer than it is | |
| 39 | Plans nobody could read are listed by name, reason and link (`data/listed.json`): sites that refuse downloads, dead links, one document found only on another company's site | Owner's decision (row 35) | Documents found in the searches of 24 and 25 December. For a dead link the app opens the insurer's site instead | That the list is complete: Lusitania, Macif and Intériale are missing because no link of theirs was recorded, and Level Health because Ireland gets nothing new |
| 40 | In a comparison an area counts as different only if a confirmed value differs, and as the same only if every value is confirmed. The rest is counted as "cannot compare". An unconfirmed plan or public value gives no flag at all | Owner's decision (row 36) | | |
| 41 | A table of cover may now also be French, not only Irish (`backend/app/schema.py`) | Observed | Harmonie Mutuelle's document is one. The prompt text is unchanged, so its hash is too | |
| 42 | Eight Multicare and Victoria values are added to the check sheet, after the 50 there, which are unchanged. Drawn by the same script: half figures, one plan at a time | Owner's decision | | |
| 43 | On the Portuguese automatic plans, "excluded" is shown only when the exclusion holds for the whole plan and its quotes show that by themselves. Otherwise the area is not confirmed. A test asks for a quote chosen for each one | Owner's decision, 2026-12-25 | All 16 read in the full PDFs (section "Showing every plan"): 9 did not hold for the whole plan | The reading rules are unchanged, so new readings can repeat the mistake; the test stops one from being shown |
| 44 | The same rule for the Spanish and Italian automatic plans | Owner's decision, 2026-12-25 | All 14 read in the full PDFs: 4 did not hold | |
| 45 | A quote in the public data can be replaced by a better one from a source the readers did not see (`data/baseline/evidence.yaml`); the answer never changes. Used once: SNS mental health | Owner's decision, 2026-12-27 | The old quote was about joining up physical and mental care. Article 3 of Decreto-Lei n.º 113/2021 says SNS institutions provide mental health care; Lei n.º 35/2023 changed only its article 7 | The new quote was chosen knowing the answer, by Claude alone |
| 46 | `pt_medis_light` shows only Médis Light. Dentist and online doctor are not confirmed there | Owner's decision, 2026-12-27 | The PDF covers two products. [Médis's proposal form](https://www.medis.pt/media/7580/proposta-light-e-dental-medis.pdf) (April 2025) sells them apart or together: Light has no dentist, and its online GP is "Ilimitado", with "2 por anuidade" for Dental only | The form is not one of our read documents, so its values are not shown. The business version (`pt_ageas_medis_light_dental_empresas`) mixes the two in the same way, but it is a reference answer and stays as it is |
| 47 | The owner is not asked to check values any more. Models check them, and the docs say so | Owner's decision, 2026-12-27 | The owner trusts models over people for checking text | How often two models share a mistake on new documents |
| 48 | Every document is compared daily with the version we read, by its words and not its bytes (`scripts/watch.py`, in the Pages workflow). Nothing is committed; the site is built with the result | Owner's decision; the comparison is observed | On 2026-12-27, 3 of 74 files had changed bytes and none had changed words (Laya saves its files again) | A new `pypdf` could read the same file differently, but only files whose bytes changed are compared by words |
| 49 | An old date does not mean an old version. The newest edition found is used: `pt_novobanco_saude_plus` moved from October 2021 to April 2025 and was read again by both models | Observed | Of the Portuguese files, newer addresses were found for Médis Light, Multicare 60+ and Multicare Dental: same words. Only novobanco's was a new edition | That insurers without a readable page have nothing newer |
| 50 | The Ageas business entry keeps its values and says that two of them belong to Médis Dental (`flag` in `data/caveats.json`) | Owner's decision, 2026-12-27 | It is a reference answer, so its file stays as it was scored | |
| 51 | GitHub only warns that a document changed. It is read again on the owner's computer (`make reread`), by DeepSeek and by Claude Code on the owner's monthly plan | Owner's decision, 2026-12-27 | No Claude API is used, and no key leaves the computer | A changed document shows its old values, with a warning, until then |
| 52 | **Claude settles what the two models left unconfirmed in the Portuguese plans**, from the PDF, seeing both readings (`data/settled.yaml`). This amends row 36. The app marks each settled value, and what stays unconfirmed says why | Owner's decision, 2026-12-28 | 118 unconfirmed benefit values became 10, and 14 plan-wide facts became 4. Claude's own reading was kept in 91 of the 101 settled values and DeepSeek's in 8; the other 2 are neither. Similar wording was decided as in the reference answers | **Not measured, and not neutral**: Claude was one of the two readers, so it judged its own answers. Spain, France and Italy are not done; Ireland stays as it is |
| 53 | Where the PDF's text is garbled, Claude reads the quote on a picture of the page (`seen`), and the plan says so | 27 quotes in 5 Multicare and Millennium documents | The words can be read on the page, only not by software | No program can check them |
| 54 | Decisions hold only for the PDF they were made from (its SHA-256) | A document read again could otherwise keep the answers of its old edition | Tested in `backend/tests/test_pair.py` | |
| 55 | Glasses in Multicare 60+ are "not covered", although both models said "covered" | The member pays the whole price (p. 7), and the same clause is "not covered" in Multicare 1\|2\|3 | Two plans of one insurer must compare fairly | ok! saúde still shows its optional discount networks as an add-on where the member pays 100% |
| 56 | "Documento antigo" became "documento de 2020, ainda publicado pela seguradora". Old documents stay while the insurer publishes them | Owner's request, 2026-12-28 | All were still at the insurers' links on 2026-12-27, and searches found no newer edition | "Still published" shows only when the daily check found the same document. The year is the file's date, which can differ from the edition's |
| 57 | **The same for Spain, France and Italy** (row 52) | Owner's decision, 2026-12-29 | 162 unconfirmed benefit values became 14, and 7 plan-wide facts became 1. Of 158 settled values, 105 are Claude's reading, 15 DeepSeek's and 38 neither. The 14 open ones say why; 10 are Harmonie's shares of the state tariff, now explained in words | **Not measured, and not neutral**, as in row 52. No French or Italian document has a reference answer, so there this is weaker still |
| 58 | Plans with a network and reimbursement show the network's values, and a flag says so (`network`, in place of `known_wrong`) | The 80% and 90% in AXA, Previsora, Cigna and Acunsa are the reimbursement; AXA says "sin copagos" of the product | The format holds one value per benefit, and the network comes first in these documents | What a member pays outside the network is only in the PDF. Portuguese plans with both routes do not have the flag |
| 59 | Four values both models agreed on are corrected: the hospital and emergency limits of MGC, the annual limit of AXA Óptima Plus, and care abroad in MMJ | MGC's 42.000 € and 12.000 € are only for care its own providers could not give (p. 2); AXA's is "reembolso de gastos" (p. 1); MMJ says how care abroad is paid (p. 2) | Found by comparing the same wording across plans | Agreement is not proof. Other agreed values were not looked at again |
| 60 | The page opens on one example, warnings are quieter and insurers show the name people know (`frontend/src/brand.ts`). Every warning stays | Owner's request, 2026-12-29. On screenshots the first plan was a little-known one with 3 of 15 areas, "Decidido pelo Claude" was on most rows, and legal names ran to two lines | A mark `C` beside each settled value, explained once above the table, now says exactly which value it is about. The long text of each flag opens on a click; its short text is always visible. The legal name stays on the plan's page and in the search | A reader who does not open the flags sees only the short text. Irish names are unchanged |
| 61 | The example is the hospital limit of the Médis plan `pt_medis_pme`, in the page and in the link preview (`frontend/public/og.png`) | A reference answer, not an automatic reading, and its quote holds the same figure (p. 1) | One known brand, one figure, one sentence. It says "para empresas" because the insurer's file is named `ipid-medis-pme`; the text itself does not say it | The image is a fixed picture: make it again if that document changes. It is an example, not a recommendation |
| 62 | A plan's flags show on its own page and in the comparison, not in the list (changes row 60) | Owner's decision, 2026-12-29: in the list they made the whole site look untrusted | They are read where the values are. Plans nobody could read keep their reason in the list, because they have no page of their own | Someone who only looks at the list does not see that a plan was read automatically or is old, unless they open "Posso confiar nestes dados?" |
| 63 | A page per benefit lists every Portuguese plan we have read, grouped by what its document says (`#/need/dental`) | Owner's request, 2026-12-29. People come with a need, and before this they had to open 32 plans or compare three at a time | Groups, then alphabetical order. Nothing is sorted by amount: periods and what a limit includes differ, and a ranking would read as advice. "Not stated" says to ask the insurer | Portugal only. Most plans do not state what you pay, so that column is often empty. Not tried with real users |
| 64 | The README is one page. Everything else moved to `docs/details.md`, unchanged | Owner's request, 2026-12-29. It had 283 lines, and 20 limits came before how it works | The two results, what went wrong and what is not measured stay on the front page | Fewer readers will see the full list of limits |
| 65 | The code has the MIT licence | Owner's decision, 2026-12-29 | Without a licence nobody may reuse it | It does not cover the insurers' documents or the quotes in `data/` |
| 66 | Each plan's page lists what to ask the insurer: the charges, waiting periods, limits and benefits its document leaves out | Owner's request, 2026-12-29. Only 3 of the 26 Portuguese plans that cover a hospital stay say what you pay | The gap is in the documents, so no reading can fill it. The questions come from the plan's data by fixed rules (`frontend/src/questions.ts`), not from a model | Not on Irish plans, which stay as they are. Not tried with real users or insurers |
| 67 | The site says how often a value marked `C` was right in a test: 52 of 63 (83%) | Measured, "Values settled by Claude" below | The rule was committed before the test. This replaces "Not measured" in rows 52 and 57 | 14 of 19 for Portugal and Spain, with answers that favour Claude. Nothing for France and Italy |
| 68 | Documents are still read whole, without retrieval (RAG) | Measured, "Trial 4" below. Limits, charges and waiting periods right: whole 73%, pieces by section 70%, fixed-size pieces 71% | No difference shown, so the arm with the fewest parts stays: no index, no cutting, no ranking | One run, short documents. It does not show that whole is better, and says nothing about long contracts |
| 69 | `pgvector` is removed; the database is plain Postgres 17 | Owner's decision, 2026-12-31. No code used it, and Trial 4 gave no reason to start | An unused part has to be explained and kept up to date | A database made before this still lists the extension. No tables use it |
| 70 | Five Irish Life plans were read again from their January 2027 editions. The three that are reference answers (4D Health 5, First Cover, Business Plan Extra) keep their values and the "changed" warning. One old trial reading of Optimise Silver is excused by name in the quote check | Owner's decision, 2026-12-31 (reading again); observed (the rest) | No benefit figure both models agreed on was replaced by another. New in Optimise Silver: a €1 excess on tests and maternity, which the July edition also had and the old reading missed. The excused quote was right for the July edition: the sentence moved from page 2 to page 3 | Where the models now differ on rows whose words did not change, the difference is theirs, not the insurer's. Ireland is not settled by Claude, so those show as "not confirmed" |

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

**Outcome, 2026-12-25: abandoned, not scored.** Gemini reached its daily limit after 14 documents. That limit had
stopped work before, and the trial should not have been built on it. DeepSeek read all 20. No score of these
readings was looked at before the rule for Trial 3 was set.

## Trial 3: only what Claude and DeepSeek agree on

Script: `scripts/consensus.py deepseek-files-eval claude --split=dev --witness=gemini-flash-eval`.
Result: `data/eval/consensus-deepseek-files-eval-claude-dev.md`.

**A flaw in the record.** This rule was written before scoring, but the edit that should have saved it here failed,
so it reached this file only after the score was known. Conditions 1 to 3 are the ones Trial 2 used, already
committed in `verdict()` in the script. Condition 4 has no earlier record: treat it as described afterwards.

**Question.** If the app showed only figures that Claude and DeepSeek both give, would it show fewer wrong ones than
DeepSeek alone, without hiding too many?

**Data.** The 20 development documents, rules v2, one reading each. Claude's are the blind ones in
`data/labels/claude`, made before the reference answers. DeepSeek's are new.

**The weak point.** Claude's readings are one of the two the reference answers were made from, and most disputes went
its way. So the answers favour Claude. Two things limit this: DeepSeek had no part in them, and Gemini's saved
readings of 13 of these documents, which had no part either, are used as a witness.

**Pass rule.** 1 to 3 must also hold when any one document is left out:
1. At least 90% of agreed figures are right.
2. Agreement shows at most half as many wrong figures as DeepSeek alone.
3. At least 60% of figures are agreed.
4. The witness gives at least 80% of the agreed figures too.

**Result, 2026-12-25: passed.**
1. 133 of 138 agreed figures right (96%).
2. 5 wrong figures against DeepSeek's 64.
3. 138 of 201 agreed (69%).
4. The witness gave the same figure for 84 of 92 (91%).

One of the five wrong ones is a mistake in the reference answers, already listed in `data/caveats.json`.
Where the two differed, the witness sided with Claude on 38, DeepSeek on 8 and neither on 3. So Claude reads better
than DeepSeek here, on evidence that does not come from Claude's own answers.

**Against it.** On the six test documents the same pair got 36 of 40 agreed figures right: exactly 90%, and less if any
of five documents is left out. All four misses are in one Vhi plan. The pair can share a mistake and nobody would see it.

**Adopted.** Both read every plan outside `data/gold`. Claude's reading is the base, and a figure the two differ on is
shown as "readings differ" instead of a value.

## Trial 4: whole document or retrieved pieces (RAG)

Written 2026-12-31, before any of these documents was read this way. Scripts: `scripts/trial_rag.py`, `scripts/rag_embed.py`. Result:
`data/eval/rag-trial.md`.

**Question.** The models here read whole documents. That was chosen from their size (60 of 75 have 4 pages or fewer) and never
tested. Would a model answer better from retrieved pieces?

**Arms.** The same 300 questions in each: 15 benefits in the 20 development documents. Same model, rules (v2) and settings, and the same
note saying which plan to read. Only the text differs:
- `whole`: all of the document's text.
- `simple`: pieces of 1,000 characters with 200 of overlap, a common default, and the best 4.
- `sections`: pieces cut at headings, found by font size, bold text and wording, each with its headings in front. Up to the same 4,000 characters.

Pieces are ranked by Qwen3-Embedding-4B on this computer, with each benefit's names in three languages as the question.

**Measures.** Main one: limits, charges and waiting periods right, where the known answer or any arm has one. Also: whether the
benefit is covered, what was invented or missed, and whether the text shown held the quotes of the known answer (needs no model).

**Rule.** One arm is better than another only if it gets at least 5 points more figures right **and** luck alone would do that less than 1
time in 20 (exact McNemar test). Otherwise the result is "no difference shown".
- If a retrieval arm is better than `whole`, it is tried in the real reading next.
- If not, documents are still read whole.

**Limits.** One run per question. The known answers came from models that read whole documents, which may favour `whole`. These documents
are short, so four pieces are about half of one: this says nothing about contracts of 100 pages. One question per benefit is easier on
retrieval than the real reading, which asks for all 15 at once. A low thinking setting is used to keep the cost down, so the scores do not
compare with others here.

**Cost.** Off-peak only. The script stops at $1.60, counted without the discount for repeated text.

**Result, 2026-12-31: no difference shown.** All 900 questions were answered (`data/eval/rag-trial.md`). Of 216 figures, `whole` got 157
right, `simple` 153 and `sections` 151. The gaps are 2 and 3 points, and luck explains them easily (p = 0.67 and 0.46). By the rule,
documents are still read whole.

**Seen afterwards, not part of the rule:**
- Cutting at headings did help the search: the quotes behind the known answers were in the text shown 97% of the time, against 89% for
  fixed-size pieces. It did not lead to more figures right.
- Fixed-size pieces said "not stated" 13 times where the document says something. `whole` did 3 times and `sections` 2.
- Pieces halved the document text sent (about 3,900 characters a question, against 7,600), but the rules sent with each question are
  longer than either, so the saving is small.

**Cost.** At most $1.14 for the run and $0.07 for a first try on one plan outside the test, `pt_medis_individual`. After that try, and
before the run, the cap was raised from $0.90 to $1.60.

## Values settled by Claude: how often are they right?

Written 2026-12-29, before any of these decisions were made.

**Question.** Claude decided most values the two models differed on (rows 52 and 57). How often is such a decision right?

**Data.** The same 20 development documents, rules v2: 78 points the two readings differ on. The 6 test documents are not
used. The answers and all past scores stay as they are.

**How.** A fresh Claude, with none of this project's history, gets both readings by name, the rules and the documents, but not the
answers. It settles each point as rows 52 and 57 did: one reading, a value neither has, or "open". `scripts/settled_eval.py` scores it.

**The weak points.** The answers were themselves made from Claude's readings, and most disputes went its way, so the score favours
Claude. For the same reason the score is shown next to what simply keeping Claude's first reading would give. Only a few of the points
are from Portugal and Spain, where the settled values are. France and Italy have no answers.

**Rule,** on the figures it settles, all 20 documents:
1. 90% right or more: as good as agreement. The site keeps the mark `C`.
2. From 68% (DeepSeek alone) to 90%: the values stay, and the site gives the score where it explains `C`.
3. Below 68%: settled figures go back to "not confirmed".
The result is published whichever it is.

**Result, 2026-12-29: 52 of 63 figures right (83%).** Point 2 of the rule applies: the values stay and the site gives the score. The reader's log
shows it opened nothing but the documents, the rules and the two readings. `data/eval/settled-dev.md`:
- Portugal and Spain: 14 of 19 (74%). Ireland, which has no settled values on the site: 38 of 44 (86%).
- Whether the benefit is covered at all: 7 of 12.
- **Going back to the PDF did not beat keeping Claude's first reading,** which was right on 55. The answers favour that reading, so this
  does not prove the step is useless, but nothing here shows that it helps.
- It took DeepSeek's side on 15 of the 78 points. DeepSeek's reading was right on 4 of the 63 figures.

**Against it.** One run, few points, and many decided by the same rule: a cap on a block of benefits is not an area's limit. That rule
was written after these documents were first read, which makes the score kinder. The site's own values use rules v3, which has no score.

## First use of the adopted method

2026-12-25, the 19 documents in `data/automatic.yaml`, rules v3. Claude's readings are new and blind, made with Claude
Opus 5.6 through the `labeller` agent. `make pair` prints the current counts.

- **Result:** 16 published with 57 points marked as differing, 3 held, 0 rejected in the end.
- **Left out:** the two AXA plans (12 above), Millennium (its amounts are visible in the PDF but missing from its text, so
  no quote can be checked).
- **Rerun:** DeepSeek misquoted Novobanco Saúde Plus twice and passed on the one extra run Trial 2 allows.
- **Cost:** at most $0.15 for DeepSeek on the last eight documents; the other eleven were read earlier.
- **Known earlier mistakes.** DeepSeek's €125 excess on MyPlan Family's diagnostics, therapies and mental health, and its
  "50% x 4" on Optimise Silver's Digital Doctor now show as "readings differ". So does MGC's 10-month GP wait, which
  the document gives for childbirth. AXA's charges did not: both models make that mistake.
- **Corrections asked of Claude.** Two of its readings failed the automatic checks and were sent back with the error, as
  DeepSeek's are: 11 quotes in AXA VIP, spelled correctly where the PDF's text has lost letters, and one MGC quote
  over 25 words. No value or status was to change.
- **Agreed figures read against the PDF text by Claude:** the doubtful ones only, not all. No person has checked any.
- **Chat:** its prompt changed to explain "differ", so its test was run again: 19 of 19, one run (`data/eval/`).

## Showing every plan

2026-12-25, after the owner's decision (rows 35 and 36). Both models read the 11 released documents, Harmonie Mutuelle
and the 86-page Italian one. Claude's readers also read Millennium, which had only one reading.

- **Result:** 48 automatic plans published, 260 points marked as differing, none held back. 10 more are a name and a link.
- **Uncheckable quotes:** part of the text of the Multicare and Millennium files is garbled or missing. DeepSeek's reading of
  60+ failed for that reason after its correction and was kept under row 37.
- **More of the AXA mistake.** Looking for percentages in plans with both a network and reimbursement found it in Acunsa,
  new, and in Previsora, live since the afternoon. That makes 4 of 48 plans. MútuaTerrassa shows the same wording and is right.
  A test now looks for that wording; it would not have caught Acunsa.
- **Two instructions taken back.** Claude's readers of Multicare Dental and Millennium were first asked to turn values with
  uncheckable quotes into "not stated". That would have claimed the documents are silent, so they were asked to restore
  their first version, and the script marks those values instead.
- **Harmonie:** DeepSeek's reply was refused by the rule in row 41 and accepted unchanged once the rule was fixed.
- **Checked by Claude, not by a person:** the doubtful agreed values of the new Portuguese and Spanish plans, not all of them.
- **Chat:** its prompt and tools changed (unconfirmed values, name-only plans), and its test was not run again. The 19 of 19
  in `data/eval/` is from before.

**The 16 Portuguese exclusions, read by Claude in the full PDFs (row 43).** The models' readings are unchanged; the
corrections are in `data/automatic.yaml`.

| Plan | Area | What the document says | Now |
|---|---|---|---|
| Aegon Santander CUF | maternity | Excluded in the hospital covers only (p. 20, 21); p. 9 gives it a waiting period | Not confirmed |
| Multicare 1\|2\|3 | emergency | Excluded in "5. Consultas" only (p. 6) | Not confirmed |
| Multicare 1\|2\|3 | maternity | Some options include it (p. 2, 14) | Not confirmed |
| Multicare 1\|2\|3 | mental health | Some options include it; the one read has up to 6 psychiatry visits (p. 2, 3) | Not confirmed |
| Multicare 60+ | mental health | A general exclusion, but up to 6 psychiatry visits are paid (p. 2, 3) | Not confirmed |
| Multicare Proteção Padrão | dentist, glasses | Excluded in single covers (p. 4, 5, 6), not in the general list | Not confirmed (2) |
| ok! saúde | maternity | Excluded in the hospital cover only (p. 14) | Not confirmed |
| Victoria Executive | mental health | Only chronic psychiatric illness is excluded | Not confirmed |
| Multicare 1\|2\|3, Proteção Padrão | medicines | Excluded for the whole plan (p. 14, p. 9), but the text there is garbled, so no quote can show it | Not confirmed (2) |
| Aegon Santander CUF | mental health, medicines | Excluded for the whole plan | Kept, better quotes (2) |
| ok! saúde | mental health, medicines | Excluded for the whole plan | Kept, better quotes (2) |
| Allianz 55 Mais | mental health | Excluded for the whole plan, unless psychiatry visits are agreed | Kept, better quote |

**The 14 Spanish and Italian exclusions (row 44).** 10 stay, with better quotes: medicines in Acunsa, IMQ and MútuaTerrassa,
hospital and day surgery in IMQ, glasses in Alter Mutua, MGC, Nobis and Crédit Agricole, and mental health in Nobis.
4 are now not confirmed. After this there is no gap, and 88 areas say "Check" and 139 are left out (141 after row 46).

| Plan | Area | What the document says |
|---|---|---|
| Alter Mutua, MGC | medicines | Excluded outside hospital, but the plan pays for some medicines with chemotherapy (p. 1) |
| IMQ Vital +60 | glasses | Excludes correcting short sight and the like; glasses are not named |
| Crédit Agricole | mental health | Mental illness is excluded, but optional packages give sessions with a psychologist (p. 54, 57) |

## Public baseline

Written 2026-12-25, before any model read the sources. Script: `scripts/baseline.py`. Rules given to both readers:
`docs/baseline-rules.md`. Sources: `data/baseline/sources.yaml`.

**Question.** Are the answers Claude and DeepSeek agree on right often enough to replace the placeholder baseline?

**Method.** For each country both get the same prompt: the rules and the text of every source. Each gives a status and a
charge for 15 areas, 30 answers a country, with quotes. A script rejects any quote that is not in the text. DeepSeek and
Claude each get one correction. Claude's reader sees only the prompt file.

**Check.** Claude, in the main session, then checks every answer from both readings against the sources, including the ones
they agree on, and writes the right one to `data/baseline/answers.json`. The script counts from that file.

**Pass rule, for each country:**
1. At least 90% of agreed answers are right.
2. At least 60% of the 30 answers are agreed.
3. Agreement shows no more wrong answers than DeepSeek alone.

A country that fails is not shown, and its plans get no flags. In a country that passes, an agreed answer found wrong is
shown as "not settled". It is never replaced by the corrected one, so everything shown was read the same by both.

**Limits.** The checker is Claude, the same vendor as one reader, and wrote the rules after seeing the sources. No person has
checked anything. The score says the answers match these sources, not that the sources are complete.

**Result, 2026-12-25: passed for all three countries** (`data/eval/baseline.md`). Agreed and right: Portugal 27 of 27, Spain
29 of 29, Ireland 25 of 25. DeepSeek alone was wrong 2, 1 and 5 times, and agreement removed all 8. The other nine
answers show as "not settled": the eight above and one where Claude's reader differed from the key.

**Why this is weaker than it looks.** The key was written from the sources and committed before either reading was opened
(commit 2588125), but by Claude, who also wrote the rules and is one of the readers. Claude alone matched it 89 times in 90,
which says more about one model agreeing with itself than about accuracy. The useful part is that DeepSeek, from another
company, gave the same answer 82 times in 90.

**Departures from the plan.**
- Ireland's first DeepSeek reading was rejected, also after its correction: right quotes, wrong page. It got one fresh run,
  as Trial 2 allows, which this plan had not said. The first run's answers were not looked at.
- Claude's readers for Spain and Ireland got a prompt with one more word ("and nothing else" for "nothing else") because a
  download failed halfway. The rules and source text were the same. `fetch` now writes only when every download worked.

**Known limits of the content.**
- Portugal's "free" rests on the 2019 Lei de Bases, which says fees "must" be waived with an SNS referral, and on the
  regulator listing only emergency care as charged. No source lists each service as free.
- Spain's cost is "not stated" for most care: these sources list what is covered, and do not say in words that it is free.
- Ireland has no source here that names cancer care, day surgery, physiotherapy or remote consultations.
- Cost: about $0.08 for DeepSeek, five replies.

**What the flags show.** On the 42 plans of 2026-12-25: no gap, 82 checks. The plans state only 16 exclusions. The public
system covers 13 of those, and the other three are optical in Spain, where the readings differ. Most checks are areas a
plan's document does not mention. The rule was fixed before this count and was not loosened to produce gaps.
With 16 more plans and two more countries, the same day: 58 plans, still no gap, 128 checks (64 of them in Portugal).
After rows 35 to 40, the same day: 74 plans, 2 gaps, 88 checks (55 in Portugal), and 126 of 1,110 areas left
out because a value is not confirmed. The two gaps were dentist and glasses in Multicare Proteção Padrão.
After row 43 there is no gap: 88 checks, and 137 areas left out. Claude had called those two gaps right, but the document
excludes dentist and glasses in single covers, not for the whole plan.

### France and Italy

Written 2026-12-25, before DeepSeek's readings arrived and before either reading was opened.

- Same prompt, rules and readers. **There is no answer key**, so rules 1 and 3 above cannot be measured, and no score is
  published for these two countries. Rule 2 (at least 60% agreed) still decides whether a country is shown.
- Instead, Claude reads each agreed answer next to its quotes. One whose quotes do not support it is shown as "not
  settled", never corrected. This is weaker than the key: it is done with the answers in view.
- The app says that these two countries were not scored.
- Sources: official only. The Italian ministry's pages have no text without a browser, and regioni.it forbids automated
  downloads. The Commission's French-language guide was refused for too many requests, so the English edition is used.
