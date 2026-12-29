import copy
import hashlib
import json
from pathlib import Path
from typing import Any

import pytest
import yaml

import check_quotes
import pair
from app.schema import CoverageArea, Plan
from compare import SLOTS
from labelling import AUTOMATIC, to_plan

SETTLED: dict[str, dict[str, Any]] = yaml.safe_load(pair.SETTLED.read_text(encoding="utf-8"))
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


def test_what_the_models_differ_on_can_be_settled_and_is_marked() -> None:
    first, second = plan(**limit(20, "€20")), plan(**limit(60, "€60"))
    out, _ = pair.publish(first, second, {}, [], {"values": {"outpatient_gp.limits": "deepseek"}})
    assert (gp(out)["limits_status"], gp(out)["limits"]) == ("stated", gp(second)["limits"])
    assert (gp(out)["status"], gp(out)["limits_evidence"], out["settled"]) == (
        "covered",
        [],
        ["outpatient_gp.limits"],
    )
    absent = plan(status="not_stated", evidence=[], other_rows=None)
    choice = {"take": "claude", "limit": 30, "quotes": [[2, "up to €30"]]}
    out, _ = pair.publish(plan(), absent, {}, [], {"values": {"outpatient_gp": choice}})
    assert (gp(out)["status"], gp(out)["limits"][0]["money"]["amount"]) == ("covered", 30)
    assert gp(out)["evidence"] == gp(out)["limits"][0]["evidence"] == [{"page": 2, "quote": "up to €30"}]
    quotes = [[2, "Not this"]]
    for take, evidence in (("excluded", [{"page": 2, "quote": "Not this"}]), ("not_stated", [])):
        one = {"take": take, "quotes": quotes} if evidence else take
        out, _ = pair.publish(first, absent, {}, [], {"values": {"outpatient_gp": one}})
        assert (gp(out)["status"], gp(out)["evidence"], gp(out)["limits"]) == (take, evidence, [])
    silent = {"take": "claude", "silent": ["limits"]}
    out, _ = pair.publish(first, absent, {}, [], {"values": {"outpatient_gp": silent}})
    assert (gp(out)["status"], gp(out)["limits_status"], gp(out)["limits"]) == ("covered", "not_stated", [])


def test_what_the_document_leaves_open_keeps_no_value_and_gets_a_reason() -> None:
    why = ["Não diz.", "It does not say."]
    settled = {"values": {"outpatient_gp.limits": {"why": why}}}
    out, _ = pair.publish(plan(**limit(20, "€20")), plan(), {}, [], settled)
    assert (gp(out)["limits_status"], out["settled"]) == ("differs", [])
    assert out["reasons"] == {"outpatient_gp.limits": why}


def test_one_part_of_an_area_can_be_reopened_and_settled_with_what_neither_reading_has() -> None:
    both, source = plan(**limit(20, "€20")), {"unconfirmed": ["outpatient_gp.limits"]}
    name, quotes = "outpatient_gp.limits", [[1, "no limit"]]
    assert gp(pair.publish(both, both, source, [])[0])["limits_status"] == "differs"
    out, _ = pair.publish(both, both, source, [], {"values": {name: {"take": "none", "quotes": quotes}}})
    assert (gp(out)["limits_status"], gp(out)["limits"]) == ("none", [])
    assert (gp(out)["limits_evidence"], gp(out)["evidence"]) == (ev("no limit"), ev("GP"))
    out, _ = pair.publish(both, both, source, [], {"values": {name: "not_stated"}})
    assert (gp(out)["limits_status"], gp(out)["limits_evidence"]) == ("not_stated", [])
    for wrong in ("none", "covered", {"take": "not_stated", "quotes": quotes}):
        with pytest.raises(ValueError, match=r"needs quotes|cannot be"):
            pair.publish(both, both, source, [], {"values": {name: wrong}})


def test_a_plan_wide_amount_can_be_reopened_and_settled() -> None:
    first, name = plan(), "overall_annual_limit"
    money = {"amount": 9, "currency": "EUR"}
    first[name] = {"money": money, "max_count": None, "basis": "per_year", "evidence": ev("€9")}
    first["overall_limit_status"] = "stated"
    source = {"unconfirmed": [name]}
    assert pair.publish(first, first, source, [])[0]["overall_limit_status"] == "differs"
    for take, status in (("not_stated", "not_stated"), ("claude", "stated")):
        out, _ = pair.publish(first, first, source, [], {"values": {name: take}})
        assert (out["overall_limit_status"], out[name], out["settled"]) == (
            status,
            first[name] if take == "claude" else None,
            [name],
        )


