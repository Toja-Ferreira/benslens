"""Score one labeller's or model's output against data/gold (LABELLING.md §11).

Usage:  python scripts/score.py NAME [--split=test|dev|holdout-v3]
Reads data/labels/NAME/<id>.json and writes data/eval/NAME-<split>.md. A missing document is an error, and so
is an output made with other rules than the gold. The report says whether the score can be trusted as a claim.
"""

import json
import sys
from collections import Counter
from typing import Any

from compare import EMPTY, TOP, TOP_VALUES, UNGRADED, _same, flatten, gold_vendor, load
from labelling import LABELS, ROOT, RULES

Plan = dict[str, Any]
SPLITS = {  # what a score on each split can be used for
    "dev": "development documents: not a measure of anything new",
    "test": "read for error analysis on 2026-12-22: comparable with the scores already published, but not "
    "a fair test of any rule, prompt or model chosen since",
    "holdout-v3": "fresh documents, not read before this run (docs/holdout-v3.md)",
}


def split_ids(split: str) -> list[str]:
    lines = (ROOT / "data" / "splits" / f"{split}.txt").read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def made_gold(name: str) -> bool:
    """Whether this labeller helped write the reference answers it would be scored against."""
    return name.startswith("claude") or name == gold_vendor()


def rules_problems(pairs: list[tuple[Plan, Plan]]) -> list[str]:
    """Documents whose gold and output were not made with the same known rules."""
    return [
        f"{gold['plan_id']}: gold {RULES.get(gold['prompt_sha256'], 'unknown')}, "
        f"output {RULES.get(pred['prompt_sha256'], 'unknown')}"
        for gold, pred in pairs
        if gold["prompt_sha256"] != pred["prompt_sha256"] or gold["prompt_sha256"] not in RULES
    ]


def score(pairs: list[tuple[Plan, Plan]]) -> dict[str, Any]:
    """`pairs` is (gold, prediction) per document. Counts are [correct, total]."""
    counts: dict[str, list[int]] = {}
    areas: dict[str, list[int]] = {}
    errors: Counter[str] = Counter()

    def add(into: dict[str, list[int]], name: str, ok: bool) -> None:
        pair = into.setdefault(name, [0, 0])
        pair[0] += ok
        pair[1] += 1

    for gold, pred in pairs:
        g, p = flatten(gold), flatten(pred)
        for path in {*g, *p}:
            if path.startswith("exclusions."):
                errors["excl_tp" if path in g and path in p else "excl_fn" if path in g else "excl_fp"] += 1
                continue
            x, y = g[path], p[path]
            leaf = path.split(".")[-1]
            ok = _same(path, x.value, y.value)
            if path.startswith("coverage.") and leaf == "status":
                add(areas, path.split(".")[1], ok)
                errors["invented_cover"] += x.value == "not_stated" and y.value == "covered"
            elif path.startswith("coverage.") and leaf.endswith("_status"):
                add(counts, "Slot statuses", ok)
                errors["invented_value"] += x.value == "not_stated" and y.value == "stated"
            elif leaf in TOP_VALUES or leaf in ("limits", "cost_sharing", "waiting_period_days"):
                if not x.value and not y.value:
                    continue  # nothing on either side: already scored by the status
                name = "Waiting periods" if leaf.endswith("waiting_period_days") else "Limits and cost shares"
                add(counts, name, ok)
            elif leaf in TOP and leaf not in UNGRADED:
                add(counts, "Plan fields", ok)
            else:
                continue
            if ok and x.value not in EMPTY and x.pages and y.pages:
                add(counts, "Evidence on the right page", bool(set(x.pages) & set(y.pages)))
    return {"areas": areas, "counts": counts, "errors": errors}


def ranges(pairs: list[tuple[Plan, Plan]]) -> dict[str, str]:
    """Lowest and highest score of a single document, per measure: how far one document can move it."""
    per_doc: dict[str, list[float]] = {}
    for pair in pairs:
        for name, (correct, total) in score([pair])["counts"].items():
            per_doc.setdefault(name, []).append(correct / total)
    return {name: f"{min(v):.0%} to {max(v):.0%}" for name, v in per_doc.items()}


def report(
    name: str, split: str, ids: list[str], result: dict[str, Any], spread: dict[str, str], rules: str
) -> str:
    areas, counts, errors = result["areas"], result["counts"], result["errors"]
    macro = sum(c / t for c, t in areas.values()) / len(areas)
    tp, fp, fn = errors["excl_tp"], errors["excl_fp"], errors["excl_fn"]
    precision, recall = tp / (tp + fp or 1), tp / (tp + fn or 1)
    f1 = 2 * precision * recall / (precision + recall or 1)
    rows = [f"| Area status (macro average over {len(areas)} areas) | {macro:.1%} | | |"]
    rows += [f"| {k} | {c / t:.1%} | {c}/{t} | {spread.get(k, '')} |" for k, (c, t) in sorted(counts.items())]
    rows.append(f"| Exclusions: precision / recall / F1 | {precision:.1%} / {recall:.1%} / {f1:.1%} | | |")
    return "\n".join(
        [
            f"# `{name}` against gold, {split} split ({len(ids)} documents)",
            "",
            "Written by `scripts/score.py`. Do not edit by hand.",
            "",
            f"- Split: {SPLITS[split]}.",
            "- Independent: "
            + ("**no**, this labeller helped write the gold." if made_gold(name) else "yes, no part in it."),
            f"- Rules: {rules}. Sample: {len(ids)} documents, too few for a general claim.",
            "",
            "| Measure | Score | Correct | Single documents |",
            "|---|---|---|---|",
            *rows,
            "",
            f"- Invented cover (not stated in gold, `covered` in output): {errors['invented_cover']}",
            f"- Invented values (not stated in gold, `stated` in output): {errors['invented_value']}",
            f"- Documents: {', '.join(ids)}",
            "",
        ]
    )


def main(argv: list[str]) -> int:
    names = [a for a in argv if not a.startswith("--")]
    split = next((a.split("=", 1)[1] for a in argv if a.startswith("--split=")), "test")
    if len(names) != 1 or split not in SPLITS:
        print(__doc__)
        return 2
    if not (ROOT / "data" / "splits" / f"{split}.txt").exists():
        print(f"There is no {split} split yet: see docs/holdout-v3.md.")
        return 1
    ids = split_ids(split)
    if split.startswith("holdout") and made_gold(names[0]):
        print(f"{names[0]} helped write the gold, so a holdout score for it would mean nothing.")
        return 1
    pairs, missing = [], []
    for doc in ids:
        gold, pred = ROOT / "data" / "gold" / f"{doc}.json", load(names[0], doc)
        if gold.exists() and pred:
            pairs.append((json.loads(gold.read_text(encoding="utf-8")), pred))
        else:
            missing.append(doc)
    if missing:
        print(f"No gold or no output in {LABELS / names[0]} for: {', '.join(missing)}")
        return 1
    if problems := rules_problems(pairs):
        print("Gold and output must be made with the same rules:", *problems, sep="\n")
        return 1
    rules = ", ".join(sorted({RULES[gold["prompt_sha256"]] for gold, _ in pairs}))
    text = report(names[0], split, ids, score(pairs), ranges(pairs), rules)
    out = ROOT / "data" / "eval" / f"{names[0]}-{split}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
