from datetime import UTC, datetime
from typing import Any

import trial_tables
from score import split_ids
from trial_tables import FAMILY, SILVER, checks, off_peak, usd


def area(name: str, charges: list[tuple[str, float]], count: int | None = None) -> dict[str, Any]:
    cost = [
        {
            "kind": k,
            "money": None if k == "coinsurance" else {"amount": v},
            "member_pct": v if k == "coinsurance" else None,
        }
        for k, v in charges
    ]
    return {"area": name, "cost_sharing": cost, "limits": [{"max_count": count}] if count else []}


def test_checks_catch_the_known_mistakes_and_a_missing_excess() -> None:
    due = [area(a, [("excess", 1.0)]) for a in ("outpatient_specialist", "dental")]
    good = {"coverage": [area("telemedicine", []), *due]}
    bad = {"coverage": [area("telemedicine", [("coinsurance", 50.0)], 4), *due]}
    assert all(checks(SILVER, good).values())
    assert [k for k, ok in checks(SILVER, bad).items() if not ok] == ["target telemedicine has no 50% x 4"]
    names = ("diagnostics", "therapies", "mental_health", "outpatient_gp", "outpatient_specialist", "dental")
    everywhere = checks(FAMILY, {"coverage": [area(a, [("excess", 125.0)]) for a in names]})
    nowhere = checks(FAMILY, {"coverage": [area(a, []) for a in names]})
    assert [ok for ok in everywhere.values()] == [False] * 3 + [True] * 3
    assert [ok for ok in nowhere.values()] == [True] * 3 + [False] * 3


def test_peak_hours_and_price() -> None:
    assert not off_peak(datetime(2026, 12, 25, 7, tzinfo=UTC))  # Friday
    assert off_peak(datetime(2026, 12, 25, 10, tzinfo=UTC))
    assert off_peak(datetime(2026, 12, 26, 7, tzinfo=UTC))  # Saturday
    used = {"prompt_tokens": 1_000_000, "completion_tokens": 1_000_000, "parsed_pages": 1000}
    assert round(usd(used), 3) == 0.975


def test_stage_two_uses_only_irish_development_documents() -> None:
    ids = {d for _, _, d in trial_tables.jobs(2)}
    assert ids and all(d.startswith("ie_") for d in ids)
    assert not ids & set(split_ids("test"))
