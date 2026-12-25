import json
from pathlib import Path
from typing import Any

import pytest
import yaml

import add_document
import check_quotes
import download
import label_local
from app.schema import CoverageArea, Plan
from labelling import sources

DATA = Path(__file__).resolve().parents[2] / "data"
LISTED = yaml.safe_load((DATA / "automatic.yaml").read_text(encoding="utf-8"))
PLANS = sorted(p for p in add_document.OUT.glob("*.json") if not p.name.endswith(".error.json"))
SOURCE = add_document.new_entry("es_x", "https://example.com/x.pdf", "ES", "ipid")


def reply(quote: str) -> dict[str, Any]:
    areas: list[dict[str, Any]] = [{"area": a.value, "status": "not_stated"} for a in CoverageArea]
    areas[0] = {"area": "inpatient", "status": "covered", "evidence": [{"page": 1, "quote": quote}]}
    text = json.dumps({"insurer": "X", "product_name": "Y", "coverage": areas})
    return {"candidates": [{"content": {"role": "model", "parts": [{"text": text}]}}]}


def process(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, quotes: list[str], pages: list[str]
) -> tuple[str | None, list[dict[str, Any]]]:
    (tmp_path / "x.pdf").write_bytes(b"%PDF-")
    monkeypatch.setattr(check_quotes, "page_texts", lambda _: pages)
    monkeypatch.setattr(add_document, "pdf_path", lambda _: tmp_path / "x.pdf")
    sent: list[dict[str, Any]] = []

    def post(body: dict[str, Any]) -> dict[str, Any]:
        sent.append(json.loads(json.dumps(body)))
        return reply(quotes[len(sent) - 1])

    return add_document.process(SOURCE, "m", post, tmp_path), sent


def test_a_plan_whose_quotes_are_on_the_page_is_published(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    why, sent = process(tmp_path, monkeypatch, ["Hospitalización"], ["Hospitalización incluida"])
    assert (why, len(sent)) == (None, 1)
    assert Plan.model_validate_json((tmp_path / "es_x.json").read_text(encoding="utf-8")).plan_id == "es_x"


def test_a_bad_quote_is_sent_back_once_with_its_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    why, sent = process(tmp_path, monkeypatch, ["made up", "Hospitalización"], ["Hospitalización incluida"])
    assert (why, len(sent)) == (None, 2)
    assert "made up" in sent[1]["contents"][-1]["parts"][0]["text"]


def test_a_second_bad_quote_rejects_the_document(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    why, sent = process(tmp_path, monkeypatch, ["made up", "again"], ["Hospitalización incluida"])
    assert why is not None and "again" in why and len(sent) == 2
    assert not (tmp_path / "es_x.json").exists() and (tmp_path / "es_x.error.json").exists()


def test_deepseek_never_publishes_a_plan_with_a_bad_quote(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    replies = ["made up", "Hospitalización"]
    published: list[bool] = []

    def chat(*_: Any, **__: Any) -> str:
        published.append((tmp_path / "es_x.json").exists())
        return str(reply(replies.pop(0))["candidates"][0]["content"]["parts"][0]["text"])

    monkeypatch.setattr(check_quotes, "page_texts", lambda _: ["Hospitalización incluida"])
    monkeypatch.setattr(label_local, "upload", lambda *_: ["f1"])
    monkeypatch.setattr(label_local, "chat", chat)
    assert add_document.process(SOURCE, "m", None, tmp_path) is None
    assert published == [False, False]  # nothing is live while the bad quote is being corrected
    assert (tmp_path / "es_x.json").exists()


def test_a_scan_is_rejected_before_anything_is_sent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    why, sent = process(tmp_path, monkeypatch, [], ["", " "])
    assert why is not None and "no readable text" in why and not sent


@pytest.mark.parametrize(
    "entry",
    [
        ("../x", "https://a", "ES", "ipid"),
        ("x", "http://a", "ES", "ipid"),
        ("x", "https://a", "FR", "ipid"),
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
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setenv("GEMINI_MODEL", "m")
    monkeypatch.setattr(download, "run", lambda *_: pytest.fail("downloaded"))
    assert add_document.main([held["id"], "https://example.com/other.pdf", "ES"]) == 2
    assert "holdout" in capsys.readouterr().out and listing.read_text(encoding="utf-8") == "[]\n"
    assert add_document.main(["only_an_id"]) == 2


def test_nothing_listed_is_reserved_or_already_a_reference_document() -> None:
    known = {s[k] for s in sources().values() for k in ("id", "url")}
    for entry in LISTED:
        add_document.refuse(entry, known, add_document.reserved(DATA))
    assert len({e["id"] for e in LISTED}) == len({e["url"] for e in LISTED}) == len(LISTED)


@pytest.mark.parametrize("path", PLANS, ids=lambda p: p.stem)
def test_published_plans_are_valid_and_listed(path: Path) -> None:
    plan = Plan.model_validate_json(path.read_text(encoding="utf-8"))
    assert plan.plan_id == path.stem and path.stem in {e["id"] for e in LISTED}
