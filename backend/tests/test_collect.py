import json
import random
import urllib.error
from email.message import Message
from pathlib import Path

import pytest
import yaml

import add_document
import collect

DATA = Path(__file__).resolve().parents[2] / "data"
URL = "https://a.pt/x.pdf"


def missing(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError(URL, code, "", Message(), None)


@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        (b"User-agent: *\nDisallow: /", False),
        (b"User-agent: *\nDisallow: /private", True),
        (missing(404), True),
        (missing(403), False),
        (TimeoutError(), False),
    ],
)
def test_a_site_that_refuses_or_does_not_answer_is_left_alone(
    answer: bytes | Exception, expected: bool
) -> None:
    def get(_: str) -> bytes:
        if isinstance(answer, Exception):
            raise answer
        return answer

    assert collect.allowed(URL, get) is expected


def test_documents_that_share_text_are_one_family() -> None:
    a, b, c, d = {1, 2, 3, 4}, {3, 4, 5, 6}, {5, 6, 7, 8}, {9}
    text = {"a": a, "b": b, "c": c, "d": d, "empty": set()}
    assert collect.families(list(text), text) == [["a", "b", "c"], ["d"], ["empty"]]


def test_the_draw_hides_the_family_and_repeats_with_its_seed() -> None:
    groups = [["a", "b"], ["c"], ["d", "e"]]
    first = collect.choose("PT", groups, 2, random.Random(1))
    assert first == collect.choose("PT", groups, 2, random.Random(1))
    assert list(first.values()).count("test") == 2
    assert all(len({i in first for i in g}) == 1 for g in groups)
    with pytest.raises(ValueError, match="needed"):
        collect.choose("PT", groups, 4, random.Random(1))


def test_no_plan_we_found_is_hidden() -> None:
    """Owner's decision of 2026-12-25: every plan is in the app, read or at least listed with its link."""
    record = json.loads((DATA / "collected.json").read_text(encoding="utf-8"))
    shown = {p.stem for f in ("gold", "labels/automatic") for p in (DATA / f).glob("*.json")}
    named = {e["id"]: e for e in json.loads((DATA / "listed.json").read_text(encoding="utf-8"))}
    listed = {e["id"] for e in yaml.safe_load((DATA / "automatic.yaml").read_text(encoding="utf-8"))}
    assert {e["id"] for e in record} | listed <= shown | set(named)
    assert not shown & set(named)
    assert all(e["url"].startswith("https://") and e["insurer"] and e["plan"] for e in named.values())


def test_a_drawn_test_set_is_kept_out_of_the_app() -> None:
    record = json.loads((DATA / "collected.json").read_text(encoding="utf-8"))
    aside = {e["id"] for e in record if e.get("set") in ("test", "like_test")}
    split = (DATA / "splits" / "holdout-v3.txt").read_text(encoding="utf-8").splitlines()
    assert {e["id"] for e in record if e.get("set") == "test"} == {i for i in split if i[:1] != "#"}
    shown = {e["id"] for e in yaml.safe_load((DATA / "automatic.yaml").read_text(encoding="utf-8"))}
    assert not aside & shown
    held = add_document.reserved(DATA)
    assert aside <= held and {e["url"] for e in record if e["id"] in aside} <= held
