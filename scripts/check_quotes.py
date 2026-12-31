"""Check that every quote in a label file appears on the page it cites.

Usage:  python scripts/check_quotes.py [FILE_OR_DIR ...]   (default: data/labels and data/gold)
Case, spacing and punctuation are ignored. Spelling, accents and numbers are not (LABELLING.md §11); a quote
that differs only in accents is still a failure, but is named as such. Needs the pinned PDFs (make download).
The default run checks everything and writes data/eval/quote-check.md. Bad quotes in a model's scored output
(data/labels/*-eval) are reported there but do not fail the run: they are a result, not something to correct.
Nor do quotes that scripts/pair.py found it cannot check and listed in the published plan: it hides them, or
shows them as read by Claude on a picture of the page ("seen", from data/settled.yaml).
Nor does an old trial reading of a PDF that a new edition has since replaced (OLD_EDITION): still reported.
"""

import json
import logging
import re
import sys
import unicodedata
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from pypdf import PdfReader
from pypdf.errors import PyPdfError

from labelling import LABELS, ROOT, pdf_path

# read from the July 2026 edition; in the January 2027 one its bad quote is on page 3 (decisions.md, row 70)
OLD_EDITION = {"tables-1/ie_irishlife_optimise_silver.json"}

logging.getLogger("pypdf").setLevel(logging.ERROR)  # font warnings; a page it cannot read fails its quotes


def normalise(text: str) -> str:
    """Drop case, spacing and punctuation, but never change what a number says."""
    text = unicodedata.normalize("NFKC", text).casefold()
    text = re.sub(r"(?<!\d)[.,]|[.,](?!\d)", " ", text)  # keep separators inside numbers
    text = re.sub(r"(?<=\d)(?:[^\w.,%]|_)+(?=\d)", "|", text)  # keep neighbouring numbers apart
    return re.sub(r"[^\w.,%|]|_", "", text)


def contains(page: str, quote: str) -> bool:
    """Both normalised. A quote may not start or end in the middle of a number."""
    if not quote:
        return False
    before = r"(?<![\d.,])" if quote[0].isdigit() else ""
    after = r"(?![.,]?\d)" if quote[-1].isdigit() else ""
    return re.search(before + re.escape(quote) + after, page) is not None


def quotes(node: Any) -> Iterator[tuple[int, str]]:
    if isinstance(node, dict):
        if isinstance(node.get("quote"), str) and isinstance(node.get("page"), int):
            yield node["page"], node["quote"]
        node = list(node.values())
    if isinstance(node, list):
        for child in node:
            yield from quotes(child)


def missing(label: Any, pages: list[str]) -> list[tuple[int, str]]:
    """The (page, quote) pairs that are not on their cited page."""
    text = [normalise(p) for p in pages]
    return [
        (page, quote)
        for page, quote in quotes(label)
        if not (0 < page <= len(text) and contains(text[page - 1], normalise(quote)))
    ]


def without_accents(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def reason(page: int, quote: str, pages: list[str]) -> str:
    plain = [without_accents(p) for p in pages]
    only_accents = not missing({"page": page, "quote": without_accents(quote)}, plain)
    return "accents differ on" if only_accents else "not on"


def page_texts(doc_id: str) -> list[str]:
    return [page.extract_text() or "" for page in PdfReader(pdf_path(doc_id)).pages]


def listed_as_uncheckable(file: Path) -> list[list[Any]]:
    published = LABELS / "automatic" / file.name
    if file.parent.name not in ("claude", "deepseek-auto", "automatic") or not published.exists():
        return []
    plan = json.loads(published.read_text(encoding="utf-8"))
    seen: list[list[Any]] = plan.get("seen", [])
    return seen if file.parent.name == "automatic" else [*plan.get("uncheckable", []), *seen]


def label_files(paths: list[Path]) -> list[Path]:
    found = [f for p in paths for f in (sorted(p.rglob("*.json")) if p.is_dir() else [p])]
    return [f for f in found if not f.name.endswith(".error.json")]


def report(rows: dict[str, list[int]], problems: list[str]) -> str:
    return "\n".join(
        [
            "# Quotes found on the page they cite",
            "",
            "Written by `scripts/check_quotes.py`. Do not edit by hand.",
            "Spelling, accents and numbers must match.",
            "",
            "| Folder | Files | Quotes | Problems |",
            "|---|---|---|---|",
            *[f"| `{name}` | {f} | {q} | {b} |" for name, (f, q, b) in sorted(rows.items())],
            "",
            *(problems or ["No problems."]),
            "",
        ]
    )


def main(argv: list[str]) -> int:
    defaults = [p for p in (LABELS, ROOT / "data" / "gold") if p.exists()]
    files = label_files([Path(a) for a in argv] or defaults)
    if not files:
        print("No label files found: nothing was checked.")
        return 1
    total, bad, known = 0, 0, 0
    rows: dict[str, list[int]] = {}
    problems: list[str] = []
    for file in files:
        row = rows.setdefault(file.parent.name, [0, 0, 0])
        row[0] += 1
        try:
            label = json.loads(file.read_text(encoding="utf-8"))
            pages = page_texts(file.stem)
            wrong = missing(label, pages)
        except (OSError, ValueError, StopIteration, PyPdfError) as error:  # unreadable, or not the pinned PDF
            print(f"{file}: cannot check: {error!r}")
            bad += 1  # never excused, whoever wrote the file: nothing was checked
            row[2] += 1
            problems.append(f"- `{file.parent.name}/{file.name}`: cannot check")
            continue
        found = len(list(quotes(label)))
        total += found
        row[1] += found
        row[2] += len(wrong)
        excused = listed_as_uncheckable(file)
        old = f"{file.parent.name}/{file.name}" in OLD_EDITION
        if not argv and (file.parent.name.endswith("-eval") or old):
            known += len(wrong)
        else:
            hidden = sum([page, quote] in excused for page, quote in wrong)
            known += hidden
            bad += len(wrong) - hidden
        for page, quote in wrong:
            why = f"{reason(page, quote, pages)} page {page}"
            print(f"{file}: {why}: {quote!r}")
            problems.append(f"- `{file.parent.name}/{file.name}`, {why}: {quote!r}")
    print(f"{len(files)} files, {total} quotes, {bad} problems, {known} known (scored, hidden or seen)")
    if not argv:
        out = ROOT / "data" / "eval" / "quote-check.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report(rows, problems), encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
