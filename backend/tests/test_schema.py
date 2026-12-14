from typing import Any

import pytest
from pydantic import ValidationError

from app.schema import LLM_FIELDS, CoverageArea, Plan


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


@pytest.mark.parametrize(
    "name,kwargs",
    [
        (
            "empty quote",
            {
                "cov": covered("inpatient")
                | {"inpatient": {"area": "inpatient", "status": "covered", "evidence": ev("   ")}}
            },
        ),
        (
            "quote over 25 words",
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
        ("waiting not_stated with evidence", {"cov": covered("inpatient", waiting_evidence=ev())}),
        ("table_of_cover outside IE", {"doc_type": "table_of_cover"}),
        ("language not matching country", {"country": "ES", "language": "pt"}),
        (
            "general excess with wrong kind",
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
        ("limits none without evidence", {"cov": covered("dental", limits_status="none")}),
        ("cost sharing none without evidence", {"cov": covered("dental", cost_sharing_status="none")}),
        ("limits evidence without none", {"cov": covered("dental", limits_evidence=ev())}),
        ("cost sharing evidence without none", {"cov": covered("dental", cost_sharing_evidence=ev())}),
        ("overall limit none without evidence", {"overall_limit_status": "none"}),
        ("general excess none without evidence", {"general_excess_status": "none"}),
        ("overall limit evidence without none", {"plan_evidence": {"overall_limit": ev()}}),
        ("general excess evidence without none", {"plan_evidence": {"general_excess": ev()}}),
        ("evidence for unset plan fact", {"plan_evidence": {"network_model": ev()}}),
        ("covered without evidence", {"cov": {"inpatient": {"area": "inpatient", "status": "covered"}}}),
        ("stated limits but none given", {"cov": covered("inpatient", limits_status="stated")}),
        (
            "limits given but status none",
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
            {
                "cov": covered(
                    "dental",
                    cost_sharing_status="stated",
                    cost_sharing=[{"kind": "coinsurance", "basis": "per_visit", "evidence": ev()}],
                )
            },
        ),
        ("plan fact without evidence", {"network_model": "network"}),
        ("missing areas", {"coverage": []}),
        (
            "overall limit not per_year",
            {
                "overall_limit_status": "stated",
                "overall_annual_limit": {"money": {"amount": 1}, "basis": "per_visit", "evidence": ev()},
            },
        ),
        (
            "duplicate exclusion category",
            {
                "exclusions": [
                    {"category": "cosmetic", "evidence": ev()},
                    {"category": "cosmetic", "evidence": ev()},
                ]
            },
        ),
    ],
)
def test_rejects(name: str, kwargs: dict[str, Any]) -> None:
    with pytest.raises(ValidationError):
        make_plan(**kwargs)
