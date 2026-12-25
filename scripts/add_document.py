"""Add a document at the "automatic" level: read by Claude and DeepSeek apart, reviewed by nobody.

Usage:  python scripts/add_document.py ID URL COUNTRY [--type=table_of_cover]   list it, then process it
        python scripts/add_document.py                  process every listed document DeepSeek has not read

Each document is downloaded, pinned and read by DeepSeek (asked once more if the reply fails a check), into
data/labels/deepseek-auto. If only its quotes still fail, it is kept, and what rests on them is shown as "not
confirmed". Claude reads it separately: run the `labeller` agent of Claude Code on each id this prints, then
`make pair` shows what the two agree on. data/gold is never touched.
This sends the PDF to DeepSeek and costs about $0.03 a document, double in peak hours (01-04 and 06-10 UTC on
weekdays). Reads LLM_API_KEY from the environment or .env.
"""

import http.client
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path
from typing import Any

import yaml

import check_quotes
import download
import label_chat
import label_local
from label_gemini import load_env
from labelling import AUTOMATIC, LABELS, ROOT, sources

OUT = LABELS / "deepseek-auto"
DEEPSEEK, DEEPSEEK_MODEL = "https://api.deepseek.com", "deepseek-flash"  # settings as scored in data/eval
LANGUAGE = {"PT": "pt", "ES": "es", "IE": "en", "FR": "fr", "IT": "it"}
WORKERS = 4  # a reply takes minutes
MAX_PAGES = 20  # page files DeepSeek takes in one request; a longer document is sent as text only


def reserved(data: Path) -> set[str]:
    """Ids and URLs kept for a fair test (docs/holdout-v3.md). Showing one in the app would spoil it."""
    groups = yaml.safe_load((data / "candidates.yaml").read_text(encoding="utf-8"))
    found = {e[key] for group in groups.values() for e in group or [] for key in ("id", "url")}
    for split in (data / "splits").glob("holdout-*.txt"):
        found |= set(split.read_text(encoding="utf-8").split())
    for e in json.loads((data / "collected.json").read_text(encoding="utf-8")):
        if e.get("set") in ("test", "like_test"):
            found |= {e["id"], e["url"]}
    return found


def new_entry(doc_id: str, url: str, country: str, doc_type: str) -> dict[str, str]:
    if not re.fullmatch(r"[a-z0-9_]+", doc_id):
        raise ValueError("the id may only have a-z, 0-9 and _")
    if not url.startswith("https://"):
        raise ValueError("the URL must start with https://")
    if country not in LANGUAGE:
        raise ValueError(f"the country must be one of {', '.join(LANGUAGE)}")
    if doc_type not in ("ipid", "table_of_cover"):
        raise ValueError("the type must be ipid or table_of_cover")
    return {"id": doc_id, "url": url, "doc_type": doc_type, "country": country, "language": LANGUAGE[country]}


def refuse(entry: dict[str, Any], taken: set[str], held: set[str]) -> None:
    if {entry["id"], entry["url"]} & held:
        raise ValueError(f"{entry['id']} is reserved for the holdout (data/candidates.yaml, data/splits)")
    if {entry["id"], entry["url"]} & taken:
        raise ValueError(f"{entry['id']} or its URL is already in the project")


def keep(source: dict[str, Any], out: Path) -> bool:
    """Keep a reading whose only fault, after the retry, is quotes that are not in the PDF's text.
    The app shows what rests on them as "not confirmed" (scripts/pair.py)."""
    failed = out / f"{source['id']}.error.json"
    if not failed.exists():
        return False
    last = json.loads(failed.read_text(encoding="utf-8"))
    if not str(last.get("error")).startswith("These (page, quote) pairs"):
        return False
    return label_chat.add(source["id"], last["raw"], DEEPSEEK_MODEL, out, source=source) is None


def process(source: dict[str, Any], out: Path) -> str | None:
    """Have DeepSeek read one downloaded document and check it. Returns why it was rejected, or None."""
    doc_id = source["id"]
    try:
        pages = check_quotes.page_texts(doc_id)
        if not any(p.strip() for p in pages):
            return "the PDF has no readable text, so its quotes could not be checked"
        files = label_local.upload(DEEPSEEK, doc_id) if len(pages) <= MAX_PAGES else None
        ask = partial(
            label_local.chat, DEEPSEEK, DEEPSEEK_MODEL, temperature=0.2, effort="high", max_tokens=100_000
        )
        why = label_local.label_doc(doc_id, ask, DEEPSEEK_MODEL, out, 1, files, source)
        if why and keep(source, out):
            return None
        return f"{' '.join(why.split())[:300]} (all of it: {doc_id}.error.json)" if why else None
    except (OSError, ValueError, http.client.HTTPException) as error:
        return repr(error)


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    types = [a.split("=", 1)[1] for a in argv if a.startswith("--type=")]
    if len(args) not in (0, 3) or len(types) != len(argv) - len(args):
        print(__doc__)
        return 2
    load_env(ROOT / ".env")
    if not os.environ.get("LLM_API_KEY"):
        print("Set LLM_API_KEY to your DeepSeek key in .env (see .env.example).")
        return 2

    listed = yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8")) or []
    held = reserved(ROOT / "data")
    known = {e[k] for e in sources().values() for k in ("id", "url")}
    try:
        if args:
            entry = new_entry(args[0], args[1], args[2], types[-1] if types else "ipid")
            refuse(entry, known | {e[k] for e in listed for k in ("id", "url")}, held)
            with AUTOMATIC.open("a", encoding="utf-8") as file:
                file.write(yaml.safe_dump([entry], sort_keys=False, allow_unicode=True, width=1000))
            listed.append(entry)
        for e in listed:  # the file can be edited by hand
            refuse(e, known, held)
    except ValueError as error:
        print(f"Refused: {error}")
        return 2

    manifest = download.run(AUTOMATIC, AUTOMATIC.with_suffix(".manifest.json"), ROOT / "data" / "pdfs")
    state = {e["id"]: e for e in manifest}
    todo = [e for e in listed if not (OUT / f"{e['id']}.json").exists()]
    rejected = {
        e["id"]: f"download {state[e['id']]['status']}: {state[e['id']].get('error', 'the file changed')}"
        for e in todo
        if state[e["id"]]["status"] != "ok"
    }
    ready = [e for e in todo if e["id"] not in rejected]
    print(f"{len(ready)} documents to send to DeepSeek", flush=True)

    def one(source: dict[str, Any]) -> str | None:
        why = process(source, OUT)
        print(("not read  " if why else "read      ") + source["id"], flush=True)
        return why

    with ThreadPoolExecutor(WORKERS) as pool:
        for source, why in zip(ready, pool.map(one, ready), strict=True):
            if why:
                rejected[source["id"]] = why
    print(f"\n{len(todo) - len(rejected)} read, {len(rejected)} not read")
    for doc_id, why in rejected.items():
        print(f"  {doc_id}: {why}")
    if waiting := [e["id"] for e in listed if not (LABELS / "claude" / f"{e['id']}.json").exists()]:
        print(f"Next: run the labeller agent in Claude Code on {', '.join(waiting)}, then: make pair")
    return 1 if rejected else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
