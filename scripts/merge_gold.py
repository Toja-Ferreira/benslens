"""Apply the decisions in data/labels/disagreements.md and write validated data/gold/<id>.json
(drafts of undecided documents go to data/gold/drafts/).

Usage:  python scripts/merge_gold.py [--vendor=NAME]
With --vendor, labeller B is data/labels/NAME and the decisions are read from
data/labels/compare-NAME/disagreements.md. data/gold/NOTES.md is not updated in that case.
data/gold/VENDOR records which labeller B built the gold; the other one then refuses to touch it.
A document with an undecided or invalid field keeps its draft and is reported.
"""

import copy
import json
import sys
from typing import Any

from compare import (
    EVIDENCE_KEY,
    NO_COVER,
    PAGES,
    SLOTS,
    apply,
    compare,
    decision_keys,
    gold_vendor,
    labelled,
    read_decisions,
    vendor_option,
    write_draft,
)
from labelling import LABELS, ROOT, Plan


def _area(plan: dict[str, Any], name: str) -> dict[str, Any]:
    found: dict[str, Any] = next(c for c in plan["coverage"] if c["area"] == name)
    return found


def _custom(
    path: str, text: str, base: dict[str, Any], a: dict[str, Any], b: dict[str, Any]
) -> dict[str, Any]:
    """A label like `base` but carrying the hand-written value at `path`."""
    spec = json.loads(text)
    value = spec["value"]
    evidence = [{"page": spec["page"], "quote": spec["quote"]}] if "quote" in spec else []
    out = copy.deepcopy(base)
    parts = path.split(".")
    if parts[0] == "coverage":
        area, leaf = _area(out, parts[1]), parts[2]
        if leaf == "status" and value not in NO_COVER and area["status"] in NO_COVER:
            # keep the limits etc. of the labeller who did find cover
            for label in (a, b):
                if _area(label, parts[1])["status"] not in NO_COVER:
                    area.update(copy.deepcopy(_area(label, parts[1])))
        area[leaf] = value
        if leaf == "status":
            area["evidence"] = evidence
            area.update(spec.get("area", {}))  # correct slots inside an area taken from a labeller
        elif leaf in SLOTS:
            area[SLOTS[leaf][1]] = evidence if value == "none" else []
        elif leaf == "waiting_period_days":
            area["waiting_evidence"] = evidence
        else:
            area[leaf] = [{**item, "evidence": item.get("evidence", evidence)} for item in value]
    elif parts[0] == "exclusions":
        out["exclusions"] = [{"category": parts[1], "evidence": evidence}] if value else []
    elif path in ("overall_annual_limit", "general_excess"):  # these carry their own evidence
        out[path] = {"evidence": evidence, **value} if value else None
    else:
        out[path] = value
        key = EVIDENCE_KEY.get(path)
        if key and evidence:
            out["plan_evidence"][key] = evidence
        elif key:
            out["plan_evidence"].pop(key, None)
    return out


def _clear_slots(area: dict[str, Any]) -> None:
    for status, (values, evidence) in SLOTS.items():
        area[status] = "not_stated"
        area[values] = None if values == "waiting_period_days" else []
        area[evidence] = []
    if area["status"] == "not_stated":
        area["evidence"] = []


def merge(a: dict[str, Any], b: dict[str, Any], decisions: dict[str, str]) -> Plan:
    """`decisions` maps a disagreed path to a, b or a JSON object. Raises ValueError if incomplete."""
    out = copy.deepcopy(a)
    open_paths = []
    no_cover = []  # areas whose status was written by hand as not covered
    for path in compare(a, b).disagreed:
        choice = decisions.get(path, "")
        if not choice:
            open_paths.append(path)
        elif choice.lower() in ("a", "b"):
            apply(out, a if choice.lower() == "a" else b, path)
        elif path.endswith(PAGES):
            raise ValueError(f"{path}: decide a or b")
        else:
            apply(out, _custom(path, choice, out, a, b), path)
            if path.endswith(".status") and json.loads(choice)["value"] in NO_COVER:
                no_cover.append(path.split(".")[1])
    if open_paths:
        raise ValueError(f"{len(open_paths)} undecided, first: {open_paths[0]}")
    for name in no_cover:
        _clear_slots(_area(out, name))
    out["ambiguities"] = a["ambiguities"] + b["ambiguities"]
    return Plan.model_validate(out)


def main(argv: list[str]) -> int:
    if any(not a.startswith("--vendor=") for a in argv):
        raise SystemExit("Usage: python scripts/merge_gold.py [--vendor=NAME]")  # it writes gold: no guessing
    vendor = vendor_option(argv)
    folder = LABELS if vendor == "gemini" else LABELS / f"compare-{vendor}"
    path = folder / "disagreements.md"
    if vendor != "gemini" and not path.exists():
        raise SystemExit(f"{path} not found; run compare.py --vendor={vendor} first.")
    owner = gold_vendor()
    if owner not in (None, vendor):  # merging would delete or overwrite the other labeller's gold
        raise SystemExit(f"data/gold was built with {owner}, not {vendor}. Move it aside first.")
    old = read_decisions(path.read_text(encoding="utf-8") if path.exists() else "")
    failed = 0
    labels = labelled(vendor)
    for doc, (a, b) in labels.items():
        result = compare(a, b)
        keys = decision_keys(doc, result)
        try:
            plan = merge(a, b, {p: old[k] for p, k in keys.items() if k in old})
        except (ValueError, KeyError) as error:
            print(f"SKIPPED {doc}: {error}")
            write_draft(doc, a, result)  # never leave an older final file looking current
            failed += 1
            continue
        out = ROOT / "data" / "gold" / f"{doc}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(plan.model_dump_json(indent=2) + "\n", encoding="utf-8")
        (out.parent / "drafts" / f"{doc}.json").unlink(missing_ok=True)
        (out.parent / "VENDOR").write_text(vendor + "\n", encoding="utf-8")
    print(f"{len(labels) - failed} written, {failed} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
