from test_labelling import dental, limit, plan

import score


def test_perfect_output_scores_full_marks() -> None:
    gold = plan(dental(limit(50)))
    result = score.score([(gold, gold)])
    assert all(c == t for c, t in [*result["areas"].values(), *result["counts"].values()])
    assert "100.0%" in score.report("x", "test", ["d"], result)


def test_wrong_amount_and_invented_cover_are_counted() -> None:
    result = score.score([(plan(dental(limit(50))), plan(dental(limit(60))))])
    assert result["counts"]["Limits and cost shares"] == [0, 1]
    result = score.score([(plan(), plan(dental(limit(50))))])
    assert result["errors"]["invented_cover"] == 1 and result["errors"]["invented_value"] == 1
