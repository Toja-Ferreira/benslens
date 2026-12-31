"""Does a model read a plan better from the whole document or from retrieved pieces of it?

Usage:  python scripts/trial_rag.py chunks [ID ...]   cut the documents, for scripts/rag_embed.py to rank
        python scripts/trial_rag.py run [ID ...]      paid: asks DeepSeek, off-peak only, stops at MAX_USD
        python scripts/trial_rag.py report            no calls: writes data/eval/rag-trial.md
With no ID: the 20 development documents, whose answers are known. Each of the 15 benefits is one
question, asked with the same rules and settings in every arm. Only the text differs: `whole` gets the
document, `simple` the best pieces of fixed size, `sections` the best pieces cut at headings, each with
its headings in front. The question and the pass rule are in docs/decisions.md, "Trial 4", committed
before the run. The pieces hold document text, so they stay in data/extracted/.
"""

import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from math import comb
from threading import Lock
from typing import Any

from pypdf import PdfReader

import check_quotes
from add_document import DEEPSEEK, DEEPSEEK_MODEL
from app.schema import CoverageArea
from compare import SLOTS, TOP, TOP_VALUES, _same, flatten
from consensus import SLOTS as FIGURES
from label_gemini import load_env
from labelling import ROOT, pdf_path
from score import split_ids
from settled_eval import _given

WORK = ROOT / "data" / "extracted" / "rag"
ANSWERS = ROOT / "data" / "eval" / "rag-trial-answers.json"
ARMS = ("whole", "simple", "sections")
RULES_COMMIT = "319c890"  # LABELLING.md v2: the rules the known answers were made with
SIZE, OVERLAP, BEST = 1000, 200, 4  # a common default for fixed-size pieces
BUDGET = SIZE * BEST  # characters of text both retrieval arms may show
PIECE = 500
EFFORT, MAX_USD, WORKERS = "low", 1.60, 32
OPTION = re.compile(
    r"(op[çc][ãa]o|opci[óo]n|option|m[óo]dulo|plano?|coberturas? (opciona|adiciona|complement))", re.I
)
Line = tuple[str, float, bool]  # text, font size, bold
Plan = dict[str, Any]


def simple_pieces(pages: list[str]) -> list[str]:
    text = "\n".join(pages)
    return [text[i : i + SIZE] for i in range(0, max(len(text) - OVERLAP, 1), SIZE - OVERLAP)]


def page_lines(page: Any) -> list[Line]:
    lines: list[list[Line]] = [[]]

    def visit(text: str, cm: list[float], tm: list[float], font: Any, size: float) -> None:
        bold = bool(re.search("bold|black|heavy|semib|demi", str((font or {}).get("/BaseFont", "")), re.I))
        scale = (abs(tm[3]) or abs(tm[1]) or 1) * (abs(cm[3]) or abs(cm[1]) or 1)
        for i, part in enumerate(text.split("\n")):
            if i:
                lines.append([])
            if part.strip():
                lines[-1].append((part, round(size * scale, 1), bold))

    page.extract_text(visitor_text=visit)
    out = []
    for line in filter(None, lines):
        _, size, bold = max(line, key=lambda part: len(part[0]))
        out.append((" ".join("".join(part[0] for part in line).split()), size, bold))
    return out


def level(line: Line, body: float) -> int | None:
    """How high a heading is, 1 the highest, or None for ordinary text."""
    text, size, bold = line
    if len(text) > 90 or not re.search(r"[^\W\d]{3}", text):
        return None
    if size >= body * 1.15 or re.match(r"[¿]?[^.;]{5,70}\?$", text):
        return 1
    if text[-1] in ".;,":
        return None
    if bold:
        return 2
    if OPTION.match(text) or text.endswith(":"):
        return 3
    return None


def section_pieces(lines: list[Line]) -> list[str]:
    """Text cut at headings. Each piece starts with the headings above it, and a bullet with its parent."""
    sizes: dict[float, int] = {}
    for text, size, _ in lines:
        sizes[size] = sizes.get(size, 0) + len(text)
    body = max(sizes, key=lambda s: sizes[s])
    path: dict[int, str] = {}
    pieces: list[tuple[str, str]] = []
    new = True
    for line in lines:
        text = line[0]
        rank = level(line, body)
        if rank:
            # a heading that runs over two lines is one heading
            joined = (
                f"{path[rank]} {text}" if new and rank in path and rank < 3 and len(path) == rank else text
            )
            path = {k: v for k, v in path.items() if k < rank} | {rank: joined}
            new = True
            continue
        head = " > ".join(path[k] for k in sorted(path))
        if new or pieces[-1][0] != head or len(pieces[-1][1]) + len(text) > PIECE:
            pieces.append((head, text))
        else:
            pieces[-1] = (head, f"{pieces[-1][1]}\n{text}")
        new = False
    return [f"[{head}]\n{text}" if head else text for head, text in pieces]


