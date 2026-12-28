"""The agent's tools: plain lookups over the reference answers in data/gold, and over the automatic plans in
data/labels/automatic (read by two models apart, reviewed by nobody; "differs": the value is not confirmed;
"settled_by_claude": not agreed by both, decided by Claude from the PDF).
No model is involved here.

Every fact is returned with the page and quote it came from, and a link to the insurer's own PDF at that
page, so an answer can always be checked against the source.
"""

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.schema import Country, CoverageArea

Plan = dict[str, Any]
AREAS = [a.value for a in CoverageArea]
NOTE = (
    "Only the first row of each area and one plan tier per document are recorded; "
    "other rows and tiers may differ."
)


def gold_dir() -> Path:
    return Path(os.environ.get("GOLD_DIR") or Path(__file__).resolve().parents[2] / "data" / "gold")


def _load(folder: Path, automatic: bool) -> dict[str, Plan]:
    files = [f for f in sorted(folder.glob("*.json")) if not f.name.endswith(".error.json")]
    return {f.stem: {**json.loads(f.read_text(encoding="utf-8")), "automatic": automatic} for f in files}


@lru_cache
def plans() -> dict[str, Plan]:
    """Every document. A reference answer replaces an automatic one with the same id."""
    found = _load(gold_dir().parent / "labels" / "automatic", True) | _load(gold_dir(), False)
    # Known errors in the reference answers. Shown, not fixed: the gold files stay as they were scored.
    for c in json.loads((gold_dir().parent / "caveats.json").read_text(encoding="utf-8")):
        if "flag" in c:  # about the whole plan
            found[c["plan_id"]].setdefault("flags", []).append(c["flag"])
            continue
        area = next(a for a in found[c["plan_id"]]["coverage"] if a["area"] == c["area"])
        if c.get("remove"):  # the figure belongs to another area
            del area[c["slot"]][c["index"]]
            area[f"{c['slot']}_status"] = "stated" if area[c["slot"]] else "not_stated"
        else:
            area[c["slot"]][c["index"]]["period"] = c["period"]
    return found


@lru_cache
def name_only() -> dict[str, dict[str, str]]:
    """Plans known only by name and link: nobody could read their document. No values, ever."""
    raw = json.loads((gold_dir().parent / "listed.json").read_text(encoding="utf-8"))
    return {p["id"]: {k: p[k] for k in ("country", "insurer", "plan", "url")} for p in raw}


