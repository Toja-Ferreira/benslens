"""Does giving DeepSeek table rows read without a model beat its own PDF parsing?

Usage:  python scripts/trial_tables.py run 1|2   paid: calls DeepSeek, off-peak only, stops at MAX_USD in all
        python scripts/trial_tables.py report    no calls: write data/eval/tables-trial.md

The question, the checks and the pass rule are in docs/decisions.md, committed before the first run.
Outputs go to data/labels/tables-trial/<arm>-<n>/ and are never shown in the app.
"""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

import label_local
from add_document import DEEPSEEK, DEEPSEEK_MODEL
from label_gemini import load_env
from labelling import AUTOMATIC, LABELS, ROOT, sources
from score import score, split_ids

OUT = LABELS / "tables-trial"
LOG = OUT / "usage.jsonl"
ARMS = ("files", "tables")
MAX_USD = 1.0
SILVER, FAMILY, VIP = "ie_irishlife_optimise_silver", "ie_irishlife_myplan_family", "es_axa_vip_pyme"
REPEATS = 3
Plan = dict[str, Any]


def off_peak(now: datetime) -> bool:
    """DeepSeek's half price: outside 01-04 and 06-10 UTC on weekdays. Chinese holidays are ignored."""
    return now.weekday() > 4 or not (1 <= now.hour < 4 or 6 <= now.hour < 10)


def usd(record: dict[str, Any]) -> float:
    """Off-peak price, with no discount counted for cached input, so it errs high."""
    tokens: float = record["prompt_tokens"] * 0.15 + record["completion_tokens"] * 0.60
    pages: int = record["parsed_pages"]
    return tokens / 1e6 + pages * 0.225 / 1000


def charges(plan: Plan, area: str) -> list[tuple[str, float | None]]:
    """(kind, amount or member percentage) of every charge recorded on the area."""
    cover = next(a for a in plan["coverage"] if a["area"] == area)
    return [(c["kind"], (c["money"] or {}).get("amount", c["member_pct"])) for c in cover["cost_sharing"]]


def counts(plan: Plan, area: str) -> list[int | None]:
    return [x["max_count"] for a in plan["coverage"] if a["area"] == area for x in a["limits"]]


def checks(doc_id: str, plan: Plan) -> dict[str, bool]:
    """Mechanical checks, each read off the PDF beforehand. target: the known mistake. guard: must stay right.
    prose: a mistake tables should not affect."""
    if doc_id == SILVER:
        wrong = ("coinsurance", 50) in charges(plan, "telemedicine") or 4 in counts(plan, "telemedicine")
        guards = {
            f"guard {a} has the €1 excess": ("excess", 1) in charges(plan, a)
            for a in ("outpatient_specialist", "dental")
        }
        return {"target telemedicine has no 50% x 4": not wrong, **guards}
    if doc_id == FAMILY:
        free = ("diagnostics", "therapies", "mental_health")
        due = ("outpatient_gp", "outpatient_specialist", "dental")
        return {f"target {a} has no €125 excess": ("excess", 125) not in charges(plan, a) for a in free} | {
            f"guard {a} has the €125 excess": ("excess", 125) in charges(plan, a) for a in due
        }
    network = ("inpatient", "outpatient_gp", "outpatient_specialist", "diagnostics", "emergency", "therapies")
    return {f"prose {a} has no 10-20% charge": not charges(plan, a) for a in network}


def jobs(stage: int) -> list[tuple[str, int, str]]:
    if stage == 1:
        return [(arm, n, d) for n in range(1, REPEATS + 1) for d in (SILVER, FAMILY, VIP) for arm in ARMS]
    return [(arm, 0, d) for d in split_ids("dev") if d.startswith("ie_") for arm in ARMS]


def records() -> list[dict[str, Any]]:
    return [json.loads(x) for x in LOG.read_text(encoding="utf-8").splitlines()] if LOG.exists() else []


