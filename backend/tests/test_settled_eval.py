import json
from typing import Any

import pytest

import settled_eval
from compare import flatten, load
from labelling import ROOT
from score import split_ids

DOC = "pt_tranquilidade_saude_empresas"


def plans() -> tuple[Any, Any, Any]:
    gold = json.loads((ROOT / "data" / "gold" / f"{DOC}.json").read_text(encoding="utf-8"))
    return gold, load("claude", DOC), load("deepseek-files-eval", DOC)


def test_taking_one_reading_everywhere_scores_as_that_reading() -> None:
    gold, claude, deepseek = plans()
    names = settled_eval.disputes(claude, deepseek)
    assert names
    for take in ("claude", "deepseek"):
        row = settled_eval.tally(gold, claude, deepseek, {n: {"take": take} for n in names})
        assert row["right"] == row[f"{take}_right"] and row["open"] == 0
    row = settled_eval.tally(gold, claude, deepseek, {n: {"take": "open"} for n in names})
    assert row["right"] == 0 and row["open"] == row["figures"]


def test_a_value_neither_reading_has_is_scored() -> None:
    _, claude, deepseek = plans()
    slot = {"take": "neither", "value": {"status": "stated", "items": [{"money": 7, "basis": "per_visit"}]}}
    area = {"take": "neither", "value": {"status": "covered", "waiting": {"status": "stated", "days": 60}}}
    out = flatten(settled_eval.settle(claude, deepseek, {"dental.limits": slot, "optical": area}))
    assert out["coverage.dental.limits"].value == [{"basis": "per_visit", "money": 7}]
    assert (out["coverage.optical.status"].value, out["coverage.optical.waiting_period_days"].value) == (
        "covered",
        60,
    )
    with pytest.raises(ValueError, match="unknown decision"):
        settled_eval.settle(claude, deepseek, {"dental": {"take": "maybe"}})


def test_every_development_document_has_both_readings() -> None:
    assert all(load("claude", d) and load("deepseek-files-eval", d) for d in split_ids("dev"))