def _evidence(plan: Plan, items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    url = plan["source_url"]
    return [{"page": e["page"], "quote": e["quote"], "link": f"{url}#page={e['page']}"} for e in items]


def _limit(plan: Plan, item: dict[str, Any]) -> dict[str, Any]:
    amount = (item["money"] or {}).get("amount")
    what = {"amount_eur": amount} if amount is not None else {"max_count": item["max_count"]}
    period = item.get("period", item["basis"])
    return {**what, "period": period, "evidence": _evidence(plan, item["evidence"])}


def _cost(plan: Plan, item: dict[str, Any]) -> dict[str, Any]:
    amount = (item["money"] or {}).get("amount")
    what = {"member_pays_eur": amount} if amount is not None else {"member_pays_percent": item["member_pct"]}
    evidence = _evidence(plan, item["evidence"])
    period = item.get("period", item["basis"])
    return {"kind": item["kind"], **what, "period": period, "evidence": evidence}


def _decided(plan: Plan, area: str | None = None) -> dict[str, Any]:
    """Which values Claude settled from the PDF, and why the others are not confirmed. Nothing if none."""
    settled = [n for n in plan.get("settled", []) if area in (None, n.partition(".")[0])]
    why = {n: r[1] for n, r in plan.get("reasons", {}).items() if area in (None, n.partition(".")[0])}
    return ({"settled_by_claude": settled} if settled else {}) | ({"why_not_confirmed": why} if why else {})


def _unknown(plan_id: str) -> dict[str, Any]:
    if plan := name_only().get(plan_id):
        return {"error": "we have only the name and link of this plan: its document was not read", **plan}
    return {"error": f"no document with plan_id {plan_id!r}", "plan_ids": sorted(plans())}


def list_plans(country: str | None = None, group_only: bool = False, query: str | None = None) -> Any:
    """Documents in the data set, optionally filtered by country (PT, ES, IE), group plans, or a name.
    `count` is how many match; `total_documents` is how many there are in all. `name_only` lists matching
    plans whose document was not read: only name and link are known, and the counts leave them out."""
    out = []
    for p in plans().values():
        text = f"{p['insurer']} {p['product_name']} {p['plan_id']}".lower()
        if (country and p["country"] != country.upper()) or (group_only and not p["is_group_product"]):
            continue
        if query and query.lower() not in text:
            continue
        keys = ("plan_id", "insurer", "product_name", "plan_name", "country", "language", "automatic")
        out.append({k: p[k] for k in keys})
    unread = [
        {"plan_id": i, **p}
        for i, p in name_only().items()
        if not group_only
        and (not country or p["country"] == country.upper())
        and (not query or query.lower() in f"{p['insurer']} {p['plan']} {i}".lower())
    ]
    return {"count": len(out), "total_documents": len(plans()), "plans": out, "name_only": unread}


def get_plan(plan_id: str) -> Any:
    """Plan-wide facts and the status of each of the 15 benefit areas."""
    p = plans().get(plan_id)
    if not p:
        return _unknown(plan_id)
    ev = p["plan_evidence"]
    facts = {k: p[k] for k in ("network_model", "territorial_scope", "is_group_product")}
    # a status ("none", "not_stated") where there is no value, so silence never looks like "no excess"
    facts["general_waiting_days"] = p["general_waiting_period_days"] or p["general_waiting_status"]
    limit, excess = p["overall_annual_limit"], p["general_excess"]
    facts["overall_annual_limit"] = _limit(p, limit) if limit else p["overall_limit_status"]
    facts["general_excess"] = _cost(p, excess) if excess else p["general_excess_status"]
    return {
        "plan_id": plan_id,
        "insurer": p["insurer"],
        "product": p["plan_name"] or p["product_name"],
        "automatic": p["automatic"],
        "flags": p.get("flags", []),
        "source_pdf": p["source_url"],
        "facts": facts,
        "fact_evidence": {k: _evidence(p, v) for k, v in ev.items()},
        "areas": {c["area"]: c["status"] for c in p["coverage"]},
        "exclusions": [
            {k: e[k] for k in ("category", "differs") if k in e} | {"evidence": _evidence(p, e["evidence"])}
            for e in p["exclusions"]
        ],
        **_decided(p),
        "note": NOTE,
    }


def get_benefit(plan_id: str, area: str) -> Any:
    """Cover, limits, what the member pays and waiting period for one area of one plan."""
    p = plans().get(plan_id)
    if not p:
        return _unknown(plan_id)
    c = next((c for c in p["coverage"] if c["area"] == area), None)
    if not c:
        return {"error": f"unknown area {area!r}", "areas": AREAS}
    out: dict[str, Any] = {
        "plan_id": plan_id,
        "plan": p["plan_name"] or p["product_name"],
        "automatic": p["automatic"],
        "area": area,
        "status": c["status"],
        "evidence": _evidence(p, c["evidence"]),
        "limits": c["limits_status"],
        "cost_sharing": c["cost_sharing_status"],
        "waiting": c["waiting_status"],
        "note": NOTE,
    }
    if c["limits_status"] == "stated":
        out["limits"] = [_limit(p, x) for x in c["limits"]]
    if c["cost_sharing_status"] == "stated":
        out["cost_sharing"] = [_cost(p, x) for x in c["cost_sharing"]]
    if c["waiting_status"] == "stated":
        out["waiting"] = {"days": c["waiting_period_days"], "evidence": _evidence(p, c["waiting_evidence"])}
    for slot in ("limits", "cost_sharing", "waiting"):
        if (status := c[f"{slot}_status"]) in ("none", "differs"):  # show where it says so
            out[f"{slot}_{status}_evidence"] = _evidence(p, c[f"{slot}_evidence"])
    if c.get("other_rows") is not None:
        out["other_rows"] = _evidence(p, c["other_rows"])
    return out | _decided(p, area)


def compare(plan_ids: list[str], area: str) -> Any:
    """The same area for two to four plans, side by side."""
    if len(plan_ids) > 4:
        return {"error": f"compare takes at most 4 plans, got {len(plan_ids)}: call it again for the rest"}
    return {"count": len(plan_ids), "plans": [get_benefit(i, area) for i in plan_ids]}


TOOLS: dict[str, Any] = {
    "list_plans": list_plans,
    "get_plan": get_plan,
    "get_benefit": get_benefit,
    "compare": compare,
}


def _fn(name: str, text: str, props: dict[str, Any], required: list[str]) -> dict[str, Any]:
    schema = {"type": "object", "properties": props, "required": required}
    return {"type": "function", "function": {"name": name, "description": text, "parameters": schema}}


_ID = {"type": "string", "description": "plan_id from list_plans"}
_AREA = {"type": "string", "enum": AREAS}
SCHEMAS = [
    _fn(
        "list_plans",
        list_plans.__doc__ or "",
        {
            "country": {"type": "string", "enum": [c.value for c in Country]},
            "group_only": {"type": "boolean"},
            "query": {"type": "string", "description": "part of an insurer or product name"},
        },
        [],
    ),
    _fn("get_plan", get_plan.__doc__ or "", {"plan_id": _ID}, ["plan_id"]),
    _fn("get_benefit", get_benefit.__doc__ or "", {"plan_id": _ID, "area": _AREA}, ["plan_id", "area"]),
    _fn(
        "compare",
        compare.__doc__ or "",
        {"plan_ids": {"type": "array", "items": _ID, "maxItems": 4}, "area": _AREA},
        ["plan_ids", "area"],
    ),
]


def call(name: str, arguments: str) -> Any:
    """Run a tool the model asked for. Bad names or arguments come back as an error the model can read."""
    try:
        return TOOLS[name](**json.loads(arguments or "{}"))
    except (KeyError, TypeError, ValueError) as e:
        return {"error": f"bad tool call {name}: {e!r}"}