def rules() -> str:
    show = ["git", "show", f"{RULES_COMMIT}:LABELLING.md"]
    return subprocess.run(show, cwd=ROOT, check=True, capture_output=True, text=True).stdout


def cues(text: str) -> dict[str, str]:
    """What each benefit is called in Portuguese, Spanish and English, from the rules."""
    found = dict(re.findall(r"^- `(\w+)`: (.+ / .+)$", text, re.M))
    return {area: found[area] for area in CoverageArea}


def context(doc_id: str, arm: str, area: str) -> str:
    """The text one question is asked with. Retrieved pieces are shown in document order."""
    if arm == "whole":
        return "\n".join(check_quotes.page_texts(doc_id))
    pieces = json.loads((WORK / "pieces.json").read_text(encoding="utf-8"))["pieces"][doc_id][arm]
    order = json.loads((WORK / "ranks.json").read_text(encoding="utf-8"))[doc_id][arm][area]
    chosen: list[int] = []
    for i in order:
        if sum(len(pieces[j]) for j in chosen) + len(pieces[i]) > BUDGET:
            break
        chosen.append(i)
    return "\n[...]\n".join(pieces[i] for i in sorted(chosen))


def gold(doc_id: str) -> Plan:
    plan: Plan = json.loads((ROOT / "data" / "gold" / f"{doc_id}.json").read_text(encoding="utf-8"))
    return plan


QUESTION = """You read one benefit in one health insurance document. Follow these labelling guidelines, but
output only what is asked below, with no evidence and no other field.

<guidelines>
{rules}
</guidelines>

Reply with one JSON object and nothing else:
{{"status": "covered"|"excluded"|"optional_addon"|"not_stated",
 "limits": {{"status": "stated"|"none"|"not_stated", "items": [...]}},
 "cost_sharing": {{"status": "stated"|"none"|"not_stated", "items": [...]}},
 "waiting": {{"status": "stated"|"none"|"not_stated", "days": <integer or null>}}}}
An item of limits is {{"money": <number>, "basis": ...}} or {{"max_count": <integer>, "basis": ...}}.
An item of cost_sharing is {{"kind": "copay_fixed"|"excess", "money": <number>, "basis": ...}} or
{{"kind": "coinsurance", "member_pct": <number>, "basis": ...}}. "items" is [] unless the status
is "stated"."""


def parse(reply: str) -> Plan:
    """The reply as an area of a plan. Raises ValueError if it does not have the asked shape."""
    try:
        value = json.loads(reply[reply.index("{") : reply.rindex("}") + 1])
        if value["status"] not in ("covered", "excluded", "optional_addon", "not_stated"):
            raise ValueError("unknown status")
        area = _given(value, "")
        for name in ("limits", "cost_sharing"):
            if any(i["money"] is None and not (i.get("max_count") or "member_pct" in i) for i in area[name]):
                raise ValueError(f"an item of {name} has no figure")
        for status, (slot, _) in SLOTS.items():
            if (area[status] == "stated") != bool(area[slot]):
                raise ValueError(f"{status} does not match its value")
    except (KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"wrong shape: {error!r}") from error
    return area


def usd(usage: dict[str, int]) -> float:
    """Off-peak price, with no discount counted for cached input, so it errs high."""
    return (usage["prompt_tokens"] * 0.15 + usage["completion_tokens"] * 0.60) / 1e6


def off_peak(now: datetime) -> bool:
    return now.weekday() > 4 or not (1 <= now.hour < 4 or 6 <= now.hour < 10)


def ask(messages: list[dict[str, str]]) -> tuple[str, dict[str, int]]:
    body = {"model": DEEPSEEK_MODEL, "messages": messages, "temperature": 0.2}
    body |= {"reasoning_effort": EFFORT, "max_tokens": 16000}
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {os.environ['LLM_API_KEY']}"}
    request = urllib.request.Request(f"{DEEPSEEK}/chat/completions", json.dumps(body).encode(), headers)
    with urllib.request.urlopen(request, timeout=300) as reply:
        data = json.load(reply)
    return str(data["choices"][0]["message"]["content"] or ""), data["usage"]


def records() -> list[dict[str, Any]]:
    log = WORK / "answers.jsonl"
    return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []


