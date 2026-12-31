import json
from pathlib import Path

import pytest

import check_quotes

PAGES = ["Seguro de Saúde: €2.000 por ano.", "Co-payment of\nEUR75  per claim"]


def label(page: int, quote: str) -> dict[str, object]:
    return {"coverage": [{"limits": [{"evidence": [{"page": page, "quote": quote}]}]}]}


def test_case_spacing_and_punctuation_are_ignored() -> None:
    assert not check_quotes.missing(label(1, "seguro de saúde €2.000 por ano"), PAGES)
    assert not check_quotes.missing(label(2, "Co payment of EUR75 per claim"), PAGES)


@pytest.mark.parametrize(
    ("page", "quote"), [(2, "Seguro de Saúde"), (3, "Seguro"), (0, "claim"), (1, "✓"), (1, "€3.000")]
)
def test_wrong_page_or_text_is_reported(page: int, quote: str) -> None:
    assert check_quotes.missing(label(page, quote), PAGES) == [(page, quote)]


@pytest.mark.parametrize("quote", ["Excess €1", "€15", "€1.50", "pays 8", "50 per claim"])
def test_a_cut_or_altered_number_is_not_a_match(quote: str) -> None:
    assert check_quotes.missing(label(1, quote), ["Excess €150 per claim. Insurer pays 80%."])


def test_neighbouring_table_numbers_stay_apart() -> None:
    assert not check_quotes.missing(label(1, "€30 25 visits"), ["€30  25 visits"])
    assert not check_quotes.missing(label(1, "€30"), ["€30\n25 visits"])


def test_nothing_to_check_is_a_failure(tmp_path: Path) -> None:
    assert check_quotes.main([str(tmp_path)]) == 1
    assert check_quotes.main([str(tmp_path / "absent")]) == 1


def test_main_fails_on_a_bad_quote_or_a_missing_pdf(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "t.json").write_text(json.dumps(label(1, "Seguro")), encoding="utf-8")
    (tmp_path / "t.error.json").write_text("not json", encoding="utf-8")
    monkeypatch.setattr(check_quotes, "page_texts", lambda _: PAGES)
    assert check_quotes.main([str(tmp_path)]) == 0
    monkeypatch.setattr(check_quotes, "page_texts", lambda _: ["other"])
    assert check_quotes.main([str(tmp_path)]) == 1

    def no_pdf(_: str) -> list[str]:
        raise FileNotFoundError("t.pdf")

    monkeypatch.setattr(check_quotes, "page_texts", no_pdf)
    assert check_quotes.main([str(tmp_path)]) == 1


def test_default_run_reports_bad_quotes_in_model_outputs_without_failing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in ("claude", "m-eval"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "t.json").write_text(json.dumps(label(1, "Seguro")), encoding="utf-8")
    monkeypatch.setattr(check_quotes, "LABELS", tmp_path)
    monkeypatch.setattr(check_quotes, "ROOT", tmp_path / "none")
    monkeypatch.setattr(check_quotes, "page_texts", lambda _: ["other"])
    assert check_quotes.main([str(tmp_path / "claude")]) == 1
    assert check_quotes.main([str(tmp_path / "m-eval")]) == 1
    (tmp_path / "claude" / "t.json").write_text(json.dumps(label(1, "other")), encoding="utf-8")
    assert check_quotes.main([]) == 0  # the bad quote is only in m-eval
    text = (tmp_path / "none" / "data" / "eval" / "quote-check.md").read_text(encoding="utf-8")
    assert "| `m-eval` | 1 | 1 | 1 |" in text and "| `claude` | 1 | 1 | 0 |" in text

    def no_pdf(_: str) -> list[str]:
        raise FileNotFoundError("t.pdf")

    monkeypatch.setattr(check_quotes, "page_texts", no_pdf)
    assert check_quotes.main([str(tmp_path / "m-eval")]) == 1


def test_only_the_named_old_trial_reading_is_excused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(check_quotes, "LABELS", tmp_path)
    monkeypatch.setattr(check_quotes, "ROOT", tmp_path / "none")
    monkeypatch.setattr(check_quotes, "page_texts", lambda _: ["other"])
    monkeypatch.setattr(check_quotes, "OLD_EDITION", {"tables-1/old.json"})
    (tmp_path / "tables-1").mkdir()
    (tmp_path / "tables-1" / "old.json").write_text(json.dumps(label(1, "Seguro")), encoding="utf-8")
    assert check_quotes.main([]) == 0
    report = (tmp_path / "none" / "data" / "eval" / "quote-check.md").read_text(encoding="utf-8")
    assert "tables-1/old.json" in report
    (tmp_path / "tables-1" / "new.json").write_text(json.dumps(label(1, "Seguro")), encoding="utf-8")
    assert check_quotes.main([]) == 1


def test_accents_and_spelling_must_match_but_accents_are_named() -> None:
    pages = ["correção de malformações"]
    assert not check_quotes.missing(label(1, "Correc\u0327a\u0303o de malformações"), pages)  # same letters
    assert check_quotes.missing(label(1, "correcao de malformações"), pages)
    assert check_quotes.reason(1, "correcao de malformações", pages) == "accents differ on"
    assert check_quotes.missing(label(1, "correcção de malformações"), pages)
    assert check_quotes.reason(1, "correcção de malformações", pages) == "not on"
