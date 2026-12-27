"""Look for documents that changed or disappeared, and for new ones, on the insurers' own sites.

Usage:  python scripts/watch.py        writes data/watch.json for the app and prints what needs a new reading
        python scripts/watch.py pin    records the text we read and the links seen today (needs the PDFs)
The Pages workflow runs it every day before it builds the app, so nothing is committed. No model is called.
A file counts as changed only if its words did: insurers save the same document again, which changes the file.
New documents are looked for only on the pages in data/watch.yaml. Some insurers list theirs in a way no
script can read, so silence there does not prove there is nothing new.
"""

import hashlib
import http.client
import io
import json
import logging
import re
import sys
import urllib.error
from collections import defaultdict
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from functools import partial
from html import unescape
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urljoin, urlsplit

import yaml
from pypdf import PdfReader
from pypdf.errors import PyPdfError

from download import fetch_url

DATA = Path(__file__).resolve().parents[1] / "data"
PINNED, OUT, PAGES = DATA / "watch.pinned.json", DATA / "watch.json", DATA / "watch.yaml"
HEALTH = re.compile(r"sa[uú]de|dental|m[eé]dis|dips?-(comfort|premium|plus|essencial)", re.I)
WORKERS = 12  # sites at once; each site gets one request at a time

Fetch = Callable[[str], bytes]
logging.getLogger("pypdf").setLevel(logging.CRITICAL)  # its warnings about fonts would fill the log

fetch = partial(fetch_url, timeout=20)


def words(pdf: bytes) -> str:
    """A hash of the text without spaces, which differ between two savings of one document."""
    text = "".join(page.extract_text() or "" for page in PdfReader(io.BytesIO(pdf)).pages)
    return hashlib.sha256("".join(text.split()).encode()).hexdigest()


def state(url: str, pinned: dict[str, str], fetch: Fetch) -> str:
    """same, changed, gone, or unknown when the site did not answer or refused."""
    try:
        data = fetch(url)
        if hashlib.sha256(data).hexdigest() == pinned["file"]:
            return "same"
        if not data.startswith(b"%PDF-"):
            return "unknown"  # an error page served as if it were fine
        return "same" if words(data) == pinned["text"] else "changed"
    except urllib.error.HTTPError as error:
        return "gone" if error.code in (404, 410) else "unknown"
    except (OSError, ValueError, http.client.HTTPException, PyPdfError):
        return "unknown"


def links(page: str, fetch: Fetch) -> list[str] | None:
    """The health PDFs a page links to, or None if it could not be read."""
    try:
        html = fetch(page).decode("utf-8", "replace")
    except (OSError, ValueError, http.client.HTTPException):
        return None
    found = {urljoin(page, unescape(h).strip()) for h in re.findall(r"""href=["']([^"']+)""", html)}
    return sorted(u for u in found if ".pdf" in u.lower() and HEALTH.search(unquote(urlsplit(u).path)))


def by_site[T](urls: dict[str, str], ask: Callable[[str], T], silent: T) -> dict[str, T]:
    """Ask about every URL, one at a time on each site. After two answers in a row that are `silent`, the rest
    of that site counts as silent too: Médis does not answer GitHub's servers, and each try waits."""
    sites: dict[str, list[str]] = defaultdict(list)
    for key, url in urls.items():
        sites[urlsplit(url).netloc].append(key)

    def one(keys: list[str]) -> list[T]:
        answers: list[T] = []
        for key in keys:
            answers.append(silent if len(answers) > 1 and answers[-2:] == [silent] * 2 else ask(key))
        return answers

    with ThreadPoolExecutor(WORKERS) as pool:
        groups = zip(sites.values(), pool.map(one, sites.values()), strict=True)
        return {k: v for keys, answers in groups for k, v in zip(keys, answers, strict=True)}


def documents() -> dict[str, str]:
    listed = [
        e for f in ("sources.yaml", "automatic.yaml") for e in yaml.safe_load((DATA / f).read_text("utf-8"))
    ]
    return {e["id"]: e["url"] for e in listed}


def pin() -> int:
    texts = {}
    for doc_id in documents():
        pdf = (DATA / "pdfs" / f"{doc_id}.pdf").read_bytes()
        texts[doc_id] = {"file": hashlib.sha256(pdf).hexdigest(), "text": words(pdf)}
    pages = yaml.safe_load(PAGES.read_text(encoding="utf-8"))
    found = by_site({p: p for p in pages}, lambda p: links(p, fetch), None)
    unread = [p for p, urls in found.items() if urls is None]
    seen = sorted({u for urls in found.values() for u in urls or []})
    saved: dict[str, Any] = {"documents": texts, "seen": seen}
    PINNED.write_text(json.dumps(saved, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(texts)} documents and {len(seen)} links pinned; pages not read: {unread}")
    return 1 if unread else 0


def main(argv: list[str]) -> int:
    if argv == ["pin"]:
        return pin()
    if argv:
        print(__doc__)
        return 2
    urls, pinned = documents(), json.loads(PINNED.read_text(encoding="utf-8"))
    states = by_site(urls, lambda i: state(urls[i], pinned["documents"][i], fetch), "unknown")
    pages = yaml.safe_load(PAGES.read_text(encoding="utf-8"))
    found = by_site({p: p for p in pages}, lambda p: links(p, fetch), None)
    OUT.write_text(json.dumps({"checked": date.today().isoformat(), "documents": states}), encoding="utf-8")
    for doc_id, what in states.items():
        if what in ("changed", "gone"):
            print(f"- {what}: `{doc_id}` {urls[doc_id]}")
    known = {*pinned["seen"], *urls.values()}
    for url in sorted({u for some in found.values() for u in some or []} - known):
        print(f"- new link: {url}")
    unknown = [i for i, what in states.items() if what == "unknown"]
    unread = [p for p, some in found.items() if some is None]
    print(f"{len(states)} documents checked. No answer: {unknown + unread}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
