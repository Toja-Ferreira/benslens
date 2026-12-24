from pathlib import Path
from typing import Any

import pytest
from test_labelling import SOURCE, dental, limit, plan, reply

import score
from labelling import RULES, to_plan


def test_perfect_output_scores_full_marks() -> None:
    gold = plan(dental(limit(50)))
    result = score.score([(gold, gold)])
    assert all(c == t for c, t in [*result["areas"].values(), *result["counts"].values()])
    assert "100.0%" in score.report("x", "test", ["d"], result, score.ranges([(gold, gold)]), "v2")


def test_wrong_amount_and_invented_cover_are_counted() -> None:
    result = score.score([(plan(dental(limit(50))), plan(dental(limit(60))))])
    assert result["counts"]["Limits and cost shares"] == [0, 1]
    result = score.score([(plan(), plan(dental(limit(50))))])
    assert result["errors"]["invented_cover"] == 1 and result["errors"]["invented_value"] == 1


def stamped(sha: str | None) -> dict[str, Any]:
    return to_plan(reply(), SOURCE, stamp=sha).model_dump(mode="json")


def test_gold_and_output_must_share_known_rules() -> None:
    v2, v3 = list(RULES)[:2]
    assert score.rules_problems([(stamped(v2), stamped(v2))]) == []
    assert score.rules_problems([(stamped(v2), stamped(v3))]) == ["t: gold v2, output v3"]
    assert score.rules_problems([(stamped(None), stamped(None))]) == ["t: gold unknown, output unknown"]


def test_a_labeller_that_wrote_the_gold_is_not_independent() -> None:
    result = score.score([(plan(), plan())])
    for name, words in (("claude", "**no**"), ("local", "**no**"), ("gemini-flash-eval", "yes")):
        assert f"Independent: {words}" in score.report(name, "test", ["d"], result, {}, "v2")


def test_the_spread_between_documents_is_shown() -> None:
    good, bad = plan(dental(limit(50))), plan(dental(limit(60)))
    assert score.ranges([(good, good), (good, bad)])["Limits and cost shares"] == "0% to 100%"


def test_no_score_without_a_holdout_or_for_a_labeller_that_wrote_the_gold(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(score, "ROOT", tmp_path)
    assert score.main(["gemini", "--split=holdout-v3"]) == 1
    assert "docs/holdout-v3.md" in capsys.readouterr().out
    (tmp_path / "data" / "splits").mkdir(parents=True)
    (tmp_path / "data" / "splits" / "holdout-v3.txt").write_text("t\n")
    assert score.main(["claude", "--split=holdout-v3"]) == 1
    assert "helped write the gold" in capsys.readouterr().out