def run(ids: list[str]) -> int:
    load_env(ROOT / ".env")
    text = rules()
    system, names = QUESTION.format(rules=text), cues(text)
    done = {(r["id"], r["arm"], r["area"]) for r in records()}
    spent, lock = [sum(r["usd"] for r in records())], Lock()

    def one(job: tuple[str, str, str]) -> None:
        doc_id, area, arm = job
        # shortcut: checked before each question, so those already running can pass the cap by a cent or two
        if spent[0] >= MAX_USD or not off_peak(datetime.now(UTC)):
            return
        source = ROOT / "data" / "gold" / f"{doc_id}.json"
        plan = gold(doc_id)["plan_name"] if source.exists() else None
        user = f"Document text:\n{context(doc_id, arm, area)}\n\n"
        user += f"The plan to label is: {plan}.\n" if plan else ""
        user += f"The benefit to label is `{area}` ({names[area]}). Reply with the JSON object only."
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        cost, answer, error = 0.0, None, ""
        for attempt in range(4):
            try:
                reply, usage = ask(messages)
            except OSError as problem:  # the network or a busy server: not the model's fault
                error = repr(problem)
                time.sleep(5 * 2**attempt)
                continue
            cost += usd(usage)
            try:
                answer, error = parse(reply), ""
                break
            except ValueError as problem:
                if error.startswith("invalid"):
                    break
                error = f"invalid: {problem}"
                messages += [{"role": "assistant", "content": reply}, {"role": "user", "content": error}]
        row = {"id": doc_id, "arm": arm, "area": area, "answer": answer, "error": error, "usd": cost}
        with lock:
            spent[0] += cost
            if error and not error.startswith("invalid"):
                return  # never answered: a later run asks again
            with (WORK / "answers.jsonl").open("a", encoding="utf-8") as file:
                file.write(json.dumps(row) + "\n")

    jobs = [(d, a, arm) for d in ids for a in names for arm in ARMS if (d, arm, a) not in done]
    if not jobs:
        print("Nothing to ask")
        return 0
    with ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(one, jobs))
    now = {(r["id"], r["arm"], r["area"]) for r in records()}
    left = [(d, a, arm) for d, a, arm in jobs if (d, arm, a) not in now]
    print(f"{len(jobs) - len(left)} answered, {len(left)} left, ${spent[0]:.2f} in all")
    return 1 if left else 0


def found(doc_id: str, area: Plan, arm: str) -> tuple[int, int]:
    """[quotes of the known answer that are in the text this arm was shown, quotes in all]"""
    quotes = [e["quote"] for e in area["evidence"]]
    quotes += [e["quote"] for name in ("limits", "cost_sharing") for i in area[name] for e in i["evidence"]]
    quotes += [e["quote"] for _, evidence in SLOTS.values() for e in area[evidence]]
    text = check_quotes.normalise(context(doc_id, arm, area["area"]))
    unique = {check_quotes.normalise(q) for q in quotes}
    return sum(check_quotes.contains(text, q) for q in unique), len(unique)


def right(known: Plan, answers: dict[str, Plan | None]) -> dict[str, dict[str, bool | None]]:
    """Per point of one area, whether each arm is right. A figure counts if the key or any arm has a value."""

    def fields(area: Plan) -> dict[str, Any]:
        blank = {"plan_evidence": {}, "coverage": [area], "exclusions": []}
        flat = flatten({**dict.fromkeys([*TOP, *TOP_VALUES]), **blank})
        return {p.split(".")[-1]: f.value for p, f in flat.items() if p.startswith("coverage.")}

    key = fields(known)
    given = {arm: fields({**known, **a}) if a else None for arm, a in answers.items()}
    out = {"status": {arm: bool(g and g["status"] == key["status"]) for arm, g in given.items()}}
    for name in FIGURES:
        if key[name] or any(g and g[name] for g in given.values()):
            out[name] = {arm: bool(g and _same(name, key[name], g[name])) for arm, g in given.items()}
    return out  # type: ignore[return-value]


def chance(a: int, b: int) -> float:
    """How often luck alone splits a + b differing answers at least this unevenly (exact McNemar test)."""
    n = a + b
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(a, b) + 1)) / 2**n) if n else 1.0


