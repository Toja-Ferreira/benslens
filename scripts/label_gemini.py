"""Reference labeller B: Gemini with the PDF as native input.

Usage:  python scripts/label_gemini.py [ID ...]   (no ids: every source without a label yet)
Reads GEMINI_API_KEY and GEMINI_MODEL from the environment or .env.
"""

import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any

from labelling import LABELS, ROOT, build_prompt, pdf_path, sources, to_plan, write_error, write_label

API = "https://generativelanguage.googleapis.com/v1beta/models"
Post = Callable[[dict[str, Any]], dict[str, Any]]


def load_env(path: Path) -> None:
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            key, sep, value = line.strip().partition("=")
            if sep and not key.startswith("#"):
                os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def make_post(model: str, key: str) -> Post:
    def post(body: dict[str, Any]) -> dict[str, Any]:
        request = urllib.request.Request(
            f"{API}/{model}:generateContent",
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json", "x-goog-api-key": key},
        )
        with urllib.request.urlopen(request, timeout=600) as response:
            result: dict[str, Any] = json.load(response)
        return result

    return post


def label(doc_id: str, source: dict[str, Any], pdf: bytes, model: str, post: Post, out: Path) -> bool:
    """Ask once, retry once with the validation errors, then save the error."""
    document = {"inline_data": {"mime_type": "application/pdf", "data": base64.b64encode(pdf).decode()}}
    contents: list[dict[str, Any]] = [{"role": "user", "parts": [document, {"text": "Label this document."}]}]
    body = {
        "systemInstruction": {"parts": [{"text": build_prompt()}]},
        "contents": contents,
        "generationConfig": {"responseMimeType": "application/json"},
    }
    out.mkdir(parents=True, exist_ok=True)
    text, error = "", ""
    for attempt in (1, 2):
        start = time.monotonic()
        try:
            response = post(body)
        except urllib.error.HTTPError as e:
            error = f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}"
            break
        except OSError as e:
            error = f"request failed: {e}"
            break
        usage = response.get("usageMetadata", {})
        record = {
            "id": doc_id,
            "model": response.get("modelVersion", model),
            "attempt": attempt,
            "seconds": round(time.monotonic() - start, 1),
            "prompt_tokens": usage.get("promptTokenCount"),
            "output_tokens": usage.get("candidatesTokenCount"),
            "thought_tokens": usage.get("thoughtsTokenCount"),
            "total_tokens": usage.get("totalTokenCount"),
        }
        with (out / "usage.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps(record) + "\n")
        candidate = (response.get("candidates") or [{}])[0]
        parts = candidate.get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        try:
            write_label(out, to_plan(text, source))
            return True
        except ValueError as e:
            error = f"{e} (finishReason: {candidate.get('finishReason')})"
        if parts:
            contents.append({"role": "model", "parts": parts})
        retry = f"That output is invalid:\n{error}\nReturn the whole corrected JSON object."
        contents.append({"role": "user", "parts": [{"text": retry}]})
    write_error(out, doc_id, error, text)
    return False


def main(argv: list[str]) -> int:
    load_env(ROOT / ".env")
    key, model = os.environ.get("GEMINI_API_KEY"), os.environ.get("GEMINI_MODEL")
    if not key or not model:
        print("Set GEMINI_API_KEY and GEMINI_MODEL in .env (see .env.example).")
        return 2
    out = LABELS / "gemini"
    all_sources = sources()
    ids = argv or [i for i in all_sources if not (out / f"{i}.json").exists()]
    claude = LABELS / "claude"  # labeller A goes first, so it can never see these outputs
    early = [i for i in ids if not any(claude.glob(f"{i}.*json"))]
    if early:
        print(f"Run the Claude labeller first: {len(early)} documents have no output, e.g. {early[0]}")
        return 2
    failed = []
    for doc_id in ids:
        pdf = pdf_path(doc_id).read_bytes()
        ok = label(doc_id, all_sources[doc_id], pdf, model, make_post(model, key), out)
        print(("ok     " if ok else "FAILED ") + doc_id, flush=True)
        if not ok:
            failed.append(doc_id)
    print(f"{len(ids) - len(failed)} ok, {len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
