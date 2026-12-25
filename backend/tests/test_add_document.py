import json
from pathlib import Path
from typing import Any

import pytest
import yaml

import add_document
import check_quotes
import download
import label_local
import pair
from app.schema import CoverageArea, Plan
from labelling import sources

DATA = Path(__file__).resolve().parents[2] / "data"
LISTED = yaml.safe_load((DATA / "automatic.yaml").read_text(encoding="utf-8"))
SOURCE = add_document.new_entry("es_x", "https://example.com/x.pdf", "ES", "ipid")


def reply(quote: str) -> str:
    areas: list[dict[str, Any]] = [{"area": a.value, "status": "not_stated"} for a in CoverageArea]
    areas[0] = {"area": "inpatient", "status": "covered", "evidence": [{"page": 1, "quote": quote}]}
    return json.dumps({"insurer": "X", "product_name": "Y", "coverage": areas})


def process(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, quotes: list[str], page: str = "Hospitalización incluida"
) -> tuple[str | None, list[list[dict[str, Any]]]]:
    sent: list[list[dict[str, Any]]] = []

    def chat(base: str, model: str, messages: list[dict[str, Any]], **_: Any) -> str:
        assert not (tmp_path / "es_x.json").exists()  # nothing is saved while a bad quote is being corrected
        sent.append(list(messages))
        return reply(quotes[len(sent) - 1])

    monkeypatch.setattr(check_quotes, "page_texts", lambda _: [page])
    monkeypatch.setattr(label_local, "upload", lambda *_: ["f1"])
    monkeypatch.setattr(label_local, "chat", chat)
    return add_document.process(SOURCE, tmp_path), sent


def test_a_reading_whose_quotes_are_on_the_page_is_saved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    why, sent = process(tmp_path, monkeypatch, ["Hospitalización"])
    assert (why, len(sent)) == (None, 1)
    assert Plan.model_validate_json((tmp_path / "es_x.json").read_text(encoding="utf-8")).plan_id == "es_x"


def test_a_bad_quote_is_sent_back_once_with_its_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    why, sent = process(tmp_path, monkeypatch, ["made up", "Hospitalización"])
    assert (why, len(sent)) == (None, 2)
    assert "made up" in sent[1][-1]["content"]


def test_after_a_second_bad_quote_the_reading_is_kept_but_its_value_is_not_confirmed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Owner's decision of 2026-12-25: no plan is hidden, and a value nobody can check is never shown."""
    why, sent = process(tmp_path, monkeypatch, ["made up", "again"])
    assert (why, len(sent)) == (None, 2)
    assert not (tmp_path / "es_x.error.json").exists()
    text = (tmp_path / "es_x.json").read_text(encoding="utf-8")
    kept = Plan.model_validate_json(text).model_dump(mode="json")
    bad = check_quotes.missing(kept, ["Hospitalización incluida"])
    shown, _ = pair.publish(kept, kept, {}, [list(q) for q in bad])
    assert bad and next(a for a in shown["coverage"] if a["area"] == "inpatient")["status"] == "differs"


def test_a_reply_that_breaks_the_rules_twice_is_still_rejected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    broken = "x " * 30  # quotes have at most 25 words
    why, sent = process(tmp_path, monkeypatch, [broken, broken])
    assert why is not None and len(sent) == 2
    assert not (tmp_path / "es_x.json").exists() and (tmp_path / "es_x.error.json").exists()


def test_a_long_document_is_sent_as_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    sent: list[Any] = []

    def chat(base: str, model: str, messages: list[dict[str, Any]], **_: Any) -> str:
        sent.append(messages[-1]["content"])
        return reply("Hospitalización")

    monkeypatch.setattr(check_quotes, "page_texts", lambda _: ["Hospitalización"] * 21)
    monkeypatch.setattr(label_local, "upload", lambda *_: pytest.fail("DeepSeek takes 20 files at most"))
    monkeypatch.setattr(label_local, "chat", chat)
    assert add_document.process(SOURCE, tmp_path) is None
    assert isinstance(sent[0], str) and "--- PAGE 21 ---" in sent[0]


def test_a_scan_is_rejected_before_anything_is_sent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    why, sent = process(tmp_path, monkeypatch, [], " ")
    assert why is not None and "no readable text" in why and not sent


@pytest.mark.parametrize(
    "entry",
    [
        ("../x", "https://a", "ES", "ipid"),
        ("x", "http://a", "ES", "ipid"),
        ("x", "https://a", "DE", "ipid"),
        ("x", "https://a", "ES", "brochure"),
    ],
)
def test_bad_input_is_refused(entry: tuple[str, str, str, str]) -> None:
    with pytest.raises(ValueError):
        add_document.new_entry(*entry)


def test_holdout_material_is_refused_by_id_and_by_url() -> None:
    held = add_document.reserved(DATA)
    candidate = yaml.safe_load((DATA / "candidates.yaml").read_text(encoding="utf-8"))["holdout"][0]
    for entry in ({**SOURCE, "id": candidate["id"]}, {**SOURCE, "url": candidate["url"]}):
        with pytest.raises(ValueError, match="holdout"):
            add_document.refuse(entry, set(), held)
    with pytest.raises(ValueError, match="already"):
        add_document.refuse(SOURCE, {SOURCE["url"]}, held)
    add_document.refuse(SOURCE, set(), held)


def test_a_refused_document_is_not_listed_downloaded_or_sent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    held = yaml.safe_load((DATA / "candidates.yaml").read_text(encoding="utf-8"))["holdout"][0]
    listing = tmp_path / "automatic.yaml"
    listing.write_text("[]\n", encoding="utf-8")
    monkeypatch.setattr(add_document, "AUTOMATIC", listing)
    monkeypatch.setenv("LLM_API_KEY", "k")
    monkeypatch.setattr(download, "run", lambda *_: pytest.fail("downloaded"))
    assert add_document.main([held["id"], "https://example.com/other.pdf", "ES"]) == 2
    assert "holdout" in capsys.readouterr().out and listing.read_text(encoding="utf-8") == "[]\n"
    assert add_document.main(["only_an_id"]) == 2


def test_nothing_listed_is_reserved_or_already_a_reference_document() -> None:
    known = {s[k] for s in sources().values() for k in ("id", "url")}
    for entry in LISTED:
        add_document.refuse(entry, known, add_document.reserved(DATA))
    assert len({e["id"] for e in LISTED}) == len({e["url"] for e in LISTED}) == len(LISTED)
