import json
from pathlib import Path
from typing import Any

import pytest

import baseline
from app.schema import Baseline, CoverageArea

PAGES = {("law", 3): "GP visits are free.", ("site", 1): "Dental care is not covered. Emergency costs €100."}


def reading(**changes: dict[str, Any]) -> Baseline:
    areas = [{"area": a.value, "status": "not_stated", **changes.get(a.value, {})} for a in CoverageArea]
    return Baseline.model_validate({"country": "IE", "areas": areas})


def quote(source: str, page: int, text: str) -> list[dict[str, Any]]:
    return [{"source": source, "page": page, "quote": text}]


GP = {"status": "covered", "evidence": quote("law", 3, "GP visits")}
FREE = {"charge": "free", "charge_evidence": quote("law", 3, "GP visits are free")}


@pytest.mark.parametrize(
    "area",
    [
        {"status": "covered"},
        {"status": "not_stated", "evidence": quote("law", 3, "GP")},
        {**GP, "charge": "free"},
        {"status": "not_covered", "evidence": quote("law", 3, "GP"), **FREE},
    ],
)
def test_answers_need_quotes_and_must_fit_together(area: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        reading(outpatient_gp=area)


def test_every_area_is_needed_once() -> None:
    with pytest.raises(ValueError):
        Baseline.model_validate({"country": "IE", "areas": [{"area": "dental", "status": "not_stated"}]})


def test_a_quote_must_be_on_its_page_and_the_country_must_match() -> None:
    good = reading(outpatient_gp=GP).model_dump_json()
    assert baseline.check(f"```json\n{good}\n```", "IE", PAGES).country == "IE"
    with pytest.raises(ValueError, match="country"):
        baseline.check(good, "PT", PAGES)
    wrong = {"status": "covered", "evidence": quote("site", 1, "GP visits")}
    with pytest.raises(ValueError, match="not in the text"):
        baseline.check(reading(outpatient_gp=wrong).model_dump_json(), "IE", PAGES)


def test_only_agreed_and_right_answers_are_kept_with_the_quotes_of_both() -> None:
    dental = {"status": "not_covered", "evidence": quote("site", 1, "Dental care is not covered")}
    claude = reading(outpatient_gp={**GP, **FREE}, dental=dental)
    deepseek = reading(outpatient_gp={**GP, "evidence": quote("law", 3, "GP visits are free")}, dental=dental)
    areas = {a["area"]: a for a in baseline.merge(claude, deepseek, {"dental.status": "partial"})}
    assert areas["outpatient_gp"]["status"] == "covered"
    assert areas["outpatient_gp"]["charge"] == baseline.UNSETTLED
    assert [e["quote"] for e in areas["outpatient_gp"]["evidence"]] == ["GP visits", "GP visits are free"]
    assert areas["dental"]["status"] == baseline.UNSETTLED
    assert len(areas["dental"]["evidence"]) == 1
    assert areas["optical"]["status"] == "not_stated"


def test_the_score_counts_shared_mistakes() -> None:
    claude, deepseek = reading(outpatient_gp={**GP, **FREE}), reading(outpatient_gp=GP)
    answers = {f"{a.value}.{f}": "not_stated" for a in CoverageArea for f in baseline.FIELDS}
    answers["outpatient_gp.charge"] = "free"  # the status is a mistake both made
    assert baseline.score(claude, deepseek, answers) == {
        "answers": 30, "agreed": 29, "agreed_right": 28, "claude_right": 29, "deepseek_right": 28,
    }  # fmt: skip


def test_web_text_drops_menus_and_cuts_to_the_content() -> None:
    page = "<nav>Menu</nav><p>Skip</p><h1>Start</h1><p>Fee&nbsp;is\n €5</p><script>x()</script><p>End</p>"
    assert baseline.web_text(page, "Start", "End") == "Start Fee is €5 "
    with pytest.raises(ValueError):
        baseline.web_text(page, "Missing")


def test_a_bad_reply_is_sent_back_once(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(baseline, "DATA", tmp_path)
    monkeypatch.setattr(baseline, "load_pages", lambda country: PAGES)
    replies = iter(["nothing", reading(outpatient_gp=GP).model_dump_json()])
    assert baseline.read("IE", lambda messages: next(replies)) is None
    assert json.loads((tmp_path / "deepseek" / "IE.json").read_text())["country"] == "IE"
    assert baseline.read("IE", lambda messages: "nothing")


def test_fetching_one_country_leaves_the_others(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(baseline, "DATA", tmp_path)
    monkeypatch.setattr(baseline, "TEXT", tmp_path / "text")
    monkeypatch.setattr(baseline, "build_prompt", lambda country, pages: "prompt")
    monkeypatch.setattr(baseline, "fetch_url", lambda url: b"<p>text</p>")
    (tmp_path / "manifest.json").write_text('{"PT": {"text_sha256": "kept"}}')
    baseline.fetch({"FR": [{"id": "a", "url": "x"}]})
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    assert manifest["PT"] == {"text_sha256": "kept"} and manifest["FR"]["text_sha256"]


def test_a_rejected_answer_is_not_shown() -> None:
    same = reading(outpatient_gp={**GP, **FREE})
    areas = {a["area"]: a for a in baseline.merge(same, same, {"outpatient_gp.charge": "rejected"})}
    assert areas["outpatient_gp"]["status"] == "covered"
    assert areas["outpatient_gp"]["charge"] == baseline.UNSETTLED


def test_a_better_quote_replaces_the_quotes_and_must_be_on_its_page(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(baseline, "TEXT", tmp_path)
    (tmp_path / "evidence").mkdir()
    (tmp_path / "evidence" / "act.2.txt").write_text("The service provides GP care.", encoding="utf-8")
    areas = baseline.merge(reading(outpatient_gp=GP), reading(outpatient_gp=GP), {})
    item = {"id": "act", "title": "Act", "url": "x", "page": 2, "quote": "provides GP care"}
    baseline.better_quotes(areas, {"outpatient_gp.evidence": [item]})
    gp = next(a for a in areas if a["area"] == "outpatient_gp")
    assert (gp["status"], gp["evidence"]) == ("covered", quote("act", 2, "provides GP care"))
    with pytest.raises(ValueError, match="not on page"):
        baseline.better_quotes(areas, {"outpatient_gp.evidence": [{**item, "quote": "invented"}]})


def test_a_failed_download_changes_nothing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(baseline, "DATA", tmp_path)
    monkeypatch.setattr(baseline, "TEXT", tmp_path / "text")

    def download(url: str) -> bytes:
        if url == "bad":
            raise OSError("no network")
        return b"<p>text</p>"

    monkeypatch.setattr(baseline, "fetch_url", download)
    with pytest.raises(OSError):
        baseline.fetch({"PT": [{"id": "a", "url": "good"}], "ES": [{"id": "b", "url": "bad"}]})
    assert list(tmp_path.rglob("*")) == []


def test_published_files_are_complete() -> None:
    for country in ("PT", "ES", "FR", "IT", "IE"):
        data = json.loads((baseline.DATA / f"{country}.json").read_text(encoding="utf-8"))
        assert data["country"] == country
        assert sorted(a["area"] for a in data["areas"]) == sorted(CoverageArea)
        quotes = [e for a in data["areas"] for f in baseline.FIELDS.values() for e in a[f]]
        assert quotes and all(
            e["source"] in data["sources"] and len(e["quote"].split()) <= 25 for e in quotes
        )
