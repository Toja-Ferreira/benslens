from typing import Any

from test_labelling import dental, plan

import errors


def item(amount: float, quote: str = "q", basis: str = "per_year") -> dict[str, Any]:
    return {"money": {"amount": amount}, "basis": basis, "evidence": [{"page": 1, "quote": quote}]}


def causes(gold: dict[str, Any], pred: dict[str, Any]) -> list[str]:
    return [row[4] for row in errors.find("d", gold, pred)]


def test_identical_output_has_no_misses() -> None:
    gold = plan(dental(item(50)))
    assert errors.find("d", gold, gold) == []


def test_other_amount_from_the_same_quote_is_a_wrong_amount() -> None:
    assert causes(plan(dental(item(50))), plan(dental(item(60)))) == ["wrong amount"]


def test_other_amount_from_another_quote_is_a_wrong_row() -> None:
    assert causes(plan(dental(item(50, "eye test"))), plan(dental(item(150, "glasses")))) == ["wrong row"]


def test_same_amount_with_another_basis_is_a_wrong_period() -> None:
    gold, pred = plan(dental(item(20, basis="per_visit"))), plan(dental(item(20, basis="per_claim")))
    assert causes(gold, pred) == ["wrong period"]


def test_a_none_status_left_unstated_is_missed_and_the_reverse_is_invented() -> None:
    evidence = [{"page": 1, "quote": "Full cover"}]
    none = plan({"dental": {"limits_status": "none", "limits_evidence": evidence}})
    unstated = plan({"dental": {"limits_status": "not_stated"}})
    assert causes(none, unstated) == ["missed"]
    assert causes(unstated, none) == ["invented"]


def test_report_counts_every_cause() -> None:
    rows = errors.find("d", plan(dental(item(50))), plan(dental(item(60))))
    text = errors.report("x", "test", ["d"], rows)
    assert "| wrong amount | 1 |" in text and "| total | 1 |" in text
