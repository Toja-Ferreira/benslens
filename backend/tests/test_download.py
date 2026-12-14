import http.client
import io
import json
from pathlib import Path

import pytest
from pypdf import PdfWriter

from download import fetch_url, run


def pdf(pages: int = 1) -> bytes:
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=100, height=100)
    buffer = io.BytesIO()
    writer.write(buffer)
    return buffer.getvalue()


@pytest.fixture
def files(tmp_path: Path) -> tuple[Path, Path, Path]:
    sources = tmp_path / "sources.yaml"
    sources.write_text("- id: a\n  url: https://e.org/a.pdf\n", encoding="utf-8")
    return sources, tmp_path / "manifest.json", tmp_path / "pdfs"


def never(url: str) -> bytes:
    raise AssertionError("should not download")


def test_downloads_then_skips(files: tuple[Path, Path, Path]) -> None:
    first = run(*files, fetch=lambda url: pdf(2))[0]
    assert (first["status"], first["pages"]) == ("ok", 2)
    assert json.loads(files[1].read_text())[0] == first
    assert run(*files, fetch=never)[0] == first


def test_rejects_non_pdf(files: tuple[Path, Path, Path]) -> None:
    entry = run(*files, fetch=lambda url: b"<html>not found</html>")[0]
    assert entry["status"] == "failed" and "not a PDF" in entry["error"]
    assert not (files[2] / "a.pdf").exists()


def test_changed_source_keeps_pinned_hash(files: tuple[Path, Path, Path]) -> None:
    pinned = run(*files, fetch=lambda url: pdf(1))[0]
    (files[2] / "a.pdf").unlink()
    for _ in range(2):  # still reported on the next run, from the file on disk
        entry = run(*files, fetch=lambda url: pdf(3))[0]
        assert entry["status"] == "changed"
        assert (entry["sha256"], entry["pages"]) == (pinned["sha256"], 1)
        assert entry["current_sha256"] != pinned["sha256"]


def test_failed_download_keeps_pinned_hash(files: tuple[Path, Path, Path]) -> None:
    pinned = run(*files, fetch=lambda url: pdf())[0]
    (files[2] / "a.pdf").unlink()

    def down(url: str) -> bytes:
        raise OSError("timed out")

    entry = run(*files, fetch=down)[0]
    assert (entry["status"], entry["sha256"]) == ("failed", pinned["sha256"])


def test_changed_url_keeps_pinned_entry(files: tuple[Path, Path, Path]) -> None:
    pinned = run(*files, fetch=lambda url: pdf())[0]
    files[0].write_text("- id: a\n  url: https://e.org/b.pdf\n", encoding="utf-8")
    entry = run(*files, fetch=never)[0]
    assert (entry["status"], entry["url"], entry["sha256"]) == ("changed", pinned["url"], pinned["sha256"])


@pytest.mark.parametrize(
    "fetch_error,data,message",
    [
        (http.client.IncompleteRead(b""), b"", "IncompleteRead"),
        (None, b"%PDF-garbage", "unreadable PDF"),
    ],
)
def test_bad_download_is_recorded(
    files: tuple[Path, Path, Path], fetch_error: Exception | None, data: bytes, message: str
) -> None:
    def fetch(url: str) -> bytes:
        if fetch_error:
            raise fetch_error
        return data

    entry = run(*files, fetch=fetch)[0]
    assert entry["status"] == "failed" and message in entry["error"]


def test_refuses_non_https() -> None:
    with pytest.raises(ValueError, match="only https"):
        fetch_url("file:///etc/passwd")
