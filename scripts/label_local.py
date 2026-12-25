"""Labeller B on a local model served through an OpenAI-compatible API (e.g. Magnitude).

Usage:  python scripts/label_local.py [ID ...] [--out=local] [--url=URL] [--temperature=0.2]
                                      [--effort=none|low|high] [--retries=2] [--model=NAME]
                                      [--max-tokens=32768] [--files | --tables]
With no ID it labels every document that has no valid label in --out yet.
The model gets the labelling prompt as the system message and the PDF text with "--- PAGE n ---"
markers as the user message. A reply the schema rejects, or with quotes that are not on the cited page,
is sent back with the error, up to --retries times. A document that still fails leaves
<id>.error.json (and no <id>.json) in --out, so the next run does it again. The text is not stored on disk.
A hosted server (DeepSeek, for example) needs --url and --model, and its key in LLM_API_KEY. That one is a
paid call, and .env is not read here on purpose.
--files (DeepSeek only) also uploads each PDF page to be parsed on the server, so the model sees the tables as
well as the plain text. Pages go up one by one to keep their numbers, and expire there after an hour.
--tables adds the rows of each page's ruled tables, read here by pdfplumber with no model and no upload.
"""

import io
import json
import os
import sys
import urllib.request
import uuid
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path
from typing import Any

import pdfplumber
from pypdf import PdfReader, PdfWriter

import check_quotes
import label_chat
from label_gemini import log_usage
from labelling import Plan, build_prompt, pdf_path, sources, write_error

BASE = "http://127.0.0.1:10100/inference/v1"
Message = dict[str, Any]
FILES_NOTE = (
    "Each page comes twice: its plain text, then the same page parsed with its tables. Read values from the "
    "parsed page and copy quotes from the plain text."
)
TABLES_NOTE = (
    "Each page has its plain text, then the rows of its tables with cells split by |. Read values from the "
    "rows, where a value stands next to its own label, and copy quotes from the plain text."
)


def table_text(rows: list[list[str | None]]) -> str:
    """One line per row. Columns empty in every row are spacing and go; other empty cells stay."""
    clean = [[" ".join((cell or "").split()) for cell in row] for row in rows]
    used = [column for column in zip(*clean, strict=True) if any(column)]
    return "\n".join(" | ".join(row) for row in zip(*used, strict=True) if any(row))


def page_tables(doc_id: str) -> list[str]:
    """The tables of each page as text, "" for a page with none."""
    with pdfplumber.open(pdf_path(doc_id)) as pdf:
        return ["\n\n".join(filter(None, map(table_text, p.extract_tables()))) for p in pdf.pages]


def upload_page(base: str, pdf: bytes) -> str:
    """Upload a one-page PDF to be parsed and return its file id. The server wants `purpose` before `file`."""
    fields = {
        "purpose": "rich_layout_recognition",
        "expires_after[anchor]": "created_at",
        "expires_after[seconds]": "3600",
    }
    edge = uuid.uuid4().hex
    part = f'--{edge}\r\nContent-Disposition: form-data; name="'
    head = "".join(f'{part}{name}"\r\n\r\n{value}\r\n' for name, value in fields.items())
    head += f'{part}file"; filename="page.pdf"\r\nContent-Type: application/pdf\r\n\r\n'
    headers = {
        "Content-Type": f"multipart/form-data; boundary={edge}",
        "Authorization": f"Bearer {os.environ.get('LLM_API_KEY', 'local')}",
    }
    body = head.encode() + pdf + f"\r\n--{edge}--\r\n".encode()
    with urllib.request.urlopen(urllib.request.Request(f"{base}/files", body, headers), timeout=300) as reply:
        return str(json.load(reply)["id"])


def upload(base: str, doc_id: str) -> list[str]:
    """One file id per page, in page order."""
    pages = []
    for page in PdfReader(pdf_path(doc_id)).pages:
        writer, buffer = PdfWriter(), io.BytesIO()
        writer.add_page(page)
        writer.write(buffer)
        pages.append(buffer.getvalue())
    with ThreadPoolExecutor(2) as pool:  # the account may have 15 uploads in progress
        return list(pool.map(partial(upload_page, base), pages))


