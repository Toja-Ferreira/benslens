"""Take the insurer's current version of a document that changed, and have DeepSeek read it (about $0.03).

Usage:  python scripts/reread.py ID [URL]     URL only if the document moved to a new address
scripts/watch.py says which ones changed. Afterwards run the `labeller` agent of Claude Code on the id, then
`make reread-done`. Reference answers (data/sources.yaml) are refused: they stay as they were scored.
"""

import http.client
import json
import sys
from pathlib import Path

import yaml

import add_document
import download
from labelling import AUTOMATIC, LABELS, ROOT


def take(doc_id: str, new_url: str | None, fetch: download.Fetch, root: Path, listing: Path) -> str | None:
    """Replace the PDF and drop what was read from the old one. Returns why not, or None. Nothing is touched
    unless the new file is a readable PDF."""
    text = listing.read_text(encoding="utf-8")
    entry = next((e for e in yaml.safe_load(text) if e["id"] == doc_id), None)
    if entry is None:
        return f"{doc_id} is not in {listing.name}; reference answers are not read again"
    url = new_url or entry["url"]
    try:
        data = fetch(url)
        download.page_count(data)
    except (OSError, ValueError, http.client.HTTPException) as error:
        return f"the new version could not be downloaded: {error}"
    if new_url:
        listing.write_text(text.replace(f"  url: {entry['url']}\n", f"  url: {new_url}\n"), encoding="utf-8")
    manifest = listing.with_suffix(".manifest.json")
    kept = [e for e in json.loads(manifest.read_text(encoding="utf-8")) if e["id"] != doc_id]
    manifest.write_text(json.dumps(kept, indent=2) + "\n", encoding="utf-8")
    (root / "data" / "pdfs" / f"{doc_id}.pdf").write_bytes(data)
    for reader in ("claude", "deepseek-auto"):
        (root / LABELS.relative_to(ROOT) / reader / f"{doc_id}.json").unlink(missing_ok=True)
    if entry.keys() & {"unconfirmed", "evidence"}:
        print(f"Check the corrections for {doc_id} in {listing.name}: they were made for the old version.")
    return None


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print(__doc__)
        return 2
    why = take(argv[0], argv[1] if len(argv) == 2 else None, download.fetch_url, ROOT, AUTOMATIC)
    if why:
        print(f"Stopped: {why}")
        return 1
    return add_document.main([])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
