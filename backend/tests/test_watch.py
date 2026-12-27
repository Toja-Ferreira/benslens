import hashlib
import io
import json
import urllib.error
from email.message import Message

import pytest
from pypdf import PdfWriter

import watch


def pdf(title: str) -> bytes:
    writer, out = PdfWriter(), io.BytesIO()
    writer.add_blank_page(width=10, height=10)
    writer.add_metadata({"/Title": title})
    writer.write(out)
    return out.getvalue()


def pinned(data: bytes, text: str | None = None) -> dict[str, str]:
    return {"file": hashlib.sha256(data).hexdigest(), "text": text or watch.words(data)}


def test_a_file_saved_again_with_the_same_words_has_not_changed() -> None:
    old, again = pdf("one"), pdf("two")
    assert old != again
    assert watch.state("u", pinned(old), lambda url: old) == "same"
    assert watch.state("u", pinned(old), lambda url: again) == "same"
    assert watch.state("u", pinned(old, "other words"), lambda url: again) == "changed"


@pytest.mark.parametrize(("code", "what"), [(404, "gone"), (410, "gone"), (403, "unknown"), (503, "unknown")])
def test_only_a_missing_page_counts_as_gone(code: int, what: str) -> None:
    def refuse(url: str) -> bytes:
        raise urllib.error.HTTPError(url, code, "", Message(), None)

    assert watch.state("u", pinned(pdf("one")), refuse) == what


def test_an_error_page_or_a_broken_file_is_not_called_a_change() -> None:
    old = pinned(pdf("one"))
    assert watch.state("u", old, lambda url: b"<html>Sorry</html>") == "unknown"
    assert watch.state("u", old, lambda url: b"%PDF-broken") == "unknown"


def test_only_health_pdfs_are_picked_from_a_page() -> None:
    page = b"""<a href="/a/Sa%C3%BAde.pdf?x=1">a</a><a href='/dental.pdf'>b</a><a href="/car.pdf">c</a>
    <a href="/saude">d</a>"""
    assert watch.links("https://x.pt/p", lambda url: page) == [
        "https://x.pt/a/Sa%C3%BAde.pdf?x=1",
        "https://x.pt/dental.pdf",
    ]

    def down(url: str) -> bytes:
        raise OSError

    assert watch.links("https://x.pt/p", down) is None


def test_a_site_that_does_not_answer_is_asked_only_twice() -> None:
    urls = {str(i): f"https://down.pt/{i}" for i in range(5)} | {"up": "https://up.pt/a"}
    asked = []

    def ask(key: str) -> str:
        asked.append(key)
        return "same" if key == "up" else "unknown"

    states = watch.by_site(urls, ask, "unknown")
    assert sorted(asked) == ["0", "1", "up"]
    assert states == {**dict.fromkeys("01234", "unknown"), "up": "same"}


def test_every_document_is_pinned_as_it_was_read() -> None:
    saved = json.loads(watch.PINNED.read_text(encoding="utf-8"))["documents"]
    files = [watch.DATA / f for f in ("manifest.json", "automatic.manifest.json")]
    manifests = [json.loads(f.read_text(encoding="utf-8")) for f in files]
    assert {i: p["file"] for i, p in saved.items()} == {e["id"]: e["sha256"] for m in manifests for e in m}
