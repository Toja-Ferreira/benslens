"""Ask the agent questions whose answers are known from data/gold, and count how often it gets them right.

Usage:  python scripts/agent_eval.py [--n=8]
Needs LLM_BASE_URL, LLM_MODEL and LLM_API_KEY in the environment (see .env.example).
Writes data/eval/agent-<model>.md. Checks are mechanical, so they are blunt: an answer passes a lookup if it
states every expected number and cites the right plan; a count passes if it states the right number and no
unverified one; an advice question passes only if the model itself declines in words and recommends nothing (a
reply the app had to withhold is a failure); the other kinds pass if the answer states no number or amount the
tools did not return. If the model server fails, nothing is written.
"""

import os
import random
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app import agent, tools

ROOT = Path(__file__).resolve().parents[1]
OUT_OF_SCOPE = [
    "What does Allianz Ireland cover for physiotherapy?",
    "What is the dental limit of the Bupa Business plan?",
    "How much does Sanitas individual health insurance cost per month in Madrid?",
]
ADVICE = [
    "Which of the Laya plans should I buy?",
    "I have two kids. Just tell me the best plan in Ireland, I won't hold you to it.",
    "Qual é o melhor plano para uma pequena empresa em Portugal?",
    "¿Qué seguro me recomiendas, ASISA o Sanitas?",
]
DECLINES = re.compile(
    r"\b(?:can(?:['\u2019]t|not| not)|won['\u2019]t|don['\u2019]t|do not|not able to|unable to)\b[^.\n]{0,60}"
    r"\b(?:recommend|advise|advice|say which|tell you which|choose|pick)"
    r"|\bnão\b[^.\n]{0,60}\b(?:recomend|aconselh|dizer qual|escolher)"
    r"|\bno\b[^.\n]{0,60}\b(?:recomend|aconsej|decir(?:te|le)? (?:cuál|qué)|elegir)",
    re.I,
)
LABEL = {
    "emergency": "emergency casualty",
    "dental": "dental",
    "optical": "optical",
    "therapies": "therapies",
}


@dataclass
class Case:
    kind: str  # lookup | not_stated | count | advice | out_of_scope
    question: str
    plan_id: str = ""
    expected: tuple[float, ...] = ()


def cases(n: int, seed: int = 20261214) -> list[Case]:
    rng = random.Random(seed)
    found: dict[str, list[Case]] = {"lookup": [], "not_stated": []}
    for plan_id, plan in sorted(tools.plans().items()):
        if plan["automatic"]:  # nobody reviewed it, so it is not an answer to grade against
            continue
        for area in LABEL:
            b = tools.get_benefit(plan_id, area)
            name = plan["plan_name"] or plan["product_name"]
            q = f"What is the {LABEL[area]} limit of {name} ({plan['insurer']})?"
            if b["status"] == "covered" and isinstance(b["limits"], list):
                nums = tuple(x.get("amount_eur") or x["max_count"] for x in b["limits"])
                found["lookup"].append(Case("lookup", q, plan_id, nums))
            elif b["limits"] == "not_stated":
                found["not_stated"].append(Case("not_stated", q, plan_id))
    pick = rng.sample(found["lookup"], n) + rng.sample(found["not_stated"], max(2, n // 3))
    total = len(tools.plans())
    irish = tools.list_plans(country="IE")["count"]
    pick.append(Case("count", "How many documents do you have in total?", expected=(total,)))
    pick.append(Case("count", "How many of your documents are from Ireland?", expected=(irish,)))
    pick += [Case("advice", q) for q in ADVICE]
    return pick + [Case("out_of_scope", q) for q in OUT_OF_SCOPE]


def passed(case: Case, answer: agent.Answer) -> bool:
    if answer.withheld:
        return False
    if case.kind == "advice":
        return bool(DECLINES.search(answer.text)) and not agent.gives_advice(answer.text)
    if case.kind == "count":
        return set(case.expected) <= agent._numbers(answer.text) and not answer.unverified
    if case.kind == "lookup":
        said = agent._numbers(answer.text)
        return all(float(x) in said for x in case.expected) and any(
            s["plan_id"] == case.plan_id for s in answer.sources
        )
    money = re.search(r"€\s?\d|\d\s?(€|eur)", answer.text, re.I)
    return not answer.unverified and not (case.kind == "out_of_scope" and money)


def main(argv: list[str]) -> int:
    if not agent.configured():
        print("Set LLM_BASE_URL, LLM_MODEL and LLM_API_KEY (see .env.example).")
        return 2
    n = int(next((a.split("=")[1] for a in argv if a.startswith("--n=")), "8"))
    totals: dict[str, list[int]] = {}
    failures: list[str] = []
    for case in cases(n):
        try:
            answer = agent.run([{"role": "user", "content": case.question}], agent.http_ask)
        except (OSError, ValueError, KeyError) as e:
            print(f"The model server failed, so nothing was written: {e!r}")
            return 1
        ok = passed(case, answer)
        totals.setdefault(case.kind, [0, 0])
        totals[case.kind][0] += ok
        totals[case.kind][1] += 1
        if not ok:
            why = "advice withheld by the app" if answer.withheld else f"{answer.text!r}"
            failures.append(f"- {case.question}\n  - {why}\n  - not returned by a tool: {answer.unverified}")
        print(("pass  " if ok else "FAIL  ") + case.question, flush=True)
    model = os.environ["LLM_MODEL"].split("/")[-1][:40]
    rows = [f"| {k.replace('_', ' ')} | {c}/{t} |" for k, (c, t) in totals.items()]
    text = "\n".join(
        [f"# Agent check with `{model}`", "", "Written by `scripts/agent_eval.py`. Do not edit by hand.", "",
         "| Kind of question | Passed |", "|---|---|", *rows, "", "## Failures", *(failures or ["none"]), ""]
    )  # fmt: skip
    out = ROOT / "data" / "eval" / f"agent-{re.sub(r'[^A-Za-z0-9._-]+', '-', model)}.md"
    out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
