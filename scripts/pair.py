"""Publish what Claude and DeepSeek agree on, for every document in data/automatic.yaml read by both.

Usage:  python scripts/pair.py
Reads data/labels/claude/ID.json and data/labels/deepseek-auto/ID.json, made without sight of each other, and
writes data/labels/automatic/ID.json. Claude's reading is the base. Where the two differ, the status becomes
"differs", the value is left out, and the quotes of both are kept so a reader can check. "differs" is not in
backend/app/schema.py on purpose: it is about our readings, not about what a document says.
The app shows "differs" as "not confirmed", and it has two more causes. A value whose quote is not in the
PDF's text cannot be checked; those quotes are listed under "uncheckable" and not shown. And agreement does
not catch a mistake both make, so `unconfirmed` in the list names the kinds of value, or the areas, to leave
out of a plan. `flags` says why. `evidence` gives a better quote for a value that stays the same, and
`product_name` names the one product shown when a document covers two.
Last, data/settled.yaml: what Claude decided from the PDF for values left unconfirmed, or why it could not.
The published plan lists those under "settled" and "reasons", and quotes read on a picture of the page under
"seen".
A reading made with other rules stops that document. No model is called.
Why it is done this way, with the evidence: docs/decisions.md, Trial 3.
"""

import copy
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, get_args

import yaml

import check_quotes
from app.schema import CoverageStatus
from compare import EVIDENCE_KEY, SLOTS, _same, flatten
from labelling import AUTOMATIC, LABELS, ROOT, pdf_path, prompt_sha256, to_plan

Plan = dict[str, Any]
CLAUDE, DEEPSEEK, OUT = LABELS / "claude", LABELS / "deepseek-auto", LABELS / "automatic"
SETTLED = ROOT / "data" / "settled.yaml"
DIFFERS = "differs"
PLAN_SLOTS = {  # status field -> value field
    "overall_limit_status": "overall_annual_limit",
    "general_excess_status": "general_excess",
    "general_waiting_status": "general_waiting_period_days",
}