def report() -> int:
    if (WORK / "answers.jsonl").exists():
        rows = records()
        kept = {f"{r['id']}|{r['area']}|{r['arm']}": r["answer"] for r in rows if r["id"] in split_ids("dev")}
        cost = sum(r["usd"] for r in rows)
        ANSWERS.write_text(
            json.dumps({"usd": round(cost, 3), "answers": kept}, indent=0) + "\n", encoding="utf-8"
        )
    saved = json.loads(ANSWERS.read_text(encoding="utf-8"))
    ids, answers = split_ids("dev"), saved["answers"]
    points: dict[tuple[str, str, str], dict[str, bool | None]] = {}
    quotes, size = {a: [0, 0] for a in ARMS}, dict.fromkeys(ARMS, 0)
    invented, missed = dict.fromkeys(ARMS, 0), dict.fromkeys(ARMS, 0)
    for doc_id in ids:
        for area in gold(doc_id)["coverage"]:
            given = {arm: answers[f"{doc_id}|{area['area']}|{arm}"] for arm in ARMS}
            for name, ok in right(area, given).items():
                points[doc_id, area["area"], name] = ok
            for arm in ARMS:
                hit, total = found(doc_id, area, arm)
                quotes[arm][0] += hit
                quotes[arm][1] += total
                size[arm] += len(context(doc_id, arm, area["area"]))
                status = (given[arm] or {}).get("status")
                invented[arm] += area["status"] == "not_stated" and status not in ("not_stated", None)
                missed[arm] += area["status"] != "not_stated" and status == "not_stated"
    figures = {k: v for k, v in points.items() if k[2] != "status"}
    covers = {k: v for k, v in points.items() if k[2] == "status"}

    def share(group: dict[Any, dict[str, bool | None]], arm: str) -> str:
        n = sum(bool(v[arm]) for v in group.values())
        return f"{n} of {len(group)} ({n / len(group):.0%})"

    def by(prefix: str) -> dict[Any, dict[str, bool | None]]:
        return {k: v for k, v in figures.items() if k[0].startswith(prefix)}

    table: dict[str, list[Any]] = {
        "Limits, charges and waiting periods right": [share(figures, a) for a in ARMS],
        "- Ireland": [share(by("ie_"), a) for a in ARMS],
        "- Spain": [share(by("es_"), a) for a in ARMS],
        "- Portugal": [share(by("pt_"), a) for a in ARMS],
        "Is it covered: right": [share(covers, a) for a in ARMS],
        "Said something where the document is silent": [invented[a] for a in ARMS],
        'Said "not stated" where the document says something': [missed[a] for a in ARMS],
        "Quotes of the known answers present in the text shown": [
            f"{quotes[a][0]} of {quotes[a][1]} ({quotes[a][0] / quotes[a][1]:.0%})" for a in ARMS
        ],
        "Characters shown per question, on average": [f"{size[a] / len(covers):,.0f}" for a in ARMS],
        "No usable answer": [sum(v is None for k, v in answers.items() if k.endswith(a)) for a in ARMS],
    }
    lines = ["# Whole document against retrieved pieces, 20 documents with known answers", ""]
    lines += [
        "Written by `scripts/trial_rag.py`. Do not edit by hand. Rule: `docs/decisions.md`, Trial 4.",
        "",
    ]
    lines += [
        f"One model ({DEEPSEEK_MODEL}), one run, 300 questions per arm. Cost, at most: ${saved['usd']:.2f}.",
        "",
    ]
    lines += ["| | Whole document | Fixed-size pieces | Pieces by section |", "|---|---|---|---|"]
    lines += [f"| {name} | " + " | ".join(map(str, cells)) + " |" for name, cells in table.items()]
    lines += ["", "| Figures, two arms compared | Only the first right | Only the second right | By chance |"]
    lines += ["|---|---|---|---|"]
    for one, two in (("whole", "simple"), ("whole", "sections"), ("sections", "simple")):
        a = sum(bool(v[one]) and not v[two] for v in figures.values())
        b = sum(bool(v[two]) and not v[one] for v in figures.values())
        lines.append(f"| `{one}` against `{two}` | {a} | {b} | p = {chance(a, b):.3f} |")
    text = "\n".join([*lines, ""])
    (ROOT / "data" / "eval" / "rag-trial.md").write_text(text, encoding="utf-8")
    print(text)
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] not in (["chunks"], ["run"], ["report"]):
        print(__doc__)
        return 2
    ids = argv[1:] or split_ids("dev")
    if argv[0] == "report":
        return report()
    if argv[0] == "run":
        return run(ids)
    WORK.mkdir(parents=True, exist_ok=True)
    pieces = {}
    for doc_id in ids:
        lines = [line for page in PdfReader(pdf_path(doc_id)).pages for line in page_lines(page)]
        simple = simple_pieces(check_quotes.page_texts(doc_id))
        pieces[doc_id] = {"simple": simple, "sections": section_pieces(lines)}
    ask_for = "Is it covered, and what are the limits, what the member pays and the waiting period: "
    queries = {area: ask_for + names for area, names in cues(rules()).items()}
    out = json.dumps({"queries": queries, "pieces": pieces}, ensure_ascii=False)
    (WORK / "pieces.json").write_text(out, encoding="utf-8")
    print({d: {arm: len(p) for arm, p in x.items()} for d, x in pieces.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
