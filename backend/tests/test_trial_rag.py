import json

import pytest

import trial_rag
from app.schema import CoverageArea
from labelling import ROOT


def test_a_piece_carries_the_headings_above_it() -> None:
    lines = [
        ("Que riscos são", 11.0, False),
        ("segurados?", 11.0, False),
        ("Opção A", 9.0, False),
        ("Hospitalização - € 20.000,00;", 9.0, False),
        ("Coberturas opcionais", 9.0, False),
        ("Estomatologia - € 250,00;", 9.0, False),
        ("Que riscos não são segurados?", 11.0, False),
        ("Doenças ou acidentes pré-existentes, e tudo o que delas resulte.", 9.0, False),
    ]
    assert trial_rag.section_pieces(lines) == [
        "[Que riscos são segurados? > Opção A]\nHospitalização - € 20.000,00;",
        "[Que riscos são segurados? > Coberturas opcionais]\nEstomatologia - € 250,00;",
        "[Que riscos não são segurados?]\nDoenças ou acidentes pré-existentes, e tudo o que delas resulte.",
    ]


def test_fixed_pieces_overlap_and_lose_nothing() -> None:
    text = "".join(str(i % 10) for i in range(2500))
    pieces = trial_rag.simple_pieces([text])
    assert [len(p) for p in pieces] == [1000, 1000, 900]
    assert pieces[0] + pieces[1][200:] + pieces[2][200:] == text


def test_an_answer_must_have_the_asked_shape() -> None:
    empty = {"status": "not_stated", "items": []}
    good = {
        "status": "covered",
        "limits": empty,
        "cost_sharing": empty,
        "waiting": {"status": "stated", "days": 60},
    }
    assert trial_rag.parse(f"```json\n{json.dumps(good)}\n```")["waiting_period_days"] == 60
    for bad in (
        {**good, "status": "maybe"},
        {**good, "limits": {"status": "stated", "items": []}},
        {"status": 1},
    ):
        with pytest.raises(ValueError):
            trial_rag.parse(json.dumps(bad))
    with pytest.raises(ValueError):
        trial_rag.parse("no JSON here")


def test_the_known_answer_scores_as_right_and_no_answer_as_wrong() -> None:
    plan = json.loads((ROOT / "data" / "gold" / "pt_medis_pme.json").read_text(encoding="utf-8"))
    area = next(a for a in plan["coverage"] if a["area"] == "inpatient")
    points = trial_rag.right(area, {"whole": area, "simple": None, "sections": {**area, "limits": []}})
    assert points["status"] == {"whole": True, "simple": False, "sections": True}
    assert points["limits"] == {"whole": True, "simple": False, "sections": False}


def test_luck_explains_an_even_split_but_not_a_lopsided_one() -> None:
    assert trial_rag.chance(5, 5) == 1 and trial_rag.chance(0, 0) == 1
    assert trial_rag.chance(0, 6) == pytest.approx(0.03125)


def test_all_fifteen_benefits_are_asked_about() -> None:
    line = "- `{}`: a / b / c"
    text = "\n".join(line.format(area.value) for area in CoverageArea)
    assert len(trial_rag.cues(text + "\n- `other`: x / y")) == 15
