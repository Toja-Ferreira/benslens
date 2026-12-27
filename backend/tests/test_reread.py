import json
from pathlib import Path

import pytest
from test_watch import pdf

import reread

LISTING = "# note\n- id: a\n  url: https://x.pt/old.pdf\n- id: b\n  url: https://x.pt/b.pdf\n"


@pytest.fixture
def listing(tmp_path: Path) -> Path:
    for folder in ("pdfs", "labels/claude", "labels/deepseek-auto"):
        (tmp_path / "data" / folder).mkdir(parents=True)
    (tmp_path / "data/pdfs/a.pdf").write_bytes(b"old")
    for reader in ("claude", "deepseek-auto"):
        (tmp_path / f"data/labels/{reader}/a.json").write_text("{}")
    path = tmp_path / "data" / "automatic.yaml"
    path.write_text(LISTING)
    path.with_suffix(".manifest.json").write_text(json.dumps([{"id": "a"}, {"id": "b"}]))
    return path


def test_the_new_version_replaces_the_old_and_its_readings(listing: Path, tmp_path: Path) -> None:
    new = pdf("new")
    assert reread.take("a", "https://x.pt/new.pdf", lambda url: new, tmp_path, listing) is None
    assert listing.read_text() == LISTING.replace("old.pdf", "new.pdf")
    assert json.loads(listing.with_suffix(".manifest.json").read_text()) == [{"id": "b"}]
    assert (tmp_path / "data/pdfs/a.pdf").read_bytes() == new
    assert not list(tmp_path.glob("data/labels/*/a.json"))


@pytest.mark.parametrize(("doc_id", "reply"), [("a", b"<html>Sorry</html>"), ("gold", b"")])
def test_a_bad_download_or_a_reference_answer_changes_nothing(
    doc_id: str, reply: bytes, listing: Path, tmp_path: Path
) -> None:
    assert reread.take(doc_id, None, lambda url: reply, tmp_path, listing)
    assert (tmp_path / "data/pdfs/a.pdf").read_bytes() == b"old"
    assert len(list(tmp_path.glob("data/labels/*/a.json"))) == 2
