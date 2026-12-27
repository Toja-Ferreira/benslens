import copy
import json
from pathlib import Path
from typing import Any

import pytest
import yaml

import check_quotes
import pair
from app.schema import CoverageArea, Plan
from labelling import AUTOMATIC, to_plan

LISTED = {e["id"]: e for e in yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8"))}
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


def test_values_that_cannot_be_confirmed_are_left_out_even_if_agreed() -> None:
    both = plan(**limit(20, "€20"))
    out, different = pair.publish(both, both, {"unconfirmed": ["limits", "waiting"], "flags": ["tariff"]}, [])
    area = gp(out)
    assert (area["limits_status"], area["limits"], area["waiting_status"]) == ("differs", [], "differs")
    assert [e["quote"] for e in area["limits_evidence"]] == ["€20"]
    assert (area["status"], area["cost_sharing_status"], different) == ("covered", "not_stated", [])
    silent = next(a for a in out["coverage"] if a["area"] == "dental")
    assert (silent["status"], silent["limits_status"]) == ("not_stated", "not_stated")
    assert out["flags"] == ["tariff"]


def test_a_value_with_an_uncheckable_quote_is_not_confirmed_and_not_called_silence() -> None:
    both = plan(**limit(20, "garbled"))
    both |= {"territorial_scope": "worldwide", "plan_evidence": {"territorial_scope": ev("lost")}}
    both["exclusions"] = [{"category": "cosmetic", "evidence": ev("gone")}]
    before = copy.deepcopy(both)
    out, _ = pair.publish(both, both, {}, [[1, "garbled"], [1, "lost"], [1, "gone"]])
    assert (gp(out)["status"], gp(out)["limits_status"], gp(out)["limits"]) == ("covered", "differs", [])
    assert (out["territorial_scope"], out["flags"]) == ("differs", ["no_quotes"])
    assert out["exclusions"] == [{"category": "cosmetic", "evidence": [], "differs": True}]
    assert gp(pair.publish(both, both, {}, [[1, "GP"]])[0])["status"] == "differs"
    assert both == before


def test_the_list_can_leave_out_an_area_or_give_a_better_quote() -> None:
    both = plan(**limit(20, "€20"))
    quote = {"evidence": {"outpatient_gp.evidence": [[3, "better"]]}}
    out, _ = pair.publish(both, both, quote, [])
    assert (gp(out)["status"], gp(out)["evidence"]) == ("covered", [{"page": 3, "quote": "better"}])
    out, _ = pair.publish(both, both, {"unconfirmed": ["outpatient_gp"]}, [])
    assert (gp(out)["status"], gp(out)["limits_status"], gp(out)["limits"]) == ("differs", "not_stated", [])
    with pytest.raises(KeyError):
        pair.publish(both, both, {"unconfirmed": ["no_such_area"]}, [])


def test_the_list_can_name_the_one_product_shown() -> None:
    assert pair.publish(plan(), plan(), {"product_name": "Light"}, [])[0]["product_name"] == "Light"
    assert pair.publish(plan(), plan(), {}, [])[0]["product_name"] == "Y"


@pytest.mark.parametrize("path", PLANS, ids=lambda p: p.stem)
def test_an_exclusion_shows_only_with_a_quote_chosen_for_the_whole_plan(path: Path) -> None:
    """Both models took an exclusion from one cover for one of the whole plan, so each is read by itself."""
    chosen = LISTED[path.stem].get("evidence", {})
    for area in json.loads(path.read_text(encoding="utf-8"))["coverage"]:
        assert area["status"] != "excluded" or f"{area['area']}.evidence" in chosen, area["area"]


@pytest.mark.parametrize("path", PLANS, ids=lambda p: p.stem)
def test_a_reimbursement_share_is_not_shown_as_the_charge_for_all_care(path: Path) -> None:
    """The mistake both models made in four Spanish plans that have a network and reimbursement.
    It catches the wording, not every case: Acunsa's quote does not say "reembolso"."""
    published = json.loads(path.read_text(encoding="utf-8"))
    if path.stem == "es_mutuaterrassa_salut_plus":
        return  # right there: the document marks psychology and speech therapy "exclusivamente por reembolso"
    if published["network_model"] == "mixed":
        shares = [c for a in published["coverage"] for c in a["cost_sharing"] if c["member_pct"]]
        assert not [q for _, q in check_quotes.quotes(shares) if "reembolso" in q.casefold()]


@pytest.mark.parametrize("path", PLANS, ids=lambda p: p.stem)
def test_published_plans_are_exactly_what_the_two_readings_give(path: Path) -> None:
    """Nobody may edit a published plan by hand, and none may come from a single reading."""
    source = LISTED[path.stem]  # also fails for a plan that is unlisted
    texts = [(folder / path.name).read_text(encoding="utf-8") for folder in (pair.CLAUDE, pair.DEEPSEEK)]
    first, second = (to_plan(text, source).model_dump(mode="json") for text in texts)
    published = json.loads(path.read_text(encoding="utf-8"))
    bad = published["uncheckable"]  # make check-quotes compares these with the PDFs
    assert published == pair.publish(first, second, source, bad)[0]
    shown = {(e[0], e[1]) for e in check_quotes.quotes(published)}
    assert not shown & {(page, quote) for page, quote in bad}