def test_a_confirmed_value_cannot_be_settled() -> None:
    both = plan(**limit(20, "€20"))
    for name in ("outpatient_gp", "outpatient_gp.limits", "territorial_scope"):
        with pytest.raises(ValueError, match="already confirmed"):
            pair.publish(both, both, {}, [], {"values": {name: "claude"}})


def test_decisions_hold_only_for_the_document_they_were_made_from() -> None:
    settled = {"pdf": hashlib.sha256(b"old").hexdigest()[:12], "values": {}}
    assert pair.still_valid(settled, b"old") == settled
    assert pair.still_valid(settled, b"new") == pair.still_valid({}, b"new") == {}
    manifest = json.loads(AUTOMATIC.with_suffix(".manifest.json").read_text(encoding="utf-8"))
    now = {e["id"]: e["sha256"] for e in manifest}
    assert not [i for i, s in SETTLED.items() if not now[i].startswith(s["pdf"])]


def test_a_quote_seen_on_a_picture_of_the_page_counts_and_is_listed() -> None:
    both, bad = plan(**limit(20, "garbled")), [[1, "garbled"]]
    out, _ = pair.publish(both, both, {}, bad, {"seen": bad})
    assert (gp(out)["limits"], out["seen"], out["uncheckable"]) == (gp(both)["limits"], bad, [])
    assert out["flags"] == ["seen"]
    with pytest.raises(ValueError, match="no need"):
        pair.publish(both, both, {}, [], {"seen": bad})
    with pytest.raises(ValueError, match="nobody can check"):
        pair.publish(both, both, {}, bad, {"values": {"outpatient_gp.limits": "claude"}})


@pytest.mark.parametrize("path", [p for p in PLANS if not p.stem.startswith("ie_")], ids=lambda p: p.stem)
def test_every_unconfirmed_value_outside_ireland_says_why(path: Path) -> None:
    published = json.loads(path.read_text(encoding="utf-8"))
    names = [k for k in ("network_model", "territorial_scope") if published[k] == "differs"]
    names += [v for k, v in pair.PLAN_SLOTS.items() if published[k] == "differs"]
    names += [f"exclusions.{e['category']}" for e in published["exclusions"] if e.get("differs")]
    for area in published["coverage"]:
        names += [area["area"]] if area["status"] == "differs" else []
        names += [f"{area['area']}.{s.removesuffix('_status')}" for s in SLOTS if area[s] == "differs"]
    assert sorted(names) == sorted(published["reasons"])
    assert all(len(why) == 2 and all(why) for why in published["reasons"].values())


@pytest.mark.parametrize("path", PLANS, ids=lambda p: p.stem)
def test_an_exclusion_shows_only_with_a_quote_chosen_for_the_whole_plan(path: Path) -> None:
    """Both models took an exclusion from one cover for one of the whole plan, so each is read by itself."""
    values = SETTLED.get(path.stem, {}).get("values", {})
    chosen = {*LISTED[path.stem].get("evidence", {})}
    chosen |= {f"{name}.evidence" for name, c in values.items() if isinstance(c, dict) and c.get("quotes")}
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
    """Nobody may edit a published plan by hand. A value comes from both readings or settled.yaml."""
    source = LISTED[path.stem]  # also fails for a plan that is unlisted
    texts = [(folder / path.name).read_text(encoding="utf-8") for folder in (pair.CLAUDE, pair.DEEPSEEK)]
    first, second = (to_plan(text, source).model_dump(mode="json") for text in texts)
    published = json.loads(path.read_text(encoding="utf-8"))
    bad = published["uncheckable"]  # make check-quotes compares these with the PDFs
    settled = SETTLED.get(path.stem)
    assert published == pair.publish(first, second, source, bad + published["seen"], settled)[0]
    shown = {(e[0], e[1]) for e in check_quotes.quotes(published)}
    assert not shown & {(page, quote) for page, quote in bad}
