# How decisions reach `data/gold/`

> **Update (second night): `merge_gold.py --vendor=local` now exists** (option P1, without the `--promote` step). After filling `compare-local/disagreements.md`, run `python scripts/merge_gold.py --vendor=local`. It writes `data/gold/VENDOR`; after that the Gemini flow refuses to overwrite or delete that gold (`compare.py` writes reports only). `data/gold/NOTES.md` is **not** regenerated for Qwen and still needs doing before it is cited. The text below describes the state before the change.

Read from `scripts/compare.py` and `scripts/merge_gold.py`. I did not run `merge_gold.py` and nothing was written to `data/gold/`.

## The shared flow (Claude × Gemini, the original design)

1. `compare.py` with no `--vendor` compares `data/labels/claude/` with `data/labels/gemini/` (only documents that both labellers made with the **current prompt hash**).
2. It writes, in the shared places: `data/labels/disagreements.md`, `audit.md`, `agreement.md`; `data/gold/drafts/<id>.json` (Claude's label with `"PENDING"` where the labellers differ); and appends to `data/gold/NOTES.md`. It also deletes a stale final `data/gold/<id>.json` when a label has gone away.
3. You write decisions after each `decision:` line in **`data/labels/disagreements.md`** (`a`, `b`, or a JSON value with page and quote).
4. `merge_gold.py` reads **only `data/labels/disagreements.md`**, calls `labelled()` (which defaults to the `gemini` vendor), applies the decisions per document, validates the result against `Plan`, and writes `data/gold/<id>.json`. A document with any undecided or invalid field is skipped and its draft is kept.
5. A decision only counts if the A and B lines it was written against still match exactly (`decision_keys`: document, path, the A line text, the B line text). Change a label and its decisions are dropped (`compare.py` stops unless `--force`).

## The trial mode used for Qwen (`--vendor=local`)

- Writes only `data/labels/compare-local/{agreement,audit,disagreements}.md`. By design it leaves `data/gold/` and the shared reports alone.
- **`merge_gold.py` never reads `compare-local/`.** It has no `--vendor` option, and `labelled()` inside it defaults to `gemini`. So decisions typed into `compare-local/disagreements.md` have no effect on gold today.
- The shared `disagreements.md` holds Gemini's entries (a handful of documents). Copying the Qwen decisions there would not work either: the exact-line match would fail, and the document set differs.

## What would make Qwen decisions reach gold (not done; it touches the gold flow)

**Option P1 (recommended): add `--vendor=NAME` to `merge_gold.py`.** About 10 lines plus tests:
- read `data/labels/compare-NAME/disagreements.md` when the vendor is not `gemini`;
- call `labelled(vendor)`;
- write `data/gold/<id>.json` as before (and keep `data/gold/drafts/` handling).
`compare.py` would also need a way to write the drafts and `NOTES.md` for a promoted vendor (today `--vendor` skips both: `trial = vendor != "gemini"`), for example `--vendor=local --promote`. Then the run order is: `compare.py --vendor=local --promote` → fill decisions in `compare-local/disagreements.md` → `merge_gold.py --vendor=local`.

**Option P2: make Qwen the shared labeller B.** Move the Gemini labels aside and treat `local` as `gemini`. Works with no code change but is dishonest about provenance (`data/labels/gemini/` would hold Qwen output). Not recommended.

**Option P3: leave Gemini as the gold flow and use Qwen only as a trial.** Then the gold set is Claude × Gemini, and Gemini has labelled only 4 of 26 documents. Not workable.

## Things that will bite when you run it

- **Every disagreed path needs a decision**, including the ungraded ones (`tier_count`, `plan_name`) and `insurer`. `merge` raises "N undecided" otherwise. `tier_count`/`plan_name` are not graded, but they still need a decision to merge.
- A custom decision must be one line: `{"value": ..., "page": N, "quote": "..."}` and the quote must be on that page (`make check-quotes` runs over `data/gold/` too).
- `merge` concatenates both labellers' `ambiguities` into gold.
- If you change any label after deciding, the affected decisions vanish silently from the merge (they no longer match); `compare.py` warns before dropping them.
- The label date matters: `labelled()` only keeps documents where both labels carry the current `prompt_sha256`. All 26 Qwen labels do.
