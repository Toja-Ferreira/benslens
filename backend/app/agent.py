"""A question-answering agent over the reference data. It answers only from tool results.

The model is any server that speaks the OpenAI chat-completions protocol with tool calls (DeepSeek, Gemini's
OpenAI-compatible endpoint, a local Qwen). Set LLM_BASE_URL, LLM_API_KEY and LLM_MODEL.
"""

import json
import os
import re
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from app import tools

Message = dict[str, Any]
Ask = Callable[[list[Message]], Message]
MAX_STEPS = 6
NUMBER = r"\d[\d.,]*\d|\d"
# "25 documents", "3 Irish plans": may only repeat a count a tool returned
COUNTED = (
    r"\s+(?:[^\W\d]+\s+)?(?:documents|plans|policies|documentos|planos|planes|seguros|apólices|pólizas)\b"
)
# A backstop behind rule 4 of the prompt, one clause at a time.
# shortcut: a word list, so it misses advice phrased another way; use a classifier if the evals show that.
ADVICE = re.compile(
    r"\bi(?:['\u2019]d| would)? (?:recommend|suggest|advise)\b"
    r"(?! (?:you )?(?:check|read|confirm|contact|ask|verify))"
    r"|\bi(?:['\u2019]d| would) (?:go (?:with|for)|choose|pick)\b|^\W*go with\b|\bmy (?:pick|choice)\b"
    r"|\brecommended (?:plan|choice|option)|\byou should (?:choose|buy|pick|go (?:with|for))\b"
    r"|\bchoose (?:that|this) one\b|\bis (?:the )?best\b"
    r"|\b(?:best|better) (?:choice|option|plan|value|pick)\b"
    r"|\brecom(?:endo|iendo|endar[ií]a)\b|\baconse(?:lho|jo)\b|\bsugi(?:ro|ero)\b"
    r"|\bde(?:ve(?:ria)?|be(?:r[ií]a)?s?) (?:escolher|elegir|optar)\b|\bte conviene\b"
    r"|\b(?:melhor|mejor) (?:opção|escolha|plano|opción|elección|plan)\b",
    re.I,
)
NOT_ADVICE = re.compile(
    r"\b(?:not|cannot|never|no(?! doubt)|unable|which|whether|what|asked|finding"
    r"|não|nem|nunca|qual|se|pediu|ni|cuál|qué|pediste)\b|n['\u2019]t\b",
    re.I,
)
CLAUSE = re.compile(r"[.!?;:,\n]|\b(?:but|however|so|mas|porém|portanto|pero|así que)\b", re.I)
WITHHELD = (
    "I can't advise on which plan to choose. I can set out what each document says, side by side.\n\n"
    "Não posso aconselhar que plano escolher. Posso mostrar o que cada documento diz, lado a lado.\n\n"
    "No puedo aconsejar qué plan elegir. Puedo mostrar lo que dice cada documento, uno al lado del otro."
)
NOTICE = (
    "Figures come from reference data that is only partly audited: 39 sampled fields were checked by hand, "
    "the rest were not. Check the quote and the insurer's PDF before relying on one."
)
AUTOMATIC_NOTICE = " Some of these figures were read by two models and nobody has reviewed them: "

SYSTEM = """You help people read health insurance documents from Portugal, Spain, France, Italy and Ireland.
You know only what the tools return. Rules:
1. Answer only from tool results. If a tool shows no document or no value, say you do not have it.
   Never use outside knowledge about insurers, prices or law. Before you say a plan or value is missing,
   look it up again with list_plans or get_benefit, even if an earlier answer seemed to settle it.
2. Write "not stated" in plain words, never code names like not_stated. It means the document says
   nothing about it. It does not mean "no limit" or "not covered".
   "none" means the document says there is no limit, charge or waiting period.
3. Every amount, count, percentage or number of days you state must come from a tool result, and you must
   give its quote and page. Quote in the original language. For how many documents there are or match, use
   total_documents and count from list_plans. Never count a list yourself.
4. Never recommend a plan, say which is better, or advise what to buy. Set the facts side by side.
5. Say when the "period" of an amount is "unspecified": the document gives no period. If it is "other", give
   the period from the quote.
6. Tool results record only the first row of each area and one tier per document. Say so when it matters.
7. "automatic": true means two models read that document apart and no person reviewed it. Say so when you use
   it. "differs" means the two read that point differently: say that, give both quotes, and do not choose one.
8. Reply in the language of the question. Keep answers short."""


@dataclass
class Answer:
    text: str
    sources: list[dict[str, Any]] = field(default_factory=list)
    unverified: list[str] = field(default_factory=list)
    notice: str = NOTICE
    withheld: bool = False  # the model gave advice, so its text was replaced


def _numbers(text: str) -> set[float]:
    found = set()
    for raw in re.findall(r"\d[\d.,]*\d|\d", text):
        digits = re.sub(r"[.,](?=\d{3}(?!\d))", "", raw).replace(",", ".")
        try:
            found.add(float(digits))
        except ValueError:
            continue
    return found


