"""How often is Claude right when it settles a value the two models differ on?

Usage:  python scripts/settled_eval.py prepare DIR    # the disputes, for a reader who has not seen the key
        python scripts/settled_eval.py score          # writes data/eval/settled-dev.md
Uses the 20 development documents, whose answers are known. `prepare` writes DIR/disputes.json with both
readings and no answer. The blind reader's decisions go in data/eval/settled-decisions.json, and
`score` compares them with data/gold. A figure is counted as in scripts/consensus.py. No model is called.
The rule was written before the decisions were made: docs/decisions.md, "Values settled by Claude".
"""

import copy
import json
import sys
from pathlib import Path
from typing import Any

from compare import NO_COVER, SLOTS, _same, flatten, load
from consensus import SLOTS as FIGURES
from labelling import ROOT
from score import split_ids

Plan = dict[str, Any]
FIRST, SECOND = "deepseek-files-eval", "claude"
DECISIONS = ROOT / "data" / "eval" / "settled-decisions.json"
KEYS = ("figures", "right", "open", "claude_right", "deepseek_right", "kept_claude", "cover", "cover_right")


def _area(plan: Plan, name: str) -> Plan:
    area: Plan = next(a for a in plan["coverage"] if a["area"] == name)
    return area


def disputes(claude: Plan, deepseek: Plan) -> list[str]:
    """ "area" where the cover differs, else "area.limits", "area.cost_sharing" or "area.waiting"."""
    a, b, names = flatten(claude), flatten(deepseek), []
    for area in (c["area"] for c in claude["coverage"]):
        at = f"coverage.{area}."
        if a[at + "status"].value != b[at + "status"].value:
            names.append(area)
            continue
        for status, (value, _) in SLOTS.items():
            if any(not _same(p, a[p].value, b[p].value) for p in (at + status, at + value)):
                names.append(f"{area}.{status.removesuffix('_status')}")
    return names


def settle(claude: Plan, deepseek: Plan, decisions: dict[str, Any]) -> Plan:
    """Claude's reading with each decision applied: a reading's name, or a value that neither gives."""
    out = copy.deepcopy(claude)
    for name, choice in decisions.items():
        area, _, slot = name.partition(".")
        keys = [f"{slot}_status", *SLOTS[f"{slot}_status"]] if slot else list(_area(out, area))
        take = choice["take"]
        if take in ("claude", "deepseek"):
            source = _area(claude if take == "claude" else deepseek, area)
            _area(out, area).update({k: copy.deepcopy(source[k]) for k in keys if k in source})
        elif take == "neither":
            _area(out, area).update(_given(choice["value"], slot))
        elif take != "open":
            raise ValueError(f"{name}: unknown decision {take}")
    return out


def _given(value: Plan, slot: str) -> Plan:
    parts = [slot] if slot else [s.removesuffix("_status") for s in SLOTS]
    new: Plan = {} if slot else {"status": value["status"]}
    if not slot and value["status"] in NO_COVER:
        value = {"status": value["status"]}
    for part in parts:
        given = value if slot else value.get(part, {"status": "not_stated"})
        items = given.get("items", [])
        new[f"{part}_status"] = given["status"]
        if part == "waiting":
            new["waiting_period_days"] = given.get("days")
            continue
        new[part] = [
            {**i, "money": {"amount": i["money"]} if i.get("money") is not None else None, "evidence": []}
            for i in items
        ]
    return new


