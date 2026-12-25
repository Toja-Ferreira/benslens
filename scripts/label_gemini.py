"""Reference labeller B: Gemini with the PDF as native input.

Usage:  python scripts/label_gemini.py [ID ...]   (no ids: every source without a label yet)
Reads GEMINI_API_KEY and GEMINI_MODEL from the environment or .env.
"""

import base64
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any

from labelling import (
    LABELS,
    ROOT,
    Plan,
    build_prompt,
    pdf_path,
    prompt_sha256,
    sources,
    to_plan,
    write_error,
    write_label,
)

API = "https://generativelanguage.googleapis.com/v1beta/models"
MAX_TRIES, MAX_WAIT = 5, 300.0
LIMITS_URL = "https://aistudio.google.com/rate-limit"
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


class DailyQuota(Exception):
    """The daily quota is used up, or 429s persist: more waiting this session is pointless."""


class AuthError(Exception):
    """The API key is invalid or revoked: nothing will work until it is replaced."""


class ApiError(Exception):
    """An HTTP error, with its code and body kept for the error file."""


def _quota_details(body: str) -> tuple[list[str], float | None]:
    try:
        details = json.loads(body)["error"].get("details", [])
    except (ValueError, KeyError, AttributeError):
        return [], None
    ids = [v.get("quotaId", "") for d in details for v in d.get("violations", [])]
    delays = [
        float(d["retryDelay"].rstrip("s")) for d in details if str(d.get("retryDelay", "")).endswith("s")
    ]
    return ids, (delays[0] if delays else None)


def call(post: Post, body: dict[str, Any], sleep: Callable[[float], None] = time.sleep) -> dict[str, Any]:
    """post() with waiting and retrying on 429 and 503. Raises DailyQuota or ApiError."""
    for attempt in range(1, MAX_TRIES + 1):
        try:
            return post(body)
        except urllib.error.HTTPError as e:
            text = e.read().decode(errors="replace")
            if e.code in (401, 403) or (e.code == 400 and "API_KEY_INVALID" in text):
                raise AuthError(f"API key invalid or revoked (HTTP {e.code}): {text[:200]}") from e
            if e.code not in (429, 503):
                raise ApiError(f"HTTP {e.code}: {text[:500]}") from e
            ids, delay = _quota_details(text)
            if e.code == 429 and any("PerDay" in i for i in ids):
                raise DailyQuota("HTTP 429, " + ", ".join(sorted(set(ids)))) from e
            if attempt == MAX_TRIES:
                if e.code == 429:  # a quota we cannot name: stop rather than fail every document
                    raise DailyQuota(f"429 persisted through {MAX_TRIES} tries: {text[:200]}") from e
                raise ApiError(f"HTTP {e.code}: {text[:500]}") from e
            wait = min(delay or 20.0 * attempt, MAX_WAIT)
            print(
                f"  HTTP {e.code} ({', '.join(sorted(set(ids))) or 'no detail'}): waiting {wait:.0f}s",
                flush=True,
            )
            sleep(wait)
    raise AssertionError("unreachable")


def log_usage(out: Path, record: dict[str, Any]) -> None:
    with (out / "usage.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps(record) + "\n")


def prompt_sha(model: str) -> str:
    return hashlib.sha256(f"{model}\n{build_prompt()}".encode()).hexdigest()[:12]


def is_current(out: Path, doc_id: str, sha: str) -> bool:
    """A valid label made with this model and this prompt."""
    path, log = out / f"{doc_id}.json", out / "usage.jsonl"
    if not path.exists() or not log.exists():
        return False
    try:
        made_with = Plan.model_validate_json(path.read_text(encoding="utf-8")).prompt_sha256
    except ValueError:
        return False
    if made_with != prompt_sha256():
        return False
    mine = []
    for line in log.read_text(encoding="utf-8").splitlines():
        try:
            record = json.loads(line)
        except ValueError:  # a line cut short by a crash
            continue
        if isinstance(record, dict) and record.get("id") == doc_id:
            mine.append(record)
    return bool(mine) and mine[-1].get("prompt_sha") == sha  # only a successful attempt carries it


def label(
    doc_id: str,
    source: dict[str, Any],
    pdf: bytes,
    model: str,
    post: Post,
    out: Path,
    sleep: Callable[[float], None] = time.sleep,
    check: Callable[[Plan], None] | None = None,
) -> bool:
    """Ask once, retry once with the validation errors, then save the error. Raises DailyQuota.
    `check` may reject a valid plan by raising ValueError."""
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
            response = call(post, body, sleep)
        except ApiError as e:
            error = str(e)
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
        candidate = (response.get("candidates") or [{}])[0]
        parts = candidate.get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        try:
            plan = to_plan(text, source, stamp=prompt_sha256())
            if check:
                check(plan)
            write_label(out, plan)
            record["prompt_sha"] = prompt_sha(model)
            record["prompt_sha256"] = prompt_sha256()
            log_usage(out, record)
            return True
        except ValueError as e:
            error = f"{e} (finishReason: {candidate.get('finishReason')})"
            log_usage(out, record)
        if parts:
            contents.append({"role": "model", "parts": parts})
        retry = f"That output is invalid:\n{error}\nReturn the whole corrected JSON object."
        contents.append({"role": "user", "parts": [{"text": retry}]})
    write_error(out, doc_id, error, text)
    return False


def out_dir(argv: list[str]) -> Path:
    """data/labels/gemini, or data/labels/<name> with --out=<name>, so another model keeps its own labels."""
    names = [a.split("=", 1)[1] for a in argv if a.startswith("--out=")]
    name = names[-1] if names else "gemini"
    if not name or name in {"claude", "gold"} or "/" in name or name.startswith("."):
        raise SystemExit(f"--out must be a plain directory name under data/labels, not {name!r}")
    return LABELS / name


def main(argv: list[str]) -> int:
    load_env(ROOT / ".env")
    key, model = os.environ.get("GEMINI_API_KEY"), os.environ.get("GEMINI_MODEL")
    if not key or not model:
        print("Set GEMINI_API_KEY and GEMINI_MODEL in .env (see .env.example).")
        return 2
    out = out_dir(argv)
    all_sources = sources()
    sha = prompt_sha(model)
    ids = [a for a in argv if not a.startswith("--")] or list(all_sources)
    todo = [i for i in ids if "--force" in argv or not is_current(out, i, sha)]
    claude = LABELS / "claude"  # labeller A goes first, so it can never see these outputs
    early = [i for i in todo if not any(claude.glob(f"{i}.*json"))]
    if early:
        print(f"Run the Claude labeller first: {len(early)} documents have no output, e.g. {early[0]}")
        return 2
    print(f"{model}: free-tier limits are per project and not available through the API; see {LIMITS_URL}.")
    print(f"{len(ids) - len(todo)} documents already have a current label; {len(todo)} to do.")
    failed = []
    for done, doc_id in enumerate(todo):
        pdf = pdf_path(doc_id).read_bytes()
        try:
            ok = label(doc_id, all_sources[doc_id], pdf, model, make_post(model, key), out)
        except AuthError as auth:
            print(f"Stopped: {auth}")
            print("Put a working key in .env and rerun the same command to resume.")
            return 2
        except DailyQuota as quota:
            print(f"Daily quota reached ({quota}) after {done} documents; {len(todo) - done} left.")
            print("Daily quotas reset at midnight Pacific. Rerun the same command to resume.")
            return 3
        print(("ok     " if ok else "FAILED ") + doc_id, flush=True)
        if not ok:
            failed.append(doc_id)
    print(f"{len(todo) - len(failed)} ok, {len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
