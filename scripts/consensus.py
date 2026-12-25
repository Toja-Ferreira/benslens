"""Are the figures two models agree on more reliable than one model's figures?

Usage:  python scripts/consensus.py FIRST SECOND [--split=test|dev] [--witness=THIRD]
Reads data/labels/FIRST and SECOND, compares both with data/gold and writes
data/eval/consensus-FIRST-SECOND-<split>.md. No model is called. A figure is one area's limits, charges or
waiting period, counted when the reference or either model has a value for it. The pass rule is in
docs/decisions.md. There is no holdout option.
FIRST is the model the pair is compared with, so it may not have helped write the reference answers. If SECOND
did, --witness names a model that did not: the report counts how often it gives the agreed figure too.
"""

import json
import sys
from typing import Any

from compare import _same, flatten, load
from labelling import ROOT
from score import SPLITS, made_gold, rules_problems, split_ids

Plan = dict[str, Any]
SLOTS = ("limits", "cost_sharing", "waiting_period_days")
KEYS = ("figures", "first_wrong", "second_wrong", "agreed", "agreed_wrong")


def tally(gold: Plan, first: Plan, second: Plan) -> dict[str, int]:
    g, a, b = flatten(gold), flatten(first), flatten(second)
    counts = dict.fromkeys(KEYS, 0)
    for path in {*g, *a, *b}:
        if not path.startswith("coverage.") or path.split(".")[-1] not in SLOTS:
            continue
        x, y, z = g[path].value, a[path].value, b[path].value
        if not (x or y or z):
            continue
        agreed = _same(path, y, z)
        counts["figures"] += 1
        counts["first_wrong"] += not _same(path, x, y)
        counts["second_wrong"] += not _same(path, x, z)
        counts["agreed"] += agreed
        counts["agreed_wrong"] += agreed and not _same(path, x, y)
    return counts


def seconded(first: Plan, second: Plan, witness: Plan) -> list[int]:
    """[agreed figures the witness gives too, agreed figures with a value,
    then where the pair differs: the witness sides with the first, with the second, with neither]"""
    a, b, w = flatten(first), flatten(second), flatten(witness)
    counts = [0] * 5
    for path in {*a, *b}:
        if not path.startswith("coverage.") or path.split(".")[-1] not in SLOTS:
            continue
        x, y, z = a[path].value, b[path].value, w[path].value
        if not (x or y):
            continue
        with_first, with_second = _same(path, x, z), _same(path, y, z)
        if _same(path, x, y):
            counts[0] += with_first
            counts[1] += 1
        else:
            counts[2 if with_first else 3 if with_second else 4] += 1
    return counts


def verdict(rows: list[dict[str, int]]) -> dict[str, bool]:
    """The pass rule, on any set of documents."""
    t = {k: sum(r[k] for r in rows) for k in KEYS}
    return {
        "At least 90% of agreed figures are right": t["agreed_wrong"] <= 0.1 * t["agreed"],
        "At most half as many wrong figures as the first model alone": t["agreed_wrong"] * 2
        <= t["first_wrong"],
        "At least 60% of figures are agreed": t["agreed"] >= 0.6 * t["figures"],
    }


def report(
    first: str,
    second: str,
    split: str,
    rows: dict[str, dict[str, int]],
    witness: tuple[str, dict[str, list[int]]] | None = None,
) -> str:
    total = {k: sum(r[k] for r in rows.values()) for k in KEYS}
    lines = [f"# Figures `{first}` and `{second}` agree on, {split} split ({len(rows)} documents)", ""]
    lines += ["Written by `scripts/consensus.py`. Do not edit by hand. Rule: `docs/decisions.md`.", ""]
    lines += [f"- Split: {SPLITS[split]}."]
    if made_gold(second):
        lines += [f"- `{second}` helped write the reference answers: its own column is not a fair score."]
    lines += [""]
    lines += ["| Document | Figures | First wrong | Second wrong | Agreed | Agreed but wrong |"]
    lines += ["|---|---|---|---|---|---|"]
    for name, row in [*rows.items(), ("**All**", total)]:
        lines.append(f"| {name} | " + " | ".join(str(row[k]) for k in KEYS) + " |")
    lines += ["", "| Pass rule | All documents | Leaving out any one document |", "|---|---|---|"]
    without = [verdict([r for other, r in rows.items() if other != d]) for d in rows]
    for name, ok in verdict(list(rows.values())).items():
        failing = [d for d, v in zip(rows, without, strict=True) if not v[name]]
        left_out = f"fails without {', '.join(failing)}" if failing else "yes"
        lines.append(f"| {name} | {'yes' if ok else '**no**'} | {left_out} |")
    if witness:
        name, seen = witness
        same, agreed, one, two, neither = (sum(v[i] for v in seen.values()) for i in range(5))
        lines += [
            "",
            f"`{name}` had no part in the reference answers. On the {len(seen)} documents it has read,",
        ]
        lines += [
            f"it gives the same figure for {same} of {agreed} agreed figures ({same / (agreed or 1):.0%})."
        ]
        lines += [
            f"Where the two differ, it sides with `{first}` on {one}, with `{second}` on {two} and with"
        ]
        lines += [f"neither on {neither}. Documents: {', '.join(seen)}."]
    return "\n".join([*lines, ""])


def main(argv: list[str]) -> int:
    names = [a for a in argv if not a.startswith("--")]
    split = next((a.split("=", 1)[1] for a in argv if a.startswith("--split=")), "test")
    if len(names) != 2 or split not in ("test", "dev"):
        print(__doc__)
        return 2
    if made_gold(names[0]):
        print(f"{names[0]} helped write the reference answers, so it cannot be the model to beat.")
        return 1
    third = next((a.split("=", 1)[1] for a in argv if a.startswith("--witness=")), "")
    rows, seen = {}, {}
    for doc in split_ids(split):
        gold = json.loads((ROOT / "data" / "gold" / f"{doc}.json").read_text(encoding="utf-8"))
        first, second = (load(n, doc) for n in names)
        if not first or not second:
            print(f"{doc}: missing from {names[0] if not first else names[1]}")
            return 1
        if problems := rules_problems([(gold, first), (gold, second)]):
            print("Reference and outputs must be made with the same rules:", *problems, sep="\n")
            return 1
        rows[doc] = tally(gold, first, second)
        if third and (witness := load(third, doc)):
            seen[doc] = seconded(first, second, witness)
    text = report(names[0], names[1], split, rows, (third, seen) if third else None)
    (ROOT / "data" / "eval" / f"consensus-{names[0]}-{names[1]}-{split}.md").write_text(
        text, encoding="utf-8"
    )
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
