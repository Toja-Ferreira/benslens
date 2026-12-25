from typing import Any

import pytest

import consensus
from compare import load
from score import split_ids


def reading(days: int | None) -> dict[str, Any]:
    plan = load("deepseek-eval", split_ids("test")[0])
    assert plan
    for area in plan["coverage"]:
        area["limits"], area["cost_sharing"] = [], []
        area["waiting_period_days"] = days if area["area"] == "maternity" else None
    return plan


@pytest.mark.parametrize(
    ("gold", "first", "second", "expected"),
    [
        (240, 240, 240, (1, 0, 0, 1, 0)),
        (240, 240, 300, (1, 0, 1, 0, 0)),
        (240, 300, 300, (1, 1, 1, 1, 1)),
        (240, None, None, (1, 1, 1, 1, 1)),  # both missed it: agreed, and wrong
        (None, None, None, (0, 0, 0, 0, 0)),
    ],
)
def test_tally(gold: Any, first: Any, second: Any, expected: tuple[int, ...]) -> None:
    counts = consensus.tally(reading(gold), reading(first), reading(second))
    assert tuple(counts[k] for k in consensus.KEYS) == expected


def test_one_document_that_carries_the_result_is_named() -> None:
    good = dict(zip(consensus.KEYS, (10, 4, 4, 9, 0), strict=True))
    poor = dict(zip(consensus.KEYS, (10, 1, 1, 9, 2), strict=True))
    text = consensus.report("a", "b", "dev", {"good": good, "poor": poor})
    assert "fails without good" in text


def test_witness_counts_only_figures_the_pair_agrees_on() -> None:
    assert consensus.seconded(reading(240), reading(240), reading(240)) == [1, 1, 0, 0, 0]
    assert consensus.seconded(reading(240), reading(240), reading(None)) == [0, 1, 0, 0, 0]
    assert consensus.seconded(reading(240), reading(300), reading(240)) == [0, 0, 1, 0, 0]
    assert consensus.seconded(reading(None), reading(None), reading(240)) == [0] * 5
    rows = {"d": dict(zip(consensus.KEYS, (1, 0, 0, 1, 0), strict=True))}
    text = consensus.report("a", "claude", "dev", rows, ("w", {"d": [1, 2, 0, 0, 0]}))
    assert "1 of 2 agreed figures (50%)" in text
    assert "not a fair score" in text


def test_refuses_a_labeller_that_helped_write_the_references(capsys: pytest.CaptureFixture[str]) -> None:
    assert consensus.main(["claude", "deepseek-eval"]) == 1
    assert consensus.main(["a", "b", "--split=holdout-v3"]) == 2
