import json
from datetime import date
from pathlib import Path

import pytest
import yaml

import document_dates
from labelling import AUTOMATIC, sources


def test_the_committed_dates_belong_to_shown_plans() -> None:
    dates = json.loads(document_dates.OUT.read_text(encoding="utf-8"))
    shown = {*sources(), *(e["id"] for e in yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8")))}
    assert dates and set(dates) <= shown
    assert all(date(2000, 1, 1) < date.fromisoformat(d) for d in dates.values())


def test_a_file_without_a_date_is_left_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    listing = tmp_path / "automatic.yaml"
    listing.write_text("[{id: a}, {id: b}]", encoding="utf-8")
    monkeypatch.setattr(document_dates, "AUTOMATIC", listing)
    monkeypatch.setattr(document_dates, "sources", lambda: {})
    monkeypatch.setattr(document_dates, "pdf_path", Path)
    monkeypatch.setattr(document_dates, "document_date", lambda p: "2020-01-02" if p.name == "a" else None)
    monkeypatch.setattr(document_dates, "OUT", tmp_path / "dates.json")
    assert document_dates.main() == 0
    assert json.loads((tmp_path / "dates.json").read_text(encoding="utf-8")) == {"a": "2020-01-02"}
