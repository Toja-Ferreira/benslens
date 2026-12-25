import re
from typing import Any

import pytest
from pydantic import ValidationError

from app.schema import LLM_FIELDS, AreaCover, CoverageArea, Limit, Plan


def ev(quote: str = "Hospitalização e Cirurgia", page: int = 1) -> list[dict[str, Any]]:
    return [{"page": page, "quote": quote}]


def make_plan(cov: dict[str, Any] | None = None, **kw: Any) -> Plan:
    areas = {a.value: {"area": a.value, "status": "not_stated"} for a in CoverageArea}
    areas.update(cov or {})
    data = dict(
        plan_id="t",
        source_url="https://e.org/a.pdf",
        doc_type="ipid",
        country="PT",
        language="pt",
        insurer="X",
        product_name="Y",
        coverage=list(areas.values()),
    )
    data.update(kw)
    return Plan.model_validate(data)


def covered(area: str, **kw: Any) -> dict[str, Any]:
    return {area: {"area": area, "status": "covered", "evidence": ev(), **kw}}


def test_valid_plan() -> None:
    p = make_plan(
        cov={
            **covered("inpatient", limits_status="none", limits_evidence=ev("Full cover")),
            **covered(
                "dental",
                limits_status="stated",
                limits=[
                    {"money": {"amount": 50}, "basis": "per_visit", "evidence": ev()},
                    {"max_count": 10, "basis": "per_year", "evidence": ev()},
                ],
                cost_sharing_status="stated",
                cost_sharing=[
                    {"kind": "coinsurance", "member_pct": 20, "basis": "per_visit", "evidence": ev()}
                ],
                waiting_status="stated",
                waiting_period_days=270,
                waiting_evidence=ev(),
            ),
        },
        network_model="network",
        plan_evidence={"network_model": ev()},
        general_excess_status="stated",
        general_excess={"kind": "excess", "money": {"amount": 150}, "basis": "per_claim", "evidence": ev()},
    )
    assert len(p.coverage) == len(CoverageArea)
    assert "plan_id" not in LLM_FIELDS and "coverage" in LLM_FIELDS


def test_json_round_trip() -> None:
    share = {"kind": "coinsurance", "member_pct": 12.5, "basis": "per_visit", "evidence": ev()}
    limit = {"money": {"amount": 2000.5}, "basis": "per_year", "evidence": ev()}
    cov = covered(
        "dental", limits_status="stated", limits=[limit], cost_sharing_status="stated", cost_sharing=[share]
    )
    plan = make_plan(cov=cov)
    text = plan.model_dump_json()
    assert '"amount":2000.5' in text and '"member_pct":12.5' in text
    assert Plan.model_validate_json(text) == plan


def test_accepts_irish_table_optional_addon_and_none_slots() -> None:
    addon = {
        "area": "dental",
        "status": "optional_addon",
        "evidence": ev(),
        "limits_status": "none",
        "limits_evidence": ev(),
    }
    plan = make_plan(
        cov={"dental": addon},
        doc_type="table_of_cover",
        country="IE",
        language="en",
        overall_limit_status="none",
        general_excess_status="none",
        plan_evidence={"overall_limit": ev(), "general_excess": ev()},
    )
    assert plan.country == "IE"


LIMIT = {"money": {"amount": 100}, "basis": "per_year", "evidence": ev()}
COPAY = {"kind": "copay_fixed", "money": {"amount": 5}, "basis": "per_visit", "evidence": ev()}
EXCESS = {"kind": "excess", "money": {"amount": 150}, "basis": "per_claim", "evidence": ev()}


@pytest.mark.parametrize(
    "slots",
    [
        {"cost_sharing_status": "none", "cost_sharing_evidence": ev("sem copagamento")},
        {"cost_sharing_status": "stated", "cost_sharing": [COPAY]},
        {"limits_status": "stated", "limits": [LIMIT]},
        {"waiting_status": "none", "waiting_evidence": ev("sem período de carência")},
    ],
)
def test_accepts_area_slot(slots: dict[str, Any]) -> None:
    make_plan(cov=covered("dental", **slots))


