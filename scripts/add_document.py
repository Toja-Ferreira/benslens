"""Add a document at the "automatic" level: read by one model, checked by script, reviewed by nobody.

Usage:  python scripts/add_document.py ID URL COUNTRY [--type=table_of_cover]   list it, then process it
        python scripts/add_document.py                  process every listed document without a plan yet
        --deepseek: read with DeepSeek instead of Gemini

Each document is downloaded and pinned, sent to the model once (twice if the reply fails a check), and written
to data/labels/automatic/ID.json only if it fits the schema and every quote is on the page it cites. Anything
else is rejected with the reason. The app shows these plans marked as automatic. data/gold is never touched.
This sends the PDF to Google, or to DeepSeek, and may cost money. Reads GEMINI_API_KEY and GEMINI_MODEL, or
LLM_API_KEY, from the environment or .env.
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
import label_local
from label_gemini import AuthError, DailyQuota, Post, label, load_env, make_post
from labelling import AUTOMATIC, LABELS, ROOT, Plan, pdf_path, sources

OUT = LABELS / "automatic"
DEEPSEEK, DEEPSEEK_MODEL = "https://api.deepseek.com", "deepseek-flash"  # settings as scored in data/eval
LANGUAGE = {"PT": "pt", "ES": "es", "IE": "en"}
WORKERS = 4  # a reply takes minutes; eight at once ran into the free tier's per-minute limit


def reserved(data: Path) -> set[str]:
    """Ids and URLs kept for a fair test (docs/holdout-v3.md). Showing one in the app would spoil it."""
    groups = yaml.safe_load((data / "candidates.yaml").read_text(encoding="utf-8"))
    found = {e[key] for group in groups.values() for e in group or [] for key in ("id", "url")}
    for split in (data / "splits").glob("holdout-*.txt"):
        found |= set(split.read_text(encoding="utf-8").split())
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


def quotes_on_page(plan: Plan, pages: list[str]) -> None:
    """Raise ValueError naming each quote that is not on its page, so the model can correct it."""
    wrong = check_quotes.missing(plan.model_dump(mode="json"), pages)
    if wrong:
        listed = "; ".join(f"page {page}: {quote!r}" for page, quote in wrong)
        raise ValueError(f"{len(wrong)} quotes are not word for word on the page they cite: {listed}")


def process(source: dict[str, Any], model: str, post: Post | None, out: Path) -> str | None:
    """Extract, check and publish one downloaded document. Returns why it was rejected, or None.
    Without `post` (Gemini) it is read by DeepSeek."""
    doc_id = source["id"]
    try:
        pages = check_quotes.page_texts(doc_id)
        if not any(p.strip() for p in pages):
            return "the PDF has no readable text, so its quotes could not be checked"
        if post is None:
            files = label_local.upload(DEEPSEEK, doc_id)
            ask = partial(
                label_local.chat, DEEPSEEK, model, temperature=0.2, effort="high", max_tokens=100_000
            )
            why = label_local.label_doc(doc_id, ask, model, out, 1, files, source)
            return f"{' '.join(why.split())[:300]} (all of it: {doc_id}.error.json)" if why else None
        pdf = pdf_path(doc_id).read_bytes()
        if label(doc_id, source, pdf, model, post, out, check=lambda plan: quotes_on_page(plan, pages)):
            return None
        error_file = out / f"{doc_id}.error.json"
        reason = json.loads(error_file.read_text(encoding="utf-8"))["error"]
        return f"{' '.join(reason.split())[:300]} (all of it: {error_file.name})"
    except (AuthError, DailyQuota) as error:
        return f"not tried, run the command again later: {error}"
    except (OSError, ValueError, http.client.HTTPException) as error:
        return repr(error)


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    types = [a.split("=", 1)[1] for a in argv if a.startswith("--type=")]
    deepseek = "--deepseek" in argv
    if len(args) not in (0, 3) or len(types) + deepseek != len(argv) - len(args):
        print(__doc__)
        return 2
    load_env(ROOT / ".env")
    key = os.environ.get("LLM_API_KEY" if deepseek else "GEMINI_API_KEY")
    model = DEEPSEEK_MODEL if deepseek else os.environ.get("GEMINI_MODEL")
    if not key or not model:
        print("Set GEMINI_API_KEY and GEMINI_MODEL, or LLM_API_KEY for DeepSeek, in .env (see .env.example).")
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
    print(f"{len(ready)} documents to send to {model}", flush=True)

    def one(source: dict[str, Any]) -> str | None:
        why = process(source, model, None if deepseek else make_post(model, key), OUT)
        print(("not added " if why else "added     ") + source["id"], flush=True)
        return why

    with ThreadPoolExecutor(WORKERS) as pool:
        for source, why in zip(ready, pool.map(one, ready), strict=True):
            if why:
                rejected[source["id"]] = why
    print(f"\n{len(todo) - len(rejected)} added, {len(rejected)} not added")
    for doc_id, why in rejected.items():
        print(f"  {doc_id}: {why}")
    return 1 if rejected else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
