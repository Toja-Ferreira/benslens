"""Download the documents in data/collected.yaml and set a random test set aside before anyone reads them.

Usage:  python scripts/collect.py fetch    download, record date and hash, measure likeness
        python scripts/collect.py draw     draw the test set once (docs/holdout-v3.md); refuses to draw again

It prints no text from the documents. A site whose robots.txt forbids the file, or cannot be read, is
left alone.
"""

import io
import json
import random
import sys
import urllib.error
import urllib.request
import urllib.robotparser
from collections.abc import Callable
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import yaml
from pypdf import PdfReader

import download
from labelling import AUTOMATIC, ROOT, sources

LISTED, RECORD = ROOT / "data" / "collected.yaml", ROOT / "data" / "collected.json"
SPLIT = ROOT / "data" / "splits" / "holdout-v3.txt"
SEED, TEST = 20261225, {"PT": 2, "ES": 1, "FR": 1}  # fixed before the draw (docs/holdout-v3.md)
ALIKE, MAX_PAGES = 0.2, 60
AGENT = "Mozilla/5.0 (benslens downloader)"

Entry = dict[str, Any]


def allowed(url: str, get: Callable[[str], bytes] = download.fetch_url) -> bool:
    """robots.txt says yes. No file means yes; a refusal or an error means no."""
    site = urlsplit(url)
    rules = urllib.robotparser.RobotFileParser()
    try:
        rules.parse(get(f"https://{site.netloc}/robots.txt").decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as error:
        return error.code in (404, 410)
    except (OSError, ValueError):
        return False
    return rules.can_fetch(AGENT, url)


def document_date(path: Path) -> str | None:
    """When the file says it was last changed: YYYY-MM-DD, or None. Not a date printed in the document."""
    meta = PdfReader(io.BytesIO(path.read_bytes())).metadata
    try:
        when = meta and (meta.modification_date or meta.creation_date)
    except ValueError:
        return None
    return when.date().isoformat() if when else None


def runs(doc_id: str) -> set[tuple[str, ...]]:
    pages = PdfReader(ROOT / "data" / "pdfs" / f"{doc_id}.pdf").pages
    words = " ".join(page.extract_text() or "" for page in pages).lower().split()
    return set(zip(*(words[i:] for i in range(5)), strict=False))


def likeness(a: set[Any], b: set[Any]) -> float:
    """Share of the smaller document's five-word runs that the other also has."""
    return round(len(a & b) / min(len(a), len(b)), 2) if a and b else 0.0


def families(ids: list[str], text: dict[str, set[Any]]) -> list[list[str]]:
    """Documents linked by a likeness of ALIKE or more, directly or through another one."""
    left, found = sorted(ids), []
    while left:
        family = [left.pop(0)]
        for member in family:  # grows while it is read
            near = [i for i in left if likeness(text[member], text[i]) >= ALIKE]
            family += near
            left = [i for i in left if i not in near]
        found.append(sorted(family))
    return found


def choose(country: str, groups: list[list[str]], count: int, rng: random.Random) -> dict[str, str]:
    """One random document from each of `count` random families is the test; the rest are hidden."""
    if len(groups) < count:
        raise ValueError(f"{country}: {len(groups)} families, {count} needed")
    chosen: dict[str, str] = {}
    for family in rng.sample(groups, count):
        test = rng.choice(family)
        chosen |= {i: "test" if i == test else "like_test" for i in family}
    return chosen


def fetch() -> int:
    listed: list[Entry] = yaml.safe_load(LISTED.read_text(encoding="utf-8"))
    old = {e["id"]: e for e in json.loads(RECORD.read_text(encoding="utf-8"))} if RECORD.exists() else {}
    pdfs = ROOT / "data" / "pdfs"
    seen = {
        i: runs(i)
        for i in [*sources(), *(e["id"] for e in yaml.safe_load(AUTOMATIC.read_text()))]
        if (pdfs / f"{i}.pdf").exists()
    }
    record = []
    for source in listed:
        doc_id = source["id"]
        entry = dict(source)
        if not (pdfs / f"{doc_id}.pdf").exists() and not allowed(source["url"]):
            record.append(entry | {"status": "refused by robots.txt"})
        else:
            got = download.process(source, old.get(doc_id), pdfs, download.fetch_url)
            entry |= {k: v for k, v in got.items() if k not in ("id", "url")}
            if got["status"] == "ok":
                text = runs(doc_id)
                near = max(
                    ((likeness(text, t), i) for i, t in seen.items() if i != doc_id), default=(0.0, "")
                )
                entry |= {
                    "document_date": document_date(pdfs / f"{doc_id}.pdf"),
                    "readable": bool(text),
                    "likeness": near[0],
                    "closest": near[1],
                }
            record.append(entry | {"set": old.get(doc_id, {}).get("set")})
        print(
            f"{record[-1]['status']:22} {doc_id:32} pages {entry.get('pages', '-')!s:4} "
            f"likeness {entry.get('likeness', '-')} {entry.get('closest', '')} {entry.get('error', '')[:80]}",
            flush=True,
        )
    RECORD.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


def draw() -> int:
    if SPLIT.exists():
        print(f"{SPLIT.name} exists. A test set is drawn once.")
        return 1
    record: list[Entry] = json.loads(RECORD.read_text(encoding="utf-8"))
    pool = [
        e
        for e in record
        if e["status"] == "ok" and e["readable"] and e["pages"] <= MAX_PAGES and e["likeness"] < ALIKE
    ]
    text = {e["id"]: runs(e["id"]) for e in pool}
    rng = random.Random(SEED)
    chosen: dict[str, str] = {}
    for country, count in TEST.items():
        groups = families([e["id"] for e in pool if e["country"] == country], text)
        print(country, groups)
        chosen |= choose(country, groups, count, rng)
    for entry in record:
        if entry["status"] == "ok":
            entry["set"] = chosen.get(entry["id"], "app")
    RECORD.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tests = sorted(i for i, kind in chosen.items() if kind == "test")
    SPLIT.write_text(
        "# Drawn by scripts/collect.py before any model read these. Do not open, edit or redraw.\n"
        f"# Seed {SEED}. Rules: docs/holdout-v3.md\n" + "\n".join(tests) + "\n",
        encoding="utf-8",
    )
    print("\n".join(f"{kind:10} {i}" for i, kind in sorted(chosen.items(), key=lambda x: x[1])))
    return 0


if __name__ == "__main__":
    sys.exit(
        {"fetch": fetch, "draw": draw}[sys.argv[1]]()
        if sys.argv[1:] in (["fetch"], ["draw"])
        else print(__doc__) or 2
    )