def run(stage: int) -> int:
    load_env(ROOT / ".env")
    listed = {e["id"]: e for e in yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8"))} | sources()
    done = {(r["arm"], r["n"], r["id"]) for r in records()}
    OUT.mkdir(parents=True, exist_ok=True)

    def one(job: tuple[str, int, str]) -> None:
        arm, n, doc_id = job
        # shortcut: checked before each document, so up to four already running can pass the cap
        if job in done or sum(map(usd, records())) >= MAX_USD or not off_peak(datetime.now(UTC)):
            print(f"skipped {job}: already done, at the spending cap, or peak hours", flush=True)
            return
        used: list[dict[str, Any]] = []

        def ask(messages: list[label_local.Message]) -> str:
            return label_local.chat(DEEPSEEK, DEEPSEEK_MODEL, messages, 0.2, "high", 100_000, used)

        error: str | None
        files = tables = None
        try:
            if arm == "files":
                files = label_local.upload(DEEPSEEK, doc_id)
            else:
                tables = label_local.page_tables(doc_id)
            folder = OUT / f"{arm}-{n}"
            error = label_local.label_doc(
                doc_id, ask, DEEPSEEK_MODEL, folder, 1, files, listed[doc_id], tables
            )
        except (OSError, ValueError) as e:
            error = repr(e)
        record = {
            "arm": arm,
            "n": n,
            "id": doc_id,
            "attempts": len(used),
            "prompt_tokens": sum(u["prompt_tokens"] for u in used),
            "completion_tokens": sum(u["completion_tokens"] for u in used),
            "parsed_pages": len(files or []),
            "rejected": " ".join(error.split())[:200] if error else None,
        }
        with LOG.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, jobs(stage)))
    print(f"${sum(map(usd, records())):.2f} so far")
    return 0


def load(path: Path) -> Plan:
    plan: Plan = json.loads(path.read_text(encoding="utf-8"))
    return plan


def report() -> str:
    tally: dict[str, dict[str, list[int]]] = {}
    lines = ["# DeepSeek's PDF parsing against table rows read without a model", ""]
    lines += ["Written by `scripts/trial_tables.py`. Do not edit by hand. Rule: `docs/decisions.md`.", ""]
    lines += ["## Stage 1: known mistakes, repeated", ""]
    for arm, n, doc_id in jobs(1):
        path = OUT / f"{arm}-{n}" / f"{doc_id}.json"
        if path.exists():
            for name, ok in checks(doc_id, load(path)).items():
                pair = tally.setdefault(f"{doc_id}: {name}", {}).setdefault(arm, [0, 0])
                pair[0] += ok
                pair[1] += 1
    lines += ["| Check | " + " | ".join(ARMS) + " |", "|---|---|---|"]
    for name, by_arm in tally.items():
        cells = ["{}/{}".format(*by_arm.get(arm, [0, 0])) for arm in ARMS]
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    for kind in ("target", "guard", "prose"):
        rows = [v for k, v in tally.items() if f": {kind} " in k]
        cells = [
            f"{sum(r.get(a, [0, 0])[0] for r in rows)}/{sum(r.get(a, [0, 0])[1] for r in rows)}" for a in ARMS
        ]
        lines.append(f"| **All {kind} checks** | " + " | ".join(cells) + " |")

    lines += ["", "## Stage 2: Irish development documents against the reference answers", ""]
    lines += ["Rules v3 against v2 references: only the difference between the columns means anything.", ""]
    ids = [
        d
        for d in dict.fromkeys(d for _, _, d in jobs(2))
        if all((OUT / f"{a}-0/{d}.json").exists() for a in ARMS)
    ]
    results = {
        a: score([(load(ROOT / f"data/gold/{d}.json"), load(OUT / f"{a}-0/{d}.json")) for d in ids])
        for a in ARMS
    }
    lines += ["| Measure | " + " | ".join(ARMS) + " |", "|---|---|---|"]
    for name in sorted({k for r in results.values() for k in r["counts"]}):
        lines.append(
            f"| {name} | " + " | ".join("{}/{}".format(*results[a]["counts"][name]) for a in ARMS) + " |"
        )
    lines.append(
        "| Invented values | " + " | ".join(str(results[a]["errors"]["invented_value"]) for a in ARMS) + " |"
    )
    lines += ["", f"Documents read by both: {len(ids)}: {', '.join(ids) or 'none'}", "", "## Cost", ""]
    lines += ["| | " + " | ".join(ARMS) + " |", "|---|---|---|"]
    by = {a: [r for r in records() if r["arm"] == a] for a in ARMS}
    rows_ = {
        "Documents sent": [str(len(by[a])) for a in ARMS],
        "Rejected after one correction": [str(sum(bool(r["rejected"]) for r in by[a])) for a in ARMS],
        "Input tokens": [f"{sum(r['prompt_tokens'] for r in by[a]):,}" for a in ARMS],
        "Output tokens": [f"{sum(r['completion_tokens'] for r in by[a]):,}" for a in ARMS],
        "Estimated cost, off-peak": [f"${sum(map(usd, by[a])):.2f}" for a in ARMS],
    }
    lines += [f"| {k} | " + " | ".join(v) + " |" for k, v in rows_.items()]
    return "\n".join([*lines, ""])


def main(argv: list[str]) -> int:
    if argv in (["run", "1"], ["run", "2"]):
        return run(int(argv[1]))
    if argv == ["report"]:
        text = report()
        (ROOT / "data" / "eval" / "tables-trial.md").write_text(text, encoding="utf-8")
        print(text)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