def tally(gold: Plan, claude: Plan, deepseek: Plan, decisions: dict[str, Any]) -> dict[str, int]:
    g, a, b = flatten(gold), flatten(claude), flatten(deepseek)
    s = flatten(settle(claude, deepseek, decisions))
    counts = dict.fromkeys(KEYS, 0)
    for area in (c["area"] for c in claude["coverage"]):
        at = f"coverage.{area}."
        whole = decisions.get(area)
        if whole:
            counts["cover"] += 1
            counts["cover_right"] += (
                whole["take"] != "open" and g[at + "status"].value == s[at + "status"].value
            )
        for name in FIGURES:
            path = at + name
            x, y, z = g[path].value, a[path].value, b[path].value
            if _same(path, y, z) or not (x or y or z):
                continue
            choice = whole or decisions[f"{area}.{'waiting' if name.startswith('waiting') else name}"]
            counts["figures"] += 1
            counts["claude_right"] += _same(path, x, y)
            counts["deepseek_right"] += _same(path, x, z)
            if choice["take"] == "open":
                counts["open"] += 1
                continue
            counts["right"] += _same(path, x, s[path].value)
            counts["kept_claude"] += _same(path, y, s[path].value)
    return counts


def report(rows: dict[str, dict[str, int]]) -> str:
    def line(name: str, ids: list[str]) -> str:
        t = {k: sum(rows[i][k] for i in ids) for k in KEYS}
        done = t["figures"] - t["open"]
        cells = [
            t["figures"],
            t["open"],
            f"{t['right']} of {done} ({t['right'] / done:.0%})" if done else "none",
        ]
        cells += [
            t["kept_claude"],
            t["claude_right"],
            t["deepseek_right"],
            f"{t['cover_right']} of {t['cover']}",
        ]
        return f"| {name} | " + " | ".join(map(str, cells)) + " |"

    near = [i for i in rows if not i.startswith("ie_")]
    lines = [f"# Values settled by Claude, on {len(rows)} documents with known answers", ""]
    lines += ["Written by `scripts/settled_eval.py`. Do not edit by hand. Rule: `docs/decisions.md`.", ""]
    lines += ["- Only figures the two models differ on. A blind Claude settled them from the PDF."]
    lines += ["- Claude helped write the reference answers, so these numbers favour Claude.", ""]
    lines += [
        "| Documents | Figures | Left open | Settled and right | Same as Claude's reading "
        "| Claude's reading right | DeepSeek's reading right | Cover right |"
    ]
    lines += ["|---|---|---|---|---|---|---|---|"]
    lines += [line(i, [i]) for i in rows]
    lines += [line("**Portugal and Spain**", near), line("**Ireland**", [i for i in rows if i not in near])]
    lines += [line("**All**", list(rows))]
    return "\n".join([*lines, ""])


def main(argv: list[str]) -> int:
    if argv[:1] not in (["prepare"], ["score"]) or len(argv) != (2 if argv[0] == "prepare" else 1):
        print(__doc__)
        return 2
    pairs = {}
    for doc in split_ids("dev"):
        claude, deepseek = load(SECOND, doc), load(FIRST, doc)
        assert claude and deepseek, doc
        pairs[doc] = (claude, deepseek)
    if argv[0] == "prepare":
        out = {}
        for doc, (claude, deepseek) in pairs.items():
            out[doc] = {
                name: {
                    "claude": _area(claude, name.split(".")[0]),
                    "deepseek": _area(deepseek, name.split(".")[0]),
                }
                for name in disputes(claude, deepseek)
            }
        text = json.dumps(out, ensure_ascii=False, indent=1)
        (Path(argv[1]) / "disputes.json").write_text(text, encoding="utf-8")
        print({doc: len(names) for doc, names in out.items()}, sum(map(len, out.values())))
        return 0
    decisions = json.loads(DECISIONS.read_text(encoding="utf-8"))
    rows = {}
    for doc, (claude, deepseek) in pairs.items():
        if set(decisions.get(doc, {})) != set(disputes(claude, deepseek)):
            print(f"{doc}: the decisions do not match the disputes")
            return 1
        gold = json.loads((ROOT / "data" / "gold" / f"{doc}.json").read_text(encoding="utf-8"))
        rows[doc] = tally(gold, claude, deepseek, decisions[doc])
    text = report(rows)
    (ROOT / "data" / "eval" / "settled-dev.md").write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
