import copy
import json
from pathlib import Path
from typing import Any

import pytest
import yaml

import pair
from app.schema import CoverageArea, Plan
from labelling import AUTOMATIC, to_plan

LISTED = {e["id"]: e for e in yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8")) if "hold" not in e}
PLANS = sorted(p for p in pair.OUT.glob("*.json") if not p.name.endswith(".error.json"))


def ev(quote: str) -> list[dict[str, Any]]:
    return [{"page": 1, "quote": quote}]


def plan(**gp: Any) -> dict[str, Any]:
    areas: list[dict[str, Any]] = [{"area": a.value, "status": "not_stated"} for a in CoverageArea]
    gp_area = next(a for a in areas if a["area"] == "outpatient_gp")
    gp_area |= {"status": "covered", "evidence": ev("GP"), "other_rows": [], **gp}
    body = {"plan_id": "x", "source_url": "https://a", "doc_type": "ipid", "country": "IE", "language": "en"}
    made = Plan.model_validate({**body, "insurer": "X", "product_name": "Y", "coverage": areas})
    return made.model_dump(mode="json")


def limit(amount: int, quote: str) -> dict[str, Any]:
    one = {"money": {"amount": amount}, "basis": "per_visit", "evidence": ev(quote)}
    return {"limits_status": "stated", "limits": [one]}


def gp(published: dict[str, Any]) -> dict[str, Any]:
    area: dict[str, Any] = next(a for a in published["coverage"] if a["area"] == "outpatient_gp")
    return area


def test_an_agreed_figure_is_published_unchanged() -> None:
    ours = plan(**limit(20, "€20"))
    published, different = pair.pair(ours, plan(**limit(20, "€20 per visit")))
    assert (published, different) == (ours, [])


def test_a_different_figure_is_left_out_with_both_quotes() -> None:
    published, different = pair.pair(plan(**limit(20, "€20")), plan(**limit(60, "€60")))
    area = gp(published)
    assert different == ["coverage.outpatient_gp.limits_status"]
    assert (area["limits_status"], area["limits"]) == ("differs", [])
    assert [e["quote"] for e in area["limits_evidence"]] == ["€20", "€60"]
    assert area["cost_sharing_status"] == "not_stated"


def test_no_limit_against_silence_is_a_difference() -> None:
    published, _ = pair.pair(plan(limits_status="none", limits_evidence=ev("Full cover")), plan())
    assert gp(published)["limits_status"] == "differs"


def test_when_the_cover_itself_differs_no_figure_is_shown() -> None:
    absent = plan(status="not_stated", evidence=[], other_rows=None)
    for first, second in ((plan(**limit(20, "€20")), absent), (absent, plan(**limit(20, "€20")))):
        published, different = pair.pair(first, second)
        area = gp(published)
        assert (area["status"], area["limits_status"], area["limits"]) == ("differs", "not_stated", [])
        assert different == ["coverage.outpatient_gp.status"]


def test_plan_wide_facts_and_exclusions_that_differ_are_marked() -> None:
    first, second = plan(), plan()
    excess = {"kind": "excess", "money": {"amount": 50}, "member_pct": None, "basis": "per_year"}
    first |= {"general_excess_status": "stated", "general_excess": {**excess, "evidence": ev("€50")}}
    first["exclusions"] = [{"category": c, "evidence": ev(c)} for c in ("cosmetic", "fertility")]
    second["exclusions"] = [{"category": c, "evidence": ev(c)} for c in ("cosmetic", "epidemics")]
    before = copy.deepcopy((first, second))
    published, _ = pair.pair(first, second)
    assert (published["general_excess_status"], published["general_excess"]) == ("differs", None)
    assert published["plan_evidence"]["general_excess"] == ev("€50")
    marks = {e["category"]: e.get("differs", False) for e in published["exclusions"]}
    assert marks == {"cosmetic": False, "fertility": True, "epidemics": True}
    assert (first, second) == before


@pytest.mark.parametrize("path", PLANS, ids=lambda p: p.stem)
def test_published_plans_are_exactly_what_the_two_readings_give(path: Path) -> None:
    """Nobody may edit a published plan by hand, and none may come from a single reading."""
    source = LISTED[path.stem]  # also fails for a plan that is unlisted or held
    texts = [(folder / path.name).read_text(encoding="utf-8") for folder in (pair.CLAUDE, pair.DEEPSEEK)]
    first, second = (to_plan(text, source).model_dump(mode="json") for text in texts)
    assert json.loads(path.read_text(encoding="utf-8")) == pair.pair(first, second)[0]