def chat(
    base: str,
    model: str,
    messages: list[Message],
    temperature: float,
    effort: str,
    max_tokens: int = 32768,
    usage: list[dict[str, Any]] | None = None,
) -> str:
    body = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "reasoning_effort": effort,
        "max_tokens": max_tokens,
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.environ.get('LLM_API_KEY', 'local')}",
    }
    request = urllib.request.Request(f"{base}/chat/completions", json.dumps(body).encode(), headers)
    with urllib.request.urlopen(request, timeout=1500) as reply:
        data = json.load(reply)
    if isinstance(data, dict) and data.get("usage"):
        print(f"  tokens: {json.dumps(data['usage'])}", flush=True)
        if usage is not None:
            usage.append(data["usage"])
    try:
        return str(data["choices"][0]["message"]["content"] or "")
    except (KeyError, IndexError, TypeError) as e:
        raise ValueError(f"unexpected reply from the server: {str(data)[:200]}") from e


def model_name(base: str) -> str:
    with urllib.request.urlopen(f"{base}/models", timeout=30) as reply:
        return str(json.load(reply)["data"][0]["id"])


def label_doc(
    doc_id: str,
    ask: Callable[[list[Message]], str],
    model: str,
    out: Path,
    retries: int,
    files: list[str] | None = None,
    source: dict[str, Any] | None = None,
    tables: list[str] | None = None,
) -> str | None:
    """Label one document and return None, or the last error (then <id>.error.json replaces any label)."""
    pages = check_quotes.page_texts(doc_id)
    texts = [f"--- PAGE {n} ---\n{page}\n" for n, page in enumerate(pages, 1)]
    if tables:
        texts = [
            f"{text}--- TABLES ON PAGE {n} ---\n{rows}\n" if rows else text
            for n, (text, rows) in enumerate(zip(texts, tables, strict=True), 1)
        ]
    start, end = f"Document id: {doc_id}\n\n", "\nReply with the JSON object only."
    if tables:
        start = f"{TABLES_NOTE}\n{start}"
    content: str | list[dict[str, str]] = start + "".join(texts) + end
    if files:
        content = [{"type": "text", "text": f"{FILES_NOTE}\n{start}"}]
        for text, file_id in zip(texts, files, strict=True):
            content += [{"type": "text", "text": text}, {"type": "file", "file_id": file_id}]
        content.append({"type": "text", "text": end})
    messages: list[Message] = [
        {"role": "system", "content": build_prompt()},
        {"role": "user", "content": content},
    ]

    def check(plan: Plan) -> None:
        bad = check_quotes.missing(plan.model_dump(mode="json"), pages)
        if bad:
            raise ValueError(f"These (page, quote) pairs are not on the page you cited: {bad}")

    error, reply = "", ""
    for attempt in range(1, retries + 2):
        reply = ask(messages)
        error = label_chat.add(doc_id, reply, model, out, log=False, source=source, check=check) or ""
        if not error:
            log_usage(out, label_chat.usage_record(doc_id, model, "local", attempt))
            return None
        messages += [
            {"role": "assistant", "content": reply},
            {"role": "user", "content": f"{error}\nReply with the whole corrected JSON object only."},
        ]
    write_error(out, doc_id, error, reply)
    return error


def main(argv: list[str]) -> int:
    out = label_chat.out_dir(["--out=local", *argv])  # the last --out wins
    if out.name == "gemini-chat":
        print("gemini-chat holds the Gemini labeller B labels: use another --out.")
        return 2
    ids = [a for a in argv if not a.startswith("--")] or [
        d for d in sources() if not label_chat.has_label(out, d)
    ]
    unknown = [d for d in ids if d not in sources()]
    if unknown:
        print(f"Unknown document ids: {unknown}")
        return 2
    try:
        base = label_chat.option(argv, "url", BASE)
        temperature = float(label_chat.option(argv, "temperature", "0.2"))
        retries = int(label_chat.option(argv, "retries", "2"))
        max_tokens = int(label_chat.option(argv, "max-tokens", "32768"))
        model = label_chat.option(argv, "model", "") or model_name(base)
    except (OSError, ValueError, KeyError, IndexError, TypeError) as e:  # bad option, or the server is down
        print(f"Cannot start: {e!r}")
        return 2
    effort = label_chat.option(argv, "effort", "none")
    ask = partial(chat, base, model, temperature=temperature, effort=effort, max_tokens=max_tokens)
    out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for doc_id in ids:
        try:
            files = upload(base, doc_id) if "--files" in argv else None
            tables = page_tables(doc_id) if "--tables" in argv else None
            error = label_doc(doc_id, ask, model, out, retries, files, None, tables)
        except (OSError, ValueError) as e:  # server down or timeout, unreadable or unpinned PDF
            error = repr(e)
        print(f"ok      {doc_id}" if error is None else f"FAILED  {doc_id}: {error[:300]}", flush=True)
        failed += error is not None
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
