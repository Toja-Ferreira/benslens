import csv
import json
import random
from pathlib import Path
from typing import Any

import pytest

import check_sheet

E1 = [{"page": 2, "quote": "até 50 €"}]


def plan(country: str, n: int) -> dict[str, Any]:
    area = {
        "area": "dental",
        "status": "covered",
        "evidence": E1,
        "limits": [{"money": {"amount": 50.0}, "max_count": None, "basis": "per_year", "evidence": E1}],
        "limits_status": "stated",
        "limits_evidence": [],
        "cost_sharing": [],
        "cost_sharing_status": "none",
        "cost_sharing_evidence": E1,
        "waiting_status": "differs",
        "waiting_period_days": None,
        "waiting_evidence": E1,
    }
    silent = {**area, "status": "differs", "limits": [], "limits_status": "not_stated"}
    silent["cost_sharing_status"] = "not_stated"
    return {
        "country": country,
        "insurer": "X",
        "product_name": f"P{n}",
        "source_url": f"https://a/{country}{n}.pdf",
        "coverage": [area, silent],
    }


def test_only_shown_values_are_asked_about() -> None:
    rows = check_sheet.plan_rows(plan("PT", 1))
    assert [(r["o que verificar"], r["valor"]) for r in rows] == [
        ("estado", "coberto"),
        ("limite", "50 EUR (por ano)"),
        ("o que a pessoa paga", "nenhum: o documento diz isso"),
    ]
    assert rows[0]["ligação"] == "https://a/PT1.pdf#page=2"


def test_every_plan_gets_a_turn_before_any_gets_two() -> None:
    rows = [r for n in range(3) for r in check_sheet.plan_rows(plan("PT", n))]
    picked = check_sheet.pick(rows, 3, random.Random(1))
    assert len({r["plano"] for r in picked}) == 3
    with pytest.raises(ValueError, match="needed"):
        check_sheet.pick(rows, 10, random.Random(1))


def test_the_sheet_has_50_rows_portugal_first_and_no_verdicts() -> None:
    plans = [plan(c, n) for c in check_sheet.PLAN for n in range(15)]
    folder = Path(__file__).resolve().parents[2] / "data" / "baseline"
    public = {c: json.loads((folder / f"{c}.json").read_text(encoding="utf-8")) for c in check_sheet.PUBLIC}
    rows = check_sheet.build(plans, public)
    assert len(rows) == 50 and rows == check_sheet.build(plans, public)
    assert {r["país"] for r in rows[:36]} == {"PT"}
    assert sum(r["o que verificar"] != "estado" for r in rows[:30]) == 15
    assert not any("certo / errado" in r or "notas" in r for r in rows)


def test_a_sheet_that_may_hold_answers_is_not_replaced(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    sheet = tmp_path / "sheet.csv"
    sheet.write_text("mine")
    monkeypatch.setattr(check_sheet, "OUT", sheet)
    assert check_sheet.main([]) == 1 and sheet.read_text() == "mine"


def test_added_rows_follow_the_ones_there_and_change_none(tmp_path: Path) -> None:
    sheet = tmp_path / "sheet.csv"
    answered = "1,PT,Meu plano,,,,,,https://a/old.pdf#page=1,certo,vi eu"
    before = "\ufeff" + ",".join(check_sheet.HEAD) + "\r\n" + answered
    sheet.write_text(before, encoding="utf-8", newline="")  # saved without a last line break
    rows = check_sheet.extra([plan("PT", n) for n in range(4)], 4)
    assert len({r["plano"] for r in rows if r["o que verificar"] == "estado"}) == 2
    check_sheet.append(sheet, rows)
    text = sheet.read_bytes().decode("utf-8")
    assert text.startswith(before + "\r\n2,PT,X: P")
    with sheet.open(encoding="utf-8-sig", newline="") as file:
        read = list(csv.DictReader(file))
    assert [r["n"] for r in read] == ["1", "2", "3", "4", "5"]
    assert [r["certo / errado"] for r in read] == ["certo", "", "", "", ""]
    with pytest.raises(ValueError, match="already"):
        check_sheet.append(sheet, rows)
