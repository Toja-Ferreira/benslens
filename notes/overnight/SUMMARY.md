# Overnight summary

Branch `overnight-review` (from `wip`). Nothing was pushed to `wip`. No decision lines filled, `audit.md` not marked, `merge_gold.py` not run, `data/gold/` untouched.

## Rulings applied (2026-12-21)
You approved: bare "Covered" = `not_stated`; shared block cap = C2; home birth = H3. They are in LABELLING.md §12, kept out of the labelling prompt so the existing labels stay current. **28 `decision:` lines** are filled in `data/labels/compare-local/disagreements.md`; `merge_gold.py` was not run.

Left blank on purpose:
- `ie_irishlife_4d_health_5` dental limits and `ie_vhi_company_plan_extra_l2` optical limits: need a hand value.
- `ie_irishlife_business_plan_extra` maternity: whether the grant-in-aid row is a flat grant.
- `ie_irishlife_4d_health_5` `inpatient.limits_status`, `diagnostics.cost_sharing_status`, both oncology slots: also quote a bare "Covered", but the other labeller says `stated`, so each needs a look.
- The Laya inpatient home-birth amounts (area rule, not one of the three rulings).
- Claude's labels are unchanged, so the frontend still shows "None" for the bare-"Covered" slots.

## Second night (read this first)
- **Quote-check entries, all 55 checked** (`quote-check.md`): keep Claude 42, keep Qwen 8, needs you 5. It also lists errors found in Claude's own labels.
- **Blind check** of 40 "keep Claude" calls (`blind-check.md`): 37 agree. 3 Irish Life entries move to "needs you" (bare "Covered").
- **`merge_gold.py --vendor=local`** added, so your decisions can now reach gold. A code review found it could delete gold files; fixed with a `data/gold/VENDOR` marker and tests. `NOTES.md` is still not regenerated for Qwen.
- **Frontend rethink** (`user-needs.md`): new compare view, waiting periods, plan-wide excess, page links to the PDF, frontend tests and a CI job.
- Decision 1 and the "quote check" caveat below are now done or superseded.

## Done
| # | Item | Where |
|---|---|---|
| 1-2 | All 359 entries reviewed and grouped (17 patterns + 102 one-offs), each with accept/reject/needs human | `recommendations.md`, `entry-table.md` |
| 3 | Shared-cap and home-birth options, counted, with a recommendation | `cap-and-home-birth.md` |
| 4 | The human entries with quoted evidence (38, not 19: 19 from proposals-different plus 19 from the basis/fill groups) | `human-entries.md` |
| 5 | Audit sample with page refs | `audit-candidates.md` |
| 6 | How decisions reach gold | `gold-flow.md` |
| 7 | `compare.py` says "not recorded"; `label_chat.py` requires `--out`. Tests added. | commit `0f20558` |
| 8 | Evening 3 scope draft | `evening3-scope.md` |
| 9 | Frontend design note and a working prototype | `frontend-design.md`, `frontend/`, `screens/` |

Result of the review: keep A 224, keep B 10, needs you 38, needs a quote check 55, follows a value entry 32.

## Decide, in order of impact
1. **Gold flow for Qwen.** `merge_gold.py` reads only the shared Gemini file, so decisions in `compare-local/disagreements.md` never reach gold. Add `--vendor` (about 10 lines plus tests)? Details in `gold-flow.md`. Everything downstream depends on this.
2. **The 38 human entries** (`human-entries.md`), then the group recommendations. Groups first: G3 (57), G1 (33), G4 (33) settle most entries.
3. **Shared-cap rule** (recommend C2) and **home-birth** (recommend H3). Both are LABELLING.md §5 edits, so labels and schema docs must stay in sync.
4. **Territorial scope** (G15, 5 entries): needs a rule.
5. **The Baseline.** None exists. Gap flags and the frontend's baseline screens depend on it (`evening3-scope.md`).
6. Commit the three `proposals*.md` files? I did commit them on this branch so the notes' inputs exist. Drop them if you do not want them.
7. dsh: apply the `spill-policy` patch? I did not touch `~/.dsh`.
8. `label_chat.py` lost its old `gemini-chat` default. Say if you want it back.

## Caveats you should know
- "Keep A" may lean toward rules that fit Claude's labelling. I read each rule against LABELLING.md, but I am not an independent judge.
- The 55 "needs a quote check" entries were **not** reviewed one by one, and I did not open the PDFs for every row. Cap and home-birth counts rest on the labels and their quotes.
- `human-entries.md` and `audit-candidates.md` quote source text under `notes/`, outside the `data/labels` and `data/gold` quote exception. Each quote is cut to 25 words, but check the repo policy before making it public.
- The frontend's Baseline and gap flags are **mocked** (`frontend/src/baseline.mock.ts`) and labelled as such on screen. The benefits screen and quotes are real, from Claude's labels (not gold).

## Failed or not done
- The Playwright MCP could not start (Chrome not installed at its path). Screenshots were taken with the cached Playwright Chromium directly instead.
- Frontend not in CI; `make up` does not start it. No keyboard or screen-reader test, no contrast measurement.
- No reviewer-agent pass on the code changes.
