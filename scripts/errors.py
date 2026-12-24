"""List every graded miss of one labeller's output against data/gold, with a cause (LABELLING.md §11).

Usage:  python scripts/errors.py NAME [--split=test|dev]
Reads data/labels/NAME/<id>.json and writes data/eval/NAME-<split>-errors.md. Same fields and the same
matching as scripts/score.py; causes are assigned by rule, so the counts can be reproduced.
It has no holdout option on purpose: listing the misses of a split is what uses it up.
"""

import json
import sys
from collections import Counter
from typing import Any

from compare import TOP, TOP_VALUES, UNGRADED, Field, _same, flatten, load
from labelling import LABELS, ROOT
from score import rules_problems, split_ids

CAUSES = ("wrong row", "wrong period", "wrong amount", "missed", "invented", "other")
LISTS = ("limits", "cost_sharing")


def _amount(item: dict[str, Any]) -> Any:
    return item.get("money", item.get("max_count", item.get("member_pct")))


def _quotes(field: Field) -> set[str]:
    return {" ".join(q.casefold().split()) for q in field.quotes}


def _list_cause(gold: Field, pred: Field) -> str:
    """Wrong period: same amount, other basis. Wrong row: other amount, other quote. Else wrong amount."""
    gold_items, pred_items = gold.value, pred.value
    if not gold_items:
        return "invented"
    if not pred_items:
        return "missed"
    missing = [i for i in gold_items if i not in pred_items]
    extra = [i for i in pred_items if i not in gold_items]
    if not extra:
        return "missed"
    if not missing:
        return "invented"
    for m in missing:
        for e in extra:
            if _amount(m) == _amount(e) and m.get("basis") != e.get("basis"):
                return "wrong period"
    if not any(m.get("kind") == e.get("kind") for m in missing for e in extra):
        return "other"
    return "wrong row" if _quotes(gold) != _quotes(pred) else "wrong amount"


def _status_cause(gold: Any, pred: Any) -> str:
    if gold == "not_stated":
        return "invented"
    return "missed" if pred == "not_stated" else "other"


def find(doc: str, gold: dict[str, Any], pred: dict[str, Any]) -> list[tuple[str, str, Any, Any, str]]:
    """(doc, path, reference, output, cause) for every graded field that differs."""
    g, p = flatten(gold), flatten(pred)
    rows = []
    for path in sorted({*g, *p}):
        if path.startswith("exclusions."):
            if (path in g) != (path in p):
                rows.append((doc, path, path in g, path in p, "missed" if path in g else "invented"))
            continue
        x, y = g[path].value, p[path].value
        leaf = path.split(".")[-1]
        if _same(path, x, y):
            continue
        if leaf in LISTS and path.startswith("coverage."):
            cause = _list_cause(g[path], p[path])
        elif leaf == "status" or leaf.endswith("_status"):
            cause = _status_cause(x, y)
        elif leaf.endswith("waiting_period_days") or leaf in TOP_VALUES:
            if not x and not y:
                continue
            cause = "invented" if not x else "missed" if not y else "wrong amount"
        elif leaf in TOP and leaf not in UNGRADED:
            cause = "other"
        else:
            continue
        rows.append((doc, path, x, y, cause))
    return rows


def show(value: Any) -> str:
    if isinstance(value, list):
        return "; ".join(" ".join(f"{k}={v}" for k, v in sorted(i.items())) for i in value) or "(empty)"
    return "(empty)" if value is None else str(value)


def report(name: str, split: str, ids: list[str], rows: list[tuple[str, str, Any, Any, str]]) -> str:
    counts = Counter(r[4] for r in rows)
    lines = [
        f"# `{name}` misses against gold, {split} split ({len(ids)} documents)",
        "",
        "Written by `scripts/errors.py`. Do not edit by hand.",
        "",
        "| Cause | Misses |",
        "|---|---|",
        *[f"| {c} | {counts[c]} |" for c in CAUSES],
        f"| total | {len(rows)} |",
        "",
        "| Document | Field | Reference | Output | Cause |",
        "|---|---|---|---|---|",
        *[f"| {d} | `{p}` | {show(x)} | {show(y)} | {c} |" for d, p, x, y, c in rows],
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    names = [a for a in argv if not a.startswith("--")]
    split = next((a.split("=", 1)[1] for a in argv if a.startswith("--split=")), "test")
    if len(names) != 1 or split not in ("test", "dev"):
        print(__doc__)
        return 2
    ids = split_ids(split)
    rows = []
    for doc in ids:
        path, pred = ROOT / "data" / "gold" / f"{doc}.json", load(names[0], doc)
        if not path.exists() or not pred:
            print(f"No gold or no output in {LABELS / names[0]} for {doc}")
            return 1
        gold = json.loads(path.read_text(encoding="utf-8"))
        if problems := rules_problems([(gold, pred)]):
            print("Gold and output must be made with the same rules:", *problems)
            return 1
        rows += find(doc, gold, pred)
    out = ROOT / "data" / "eval" / f"{names[0]}-{split}-errors.md"
    out.write_text(report(names[0], split, ids, rows), encoding="utf-8")
    print(out.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