@pytest.mark.parametrize(
    "fields",
    [
        {"overall_limit_status": "stated", "overall_annual_limit": LIMIT},
        {"general_excess_status": "stated", "general_excess": EXCESS},
        {"general_waiting_status": "none", "plan_evidence": {"general_waiting": ev()}},
        {
            "general_waiting_status": "stated",
            "general_waiting_period_days": 90,
            "plan_evidence": {"general_waiting": ev()},
        },
    ],
)
def test_accepts_plan_slot(fields: dict[str, Any]) -> None:
    make_plan(**fields)


@pytest.mark.parametrize(
    "name,message,kwargs",
    [
        (
            "empty quote",
            "quote is empty",
            {
                "cov": covered("inpatient")
                | {"inpatient": {"area": "inpatient", "status": "covered", "evidence": ev("   ")}}
            },
        ),
        (
            "quote over 25 words",
            "quote has more than 25 words",
            {
                "cov": {
                    "inpatient": {
                        "area": "inpatient",
                        "status": "covered",
                        "evidence": ev(" ".join(["w"] * 26)),
                    }
                }
            },
        ),
        (
            "string amount",
            "amount must be a JSON number",
            {
                "cov": covered(
                    "dental",
                    limits_status="stated",
                    limits=[{"money": {"amount": "2.000"}, "basis": "per_year", "evidence": ev()}],
                )
            },
        ),
        (
            "money and count in one limit",
            "Limit needs exactly one of money or max_count",
            {
                "cov": covered(
                    "dental",
                    limits_status="stated",
                    limits=[
                        {"money": {"amount": 50}, "max_count": 10, "basis": "per_visit", "evidence": ev()}
                    ],
                )
            },
        ),
        (
            "excluded area with waiting period",
            "maternity: 'excluded' area cannot have limits",
            {
                "cov": {
                    "maternity": {
                        "area": "maternity",
                        "status": "excluded",
                        "evidence": ev(),
                        "waiting_status": "stated",
                        "waiting_period_days": 300,
                        "waiting_evidence": ev(),
                    }
                }
            },
        ),
        (
            "waiting not_stated with evidence",
            "waiting 'not_stated' must have no waiting_evidence",
            {"cov": covered("inpatient", waiting_evidence=ev())},
        ),
        ("table_of_cover in PT", "table_of_cover requires country IE or FR", {"doc_type": "table_of_cover"}),
        (
            "language not matching country",
            "country ES requires language 'es'",
            {"country": "ES", "language": "pt"},
        ),
        (
            "general excess with wrong kind",
            "general_excess must be kind 'excess'",
            {
                "general_excess_status": "stated",
                "general_excess": {
                    "kind": "copay_fixed",
                    "money": {"amount": 1},
                    "basis": "per_claim",
                    "evidence": ev(),
                },
            },
        ),
        (
            "copay with member_pct",
            "copay_fixed needs money only",
            {
                "cov": covered(
                    "dental",
                    cost_sharing_status="stated",
                    cost_sharing=[
                        {"kind": "copay_fixed", "member_pct": 20, "basis": "per_visit", "evidence": ev()}
                    ],
                )
            },
        ),
        (
            "limits none without evidence",
            "limits 'none' needs limits_evidence",
            {"cov": covered("dental", limits_status="none")},
        ),
        (
            "cost sharing none without evidence",
            "cost_sharing 'none' needs cost_sharing_evidence",
            {"cov": covered("dental", cost_sharing_status="none")},
        ),
        (
            "limits evidence without none",
            "limits_evidence is only for status 'none'",
            {"cov": covered("dental", limits_evidence=ev())},
        ),
        (
            "cost sharing evidence without none",
            "cost_sharing_evidence is only for status 'none'",
            {"cov": covered("dental", cost_sharing_evidence=ev())},
        ),
        (
            "overall limit none without evidence",
            "plan_evidence['overall_limit'] is missing",
            {"overall_limit_status": "none"},
        ),
        (
            "general excess none without evidence",
            "plan_evidence['general_excess'] is missing",
            {"general_excess_status": "none"},
        ),
        (
            "overall limit evidence without none",
            "plan_evidence['overall_limit'] given but",
            {"plan_evidence": {"overall_limit": ev()}},
        ),
        (
            "general excess evidence without none",
            "plan_evidence['general_excess'] given but",
            {"plan_evidence": {"general_excess": ev()}},
        ),
        (
            "evidence for unset plan fact",
            "plan_evidence['network_model'] given but",
            {"plan_evidence": {"network_model": ev()}},
        ),
        (
            "covered without evidence",
            "status 'covered' needs evidence",
            {"cov": {"inpatient": {"area": "inpatient", "status": "covered"}}},
        ),
        (
            "stated limits but none given",
            "limits: status 'stated' but no value",
            {"cov": covered("inpatient", limits_status="stated")},
        ),
        (
            "limits given but status none",
            "limits: value given but status is 'none'",
            {
                "cov": covered(
                    "dental",
                    limits_status="none",
                    limits_evidence=ev(),
                    limits=[{"max_count": 3, "basis": "per_year", "evidence": ev()}],
                )
            },
        ),
        (
            "coinsurance without member_pct",
            "coinsurance needs member_pct only",
            {
                "cov": covered(
                    "dental",
                    cost_sharing_status="stated",
                    cost_sharing=[{"kind": "coinsurance", "basis": "per_visit", "evidence": ev()}],
                )
            },
        ),
        (
            "plan fact without evidence",
            "plan_evidence['network_model'] is missing",
            {"network_model": "network"},
        ),
        ("missing areas", "every area must be labelled", {"coverage": []}),
        (
            "overall limit not per_year",
            "overall_annual_limit must have basis per_year",
            {
                "overall_limit_status": "stated",
                "overall_annual_limit": {"money": {"amount": 1}, "basis": "per_visit", "evidence": ev()},
            },
        ),
        (
            "duplicate exclusion category",
            "one Exclusion per category",
            {
                "exclusions": [
                    {"category": "cosmetic", "evidence": ev()},
                    {"category": "cosmetic", "evidence": ev()},
                ]
            },
        ),
        (
            "stated limit with limits_evidence",
            "limits_evidence is only for status 'none'",
            {"cov": covered("dental", limits_status="stated", limits=[LIMIT], limits_evidence=ev())},
        ),
        (
            "stated cost share with cost_sharing_evidence",
            "cost_sharing_evidence is only for status 'none'",
            {
                "cov": covered(
                    "dental",
                    cost_sharing_status="stated",
                    cost_sharing=[COPAY],
                    cost_sharing_evidence=ev(),
                )
            },
        ),
        (
            "stated overall limit with plan_evidence",
            "plan_evidence['overall_limit'] given but",
            {
                "overall_limit_status": "stated",
                "overall_annual_limit": LIMIT,
                "plan_evidence": {"overall_limit": ev()},
            },
        ),
        (
            "stated general excess with plan_evidence",
            "plan_evidence['general_excess'] given but",
            {
                "general_excess_status": "stated",
                "general_excess": EXCESS,
                "plan_evidence": {"general_excess": ev()},
            },
        ),
    ],
)
def test_rejects(name: str, message: str, kwargs: dict[str, Any]) -> None:
    with pytest.raises(ValidationError, match=re.escape(message)):
        make_plan(**kwargs)


@pytest.mark.parametrize("basis", ["per_month", "per_24_months", "per_prescription", "other"])
def test_periods_added_in_rules_v3(basis: str) -> None:
    item = {"money": {"amount": 30}, "basis": basis, "evidence": [{"page": 1, "quote": "q"}]}
    assert Limit.model_validate(item).basis == basis


def test_a_missing_period_is_an_error_not_a_guess() -> None:
    with pytest.raises(ValidationError, match="basis"):
        Limit.model_validate({"money": {"amount": 30}, "evidence": [{"page": 1, "quote": "q"}]})


def test_other_rows_need_cover_and_default_to_not_recorded() -> None:
    row = {"page": 1, "quote": "Psychotherapy: 20 sessions"}
    covered = {"area": "dental", "status": "covered", "evidence": [row]}
    assert AreaCover.model_validate(covered).other_rows is None
    assert AreaCover.model_validate({**covered, "other_rows": []}).other_rows == []
    with pytest.raises(ValidationError, match="other_rows"):
        AreaCover.model_validate({"area": "dental", "status": "not_stated", "other_rows": [row]})
