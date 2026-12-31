# Progress: a live app for people in Portugal

Goal set on 2026-12-25. One pull request per step. Budget for model calls: 5 EUR.

| Step | State | Notes |
|---|---|---|
| 1. Merge PR #6 | Done | CI was green |
| 2. Publish without the chat | Done | https://toja-ferreira.github.io/benslens/ Checked live at 375 px: no sideways scrolling, no errors |
| 3. Portugal first, PT / EN | Done | All 42 plans, three views each, opened at 375 px in Portuguese. No native reader has checked the wording |
| 4. Collect documents | Done | 34 listed, 29 downloaded (`data/collected.json`). 4 drawn as test documents, 7 look-alikes hidden with them. No text was read by a model. Missing from the app: Multicare and Victoria (drawn), Real Vida and Lusitania (not on their own sites), ASISA Essencial and Plus (`robots.txt`) |
| 5. Add the plans | Done | 16 plans: 7 for Portugal (now 22), 4 Spain, 3 France, 2 Italy. 58 in all. Harmonie Mutuelle is left out (`docs/proposals/state-tariff.md`), and one Italian document of 86 pages. Public data for France and Italy, with no score. Where the two models differ, no value is shown: nearly everything in the two Italian plans |
| 6. Check sheet for the owner | Done | `docs/check-sheet.csv`: 50 values drawn by `scripts/check_sheet.py`, 36 of them for Portugal. The owner has sent answers for 41 rows, all "right". The owner is not asked for more (row 47) |
| 7. README | Done | Live link and screenshot first, then what it does, results and limits. The site was tested again at 375 px after step 5: 58 plans, no errors |

**Later the same day: no plan is hidden** (owner's decision, `docs/decisions.md` rows 35 to 42). Steps 4 and 5 above describe
the state before it. The app now has 74 plans, 32 of them for Portugal, and 10 more by name and link. The check sheet has 58
values, still not filled in. Every plan was opened at 375 px in Portuguese, three views each, with no error.

**Exclusions checked** (row 43): the 16 areas shown as excluded on Portuguese automatic plans were read in the full PDFs.
9 were wrong as whole-plan exclusions, 2 cannot be shown by a quote, 5 stay with better quotes. Rows 5, 16, 51, 55 and 57 of
the check sheet have a note in a new last column; their values are as drawn. The 14 on Spanish and Italian plans followed (row 44): 4 were
wrong, 10 stay with better quotes. No model call was paid for.

**Two fixes on 2026-12-27** (rows 45 and 46): a better quote for SNS mental health, and the Médis Light entry no longer shows
Médis Dental's dentist and online doctor. No model call was paid for.

**Documents kept up to date** (rows 47 to 50, same day): a daily check for changed, removed and new documents, and the April 2025
edition of novobanco Saúde Plus read by both models. The owner asked for no more manual checking.

**Unconfirmed values settled on 2026-12-28** (rows 52 to 56): Claude went back to the Portuguese PDFs. 118 unconfirmed benefit
values became 10, each with its reason, and settled ones are marked. "Documento antigo" now gives the year and says if the insurer still
publishes it. No model call was paid for.

**Spain, France and Italy settled on 2026-12-29** (rows 57 to 59): 162 unconfirmed benefit values became 14 and 7 plan-wide facts became
1, each with its reason. 10 of the 14 are Harmonie's shares of the state tariff. Four values both models agreed on were wrong and are
corrected. Ireland stays as it is. No model call was paid for.

**First impression, 2026-12-29** (rows 60 and 61): an example at the top, short insurer names, quieter warnings and an image for
shared links.

**Search by benefit, 2026-12-29** (rows 62 and 63): one page lists the 32 Portuguese plans for each benefit, and flags moved from the
list to each plan's page.

**README and licence, 2026-12-29** (rows 64 and 65): one page, with the rest in `docs/details.md`, and the MIT licence.

**Weak points, 2026-12-29** (rows 66 and 67): each plan's page lists what to ask the insurer, and the values Claude settled were tested
blind: 52 of 63 right. No model call was paid for.

**Whole document or retrieval, 2026-12-31** (row 68): 900 questions to DeepSeek on the 20 documents with known answers. No difference
shown, so documents are still read whole.

**Irish Life, January 2027 editions, 2026-12-31** (row 70): five plans read again by both models. The three reference answers keep their
values and a warning.

**Spent on model calls:** about $2.22 of 5 EUR, worked out from the token counts at the off-peak price: $0.86 for 31 readings by
DeepSeek and their corrections (25 December), and at most $1.21 for the retrieval test and about
$0.15 for five Irish Life plans (31 December).
