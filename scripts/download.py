"""Download every source in data/sources.yaml to data/pdfs/ and record it in data/manifest.json.
The same for data/automatic.yaml, with its own manifest.

The manifest pins the first version seen of each file. A later download or local file with a
different hash is reported as "changed" and the pinned values are kept; delete the entry from the
manifest to accept the new version.
"""

import hashlib
import http.client
import io
import json
import sys
import urllib.request
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import Any

import yaml
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 50 * 1024 * 1024

Entry = dict[str, Any]
Fetch = Callable[[str], bytes]


def fetch_url(url: str, timeout: int = 60) -> bytes:
    if not url.startswith("https://"):
        raise ValueError("only https URLs are downloaded")
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (benslens downloader)"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        if not response.geturl().startswith("https://"):
            raise ValueError("redirected away from https")
        data: bytes = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError(f"larger than {MAX_BYTES} bytes")
    return data


def page_count(data: bytes) -> int:
    """Raise ValueError unless data is a readable PDF."""
    if not data.startswith(b"%PDF-"):
        raise ValueError(f"not a PDF (starts with {data[:15]!r})")
    try:
        pages = len(PdfReader(io.BytesIO(data)).pages)
    except Exception as error:  # pypdf raises many unrelated types on damaged files
        raise ValueError(f"unreadable PDF: {error}") from error
    if pages == 0:
        raise ValueError("PDF has no pages")
    return pages


def process(source: Entry, old: Entry | None, pdf_dir: Path, fetch: Fetch) -> Entry:
    """Return the manifest entry for one source, downloading it only if the file is missing."""
    path = pdf_dir / f"{source['id']}.pdf"
    pinned = old if old and old.get("sha256") else None
    if pinned and pinned["url"] != source["url"]:
        error = "URL differs from the manifest; delete the manifest entry and the PDF to accept it"
        return {**pinned, "status": "changed", "error": error}
    # A file with no pinned entry is accepted as is: that is how hand-downloaded PDFs are recorded.
    try:
        downloaded = not path.exists()
        data = fetch(source["url"]) if downloaded else path.read_bytes()
        pages = page_count(data)
        if downloaded:
            partial = path.with_suffix(".part")
            partial.write_bytes(data)
            partial.replace(path)  # atomic, so an interrupted run never leaves a half file to skip
    except (OSError, ValueError, http.client.HTTPException) as error:
        base = pinned or {"id": source["id"], "url": source["url"]}
        kept = {k: v for k, v in base.items() if k not in ("current_sha256", "error")}
        return {**kept, "status": "failed", "error": str(error)}

    digest = hashlib.sha256(data).hexdigest()
    if pinned and pinned["sha256"] != digest:
        kept = {k: v for k, v in pinned.items() if k != "error"}
        return {**kept, "status": "changed", "current_sha256": digest}
    return {
        "id": source["id"],
        "url": source["url"],
        "sha256": digest,
        "pages": pages,
        "downloaded": pinned["downloaded"] if pinned else date.today().isoformat(),
        "status": "ok",
    }


def run(sources_file: Path, manifest_file: Path, pdf_dir: Path, fetch: Fetch = fetch_url) -> list[Entry]:
    sources = yaml.safe_load(sources_file.read_text(encoding="utf-8"))
    old: dict[str, Entry] = {}
    if manifest_file.exists():
        old = {e["id"]: e for e in json.loads(manifest_file.read_text(encoding="utf-8"))}
    if len({s["id"] for s in sources}) != len(sources):
        raise ValueError("duplicate id in sources file")
    pdf_dir.mkdir(parents=True, exist_ok=True)

    entries = []
    for source in sources:
        entry = process(source, old.get(source["id"]), pdf_dir, fetch)
        print(f"{entry['status']:8} {entry['id']}", flush=True)
        entries.append(entry)

    partial = manifest_file.with_suffix(".part")
    partial.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    partial.replace(manifest_file)
    return entries


def main() -> int:
    data = ROOT / "data"
    entries = run(data / "sources.yaml", data / "manifest.json", data / "pdfs")
    entries += run(data / "automatic.yaml", data / "automatic.manifest.json", data / "pdfs")
    bad = [e for e in entries if e["status"] != "ok"]
    print(f"\n{len(entries) - len(bad)} ok, {len(bad)} failed or changed, {len(entries)} total")
    for e in bad:
        reason = e.get("error") or f"hash differs from manifest ({e['current_sha256'][:12]})"
        print(f"  {e['status']:8} {e['id']}: {reason}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