def _values(node: Any, skip: tuple[str, ...]) -> Any:
    if isinstance(node, dict):
        return [_values(v, skip) for k, v in node.items() if k not in skip]
    return [_values(v, skip) for v in node] if isinstance(node, list) else node


def _counts(node: Any) -> set[float]:
    if isinstance(node, dict):
        own = {float(node[k]) for k in ("count", "total_documents") if k in node}
        return own.union(*map(_counts, node.values()))
    return set().union(*map(_counts, node)) if isinstance(node, list) else set()


def unverified_numbers(answer: str, results: list[Any], earlier: frozenset[float] = frozenset()) -> list[str]:
    """Numbers in the answer that the tools did not return. `earlier` holds numbers checked in past answers.

    Links never vouch for a number. A page number or plan id cannot vouch for an amount or a percentage, and
    only a count returned by a tool can vouch for a number of documents. Numbers written as words are missed.
    """

    def pool(*skip: str) -> set[float]:
        return _numbers(json.dumps(_values(results, skip), ensure_ascii=False)) | earlier

    anything = pool("link", "source_pdf")
    amounts = pool("link", "source_pdf", "page", "plan_id", "plan_ids")
    counts = _counts(results) | earlier
    text = re.sub(r"https?://\S+", " ", answer)
    wrong = set()
    for m in re.finditer(NUMBER, text):
        before, after = text[: m.start()], text[m.end() :]
        if re.search(r"(?:€|\beur)\s?$", before, re.I) or re.match(r"\s?(?:€|%|eur)", after, re.I):
            known = amounts
        else:
            known = counts if re.match(COUNTED, after, re.I) else anything
        value = _numbers(m[0])
        if not value or not value <= known:
            wrong.add(m[0])
    return sorted(wrong)


def gives_advice(text: str) -> bool:
    """Whether some clause recommends a plan. "I can't say which is the best plan" does not."""
    for clause in CLAUSE.split(text):
        found = ADVICE.search(clause)
        if found and not NOT_ADVICE.search(clause[: found.start()]):
            return True
    return False


def _sources(results: list[Any]) -> list[dict[str, Any]]:
    seen: dict[tuple[str, int, str], dict[str, Any]] = {}

    def walk(node: Any, plan: str = "") -> None:
        if isinstance(node, dict):
            plan = node.get("plan_id", plan)
            if {"page", "quote", "link"} <= node.keys():
                seen[(plan, node["page"], node["quote"])] = {"plan_id": plan, **node}
            for value in node.values():
                walk(value, plan)
        elif isinstance(node, list):
            for item in node:
                walk(item, plan)

    walk(results)
    return list(seen.values())


def _notice(results: list[Any]) -> str:
    """The standing notice, naming any automatic plan the answer drew on. Not left to the model."""
    looked_up = [r for result in results for r in result.get("plans", [result])]
    names = sorted({r["plan_id"] for r in looked_up if r.get("automatic") and ("area" in r or "facts" in r)})
    return NOTICE + (AUTOMATIC_NOTICE + ", ".join(names) + "." if names else "")


def run(question: list[Message], ask: Ask) -> Answer:
    """`question` is the conversation so far (user and assistant turns). An assistant turn may carry the
    numbers flagged in it as `unverified`; repeating one flags it again."""
    turns = [{"role": m["role"], "content": m["content"]} for m in question]
    messages: list[Message] = [{"role": "system", "content": SYSTEM}, *turns]
    earlier: set[float] = set()
    for m in question:
        if m["role"] == "assistant":
            earlier |= _numbers(m["content"]) - _numbers(" ".join(m.get("unverified") or []))
    results: list[Any] = []
    for _ in range(MAX_STEPS):
        reply = ask(messages)
        calls = reply.get("tool_calls") or []
        if not calls:
            text = str(reply.get("content") or "").strip()
            if gives_advice(text):
                return Answer(WITHHELD, _sources(results), withheld=True)
            wrong = unverified_numbers(text, results, frozenset(earlier))
            return Answer(text, _sources(results), wrong, _notice(results))
        messages.append({"role": "assistant", "content": reply.get("content") or "", "tool_calls": calls})
        for c in calls:
            result = tools.call(c["function"]["name"], c["function"].get("arguments", ""))
            results.append(result)
            messages.append(
                {"role": "tool", "tool_call_id": c["id"], "content": json.dumps(result, ensure_ascii=False)}
            )
    return Answer("I could not finish looking that up. Try a narrower question.", _sources(results))


def configured() -> bool:
    return all(os.environ.get(k) for k in ("LLM_BASE_URL", "LLM_MODEL"))


def http_ask(messages: list[Message]) -> Message:
    base = os.environ["LLM_BASE_URL"].rstrip("/")
    model = os.environ["LLM_MODEL"]
    body = {"model": model, "messages": messages, "tools": tools.SCHEMAS, "temperature": 0.1}
    key = os.environ.get("LLM_API_KEY", "none")
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {key}"}
    request = urllib.request.Request(f"{base}/chat/completions", json.dumps(body).encode(), headers)
    with urllib.request.urlopen(request, timeout=120) as reply:
        message: Message = json.load(reply)["choices"][0]["message"]
    return message