def _quotes(*groups: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Every (page, quote) once, in order."""
    unique: dict[tuple[int, str], dict[str, Any]] = {(e["page"], e["quote"]): e for g in groups for e in g}
    return list(unique.values())


def _slot_quotes(area: Plan, status: str) -> list[dict[str, Any]]:
    value, evidence = SLOTS[status]
    items = area[value] if isinstance(area[value], list) else []
    found: list[dict[str, Any]] = [e for item in items for e in item["evidence"]]
    return [*found, *area[evidence]]


def strip(plan: Plan, bad: list[list[Any]]) -> Plan:
    """The reading without what rests on a quote nobody can check: that becomes "differs", never silence."""
    out = copy.deepcopy(plan)

    def good(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [e for e in items if [e["page"], e["quote"]] not in bad]

    for area in out["coverage"]:
        lost = {s: _slot_quotes(area, s) for s in SLOTS}
        if area["evidence"] and not good(area["evidence"]):
            area["status"], area["other_rows"] = DIFFERS, None
        area["evidence"] = good(area["evidence"])
        area["other_rows"] = area["other_rows"] and good(area["other_rows"])
        for status, (value, evidence) in SLOTS.items():
            if area["status"] == DIFFERS or good(lost[status]) != lost[status]:
                area[status] = "not_stated" if area["status"] == DIFFERS else DIFFERS
                area[value] = [] if isinstance(area[value], list) else None
                area[evidence] = [] if area["status"] == DIFFERS else good(lost[status])
    facts = out["plan_evidence"]
    for status, value in PLAN_SLOTS.items():
        key = EVIDENCE_KEY[status]
        items = facts.get(key, []) + (out[value]["evidence"] if isinstance(out[value], dict) else [])
        if good(items) != items:
            out[status], out[value], facts[key] = DIFFERS, None, good(items)
    for name in ("network_model", "territorial_scope", "is_group_product"):
        if good(facts.get(name, [])) != facts.get(name, []):
            out[name] = None if name == "is_group_product" else DIFFERS
            facts[name] = good(facts[name])
    for exclusion in out["exclusions"]:
        exclusion["evidence"] = good(exclusion["evidence"])
        if not exclusion["evidence"]:
            exclusion[DIFFERS] = True
    return out


def pair(claude: Plan, deepseek: Plan) -> tuple[Plan, list[str]]:
    """The plan to publish, and the fields the two read differently."""
    out, fc, fd = copy.deepcopy(claude), flatten(claude), flatten(deepseek)
    different: list[str] = []

    def differ(*paths: str) -> bool:
        if all(_same(p, fc[p].value, fd[p].value) for p in paths):
            return False
        different.append(paths[0])
        return True

    other = {a["area"]: a for a in deepseek["coverage"]}
    for area in out["coverage"]:
        prefix, second = f"coverage.{area['area']}.", other[area["area"]]
        if differ(prefix + "status"):
            area["status"], area["evidence"] = DIFFERS, _quotes(area["evidence"], second["evidence"])
            area["other_rows"] = None
        for status, (value, evidence) in SLOTS.items():
            if area["status"] != DIFFERS and not differ(prefix + status, prefix + value):
                continue
            both = _quotes(_slot_quotes(area, status), _slot_quotes(second, status))
            area[status] = "not_stated" if area["status"] == DIFFERS else DIFFERS
            area[value] = [] if isinstance(area[value], list) else None
            area[evidence] = [] if area["status"] == DIFFERS else both
    for status, value in PLAN_SLOTS.items():
        if differ(status, value):
            out[status], out[value] = DIFFERS, None
            key = EVIDENCE_KEY[status]
            quotes = [p["plan_evidence"].get(key, []) for p in (claude, deepseek)]
            quotes += [p[value]["evidence"] for p in (claude, deepseek) if isinstance(p[value], dict)]
            out["plan_evidence"][key] = _quotes(*quotes)
    for name in ("network_model", "territorial_scope"):
        if differ(name):
            out[name] = DIFFERS
    if differ("is_group_product"):
        out["is_group_product"] = None
    found = {e["category"]: e for e in deepseek["exclusions"]}
    ours = {e["category"] for e in out["exclusions"]}
    out["exclusions"] += [copy.deepcopy(e) for category, e in found.items() if category not in ours]
    for exclusion in out["exclusions"]:
        if exclusion["category"] not in ours & set(found):
            exclusion[DIFFERS] = True
            different.append(f"exclusions.{exclusion['category']}")
    return out, different


def chosen_quotes(settled: dict[str, Any]) -> list[dict[str, Any]]:
    """The quotes data/settled.yaml gives itself, to be looked for in the PDF like any other."""
    choices = [c for c in settled.get("values", {}).values() if isinstance(c, dict)]
    return [{"page": page, "quote": quote} for c in choices for page, quote in c.get("quotes", [])]


def settle(out: Plan, name: str, choice: Any, readings: dict[str, Plan]) -> None:
    """Put one choice from data/settled.yaml in the plan. A confirmed value may not be settled."""
    choice = choice if isinstance(choice, dict) else {"take": choice}
    place, _, slot = name.partition(".")
    if place == "exclusions":
        node = next(e for e in out["exclusions"] if e["category"] == slot)
        open_value = node.get(DIFFERS, False)
    else:
        node = next((a for a in out["coverage"] if a["area"] == place), out)
        fact = next((status for status, value in PLAN_SLOTS.items() if value == place), place)
        field = f"{slot}_status" if slot else "status" if node is not out else fact
        open_value = node[field] == DIFFERS
    if not open_value:
        raise ValueError(f"settled.yaml: {name} is already confirmed")
    if "why" in choice:
        out["reasons"][name] = choice["why"]
        return
    out["settled"].append(name)
    quotes = chosen_quotes({"values": {name: choice}})
    if (take := choice["take"]) not in readings:  # neither reading has it; figures are already empty
        if take not in (("none", "not_stated") if slot or node is out else get_args(CoverageStatus)):
            raise ValueError(f"settled.yaml: {name} cannot be {take}")
        if (take == "not_stated") == bool(quotes):
            raise ValueError(f"settled.yaml: {name} needs quotes, unless it is not stated")
        node[field] = take
        if node is out:
            out["plan_evidence"][EVIDENCE_KEY[field]] = quotes
        else:
            node[SLOTS[field][1] if slot else "evidence"] = quotes
            if take in ("covered", "optional_addon"):
                node["other_rows"] = []
        return
    taken = copy.deepcopy(readings[take])
    if place == "exclusions":
        node.update(next(e for e in taken["exclusions"] if e["category"] == slot))
        del node[DIFFERS]
    elif node is out:
        key = EVIDENCE_KEY[field]
        out[field], out[place] = taken[field], taken[place]
        out["plan_evidence"][key] = taken["plan_evidence"].get(key, [])
    else:
        area = next(a for a in taken["coverage"] if a["area"] == place)
        node.update({k: area[k] for k in (field, *SLOTS[field])} if slot else area)
        if quotes:
            node[SLOTS[field][1] if slot else "evidence"] = quotes
        if "limit" in choice:
            money = {"amount": choice["limit"], "currency": "EUR"}
            limit = {"money": money, "max_count": None, "basis": "unspecified", "evidence": quotes}
            node.update(limits_status="stated", limits=[limit])
        for silent in choice.get("silent", []):
            value, evidence = SLOTS[f"{silent}_status"]
            node.update({f"{silent}_status": "not_stated", evidence: []})
            node[value] = [] if isinstance(node[value], list) else None


def still_valid(settled: dict[str, Any], pdf: bytes) -> dict[str, Any]:
    """The decisions, or nothing if they were made from another version of the document."""
    return settled if settled and hashlib.sha256(pdf).hexdigest().startswith(settled["pdf"]) else {}


def publish(
    claude: Plan,
    deepseek: Plan,
    source: dict[str, Any],
    bad: list[list[Any]],
    settled: dict[str, Any] | None = None,
) -> tuple[Plan, list[str]]:
    """What `pair` gives, without values that rest on a quote in `bad` or that the list calls unconfirmed, and
    with what `settled` decides about those."""
    settled = settled or {}
    seen: list[list[Any]] = settled.get("seen", [])
    if unused := [q for q in seen if q not in bad]:
        raise ValueError(f"settled.yaml: no need to read these on a picture of the page: {unused}")
    bad = [q for q in bad if q not in seen]
    out, different = pair(strip(claude, bad), strip(deepseek, bad))
    out["product_name"] = source.get("product_name", out["product_name"])
    areas = {a["area"]: a for a in out["coverage"]}
    for place, items in source.get("evidence", {}).items():  # "area.field": [[page, quote], ...]
        name, field = place.split(".")
        areas[name][field] = [{"page": page, "quote": quote} for page, quote in items]
    for name in source.get("unconfirmed", []):  # "area", "limits", "area.limits" or "overall_annual_limit"
        if fact := next((status for status, value in PLAN_SLOTS.items() if value == name), None):
            out[fact], out[name] = DIFFERS, None
            continue
        only, _, slot = name.rpartition(".")
        status = f"{slot}_status"
        if status not in SLOTS:
            areas[slot].update(status=DIFFERS, other_rows=None)
            for status, (value, evidence) in SLOTS.items():
                areas[slot][status], areas[slot][evidence] = "not_stated", []
                areas[slot][value] = [] if isinstance(areas[slot][value], list) else None
            continue
        value, evidence = SLOTS[status]
        for area in out["coverage"]:
            if area["status"] in ("covered", "optional_addon") and only in ("", area["area"]):
                area[evidence] = _quotes(_slot_quotes(area, status))
                area[status], area[value] = DIFFERS, [] if isinstance(area[value], list) else None
    out.update(settled=[], reasons={}, seen=seen, uncheckable=bad)
    for name, choice in settled.get("values", {}).items():
        settle(out, name, choice, {"claude": claude, "deepseek": deepseek})
    if lost := [q for q in check_quotes.quotes(out) if list(q) in bad]:
        raise ValueError(f"settled.yaml: a settled value rests on a quote nobody can check: {lost}")
    hidden = ["no_quotes"] if bad and not settled else []
    out["flags"] = sorted({*source.get("flags", []), *hidden, *(["seen"] if seen else [])})
    return out, different


def reading(folder: Path, source: dict[str, Any]) -> Plan:
    """One model's reading, validated. Raises ValueError if it cannot be used."""
    path = folder / f"{source['id']}.json"
    if not path.exists():
        raise ValueError(f"no reading in {folder.name}")
    text = path.read_text(encoding="utf-8")
    plan = to_plan(text, source)
    if plan.prompt_sha256 != prompt_sha256():
        raise ValueError(f"the reading in {folder.name} was made with other rules")
    return plan.model_dump(mode="json")


def main() -> int:
    published = failed = total = 0
    decided = yaml.safe_load(SETTLED.read_text(encoding="utf-8"))
    for source in yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8")):
        target = OUT / f"{source['id']}.json"
        try:
            both = [reading(folder, source) for folder in (CLAUDE, DEEPSEEK)]
            settled = still_valid(decided.get(source["id"], {}), pdf_path(source["id"]).read_bytes())
            if source["id"] in decided and not settled:
                print(f"{source['id']} changed: its values in settled.yaml are ignored, decide them again")
            found = check_quotes.missing(
                [both, chosen_quotes(settled)], check_quotes.page_texts(source["id"])
            )
            bad = [list(q) for q in dict.fromkeys(found)]
            plan, different = publish(both[0], both[1], source, bad, settled)
        except (OSError, ValueError) as error:
            target.unlink(missing_ok=True)  # an older plan must not outlive a reading that failed
            print(f"not published  {source['id']}: {error}")
            failed += 1
            continue
        target.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"published      {source['id']}: {len(bad)} quotes uncheckable, {len(different)} differ")
        published += 1
        total += len(different)
    print(f"{published} published with {total} points marked as differing, {failed} not published")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
