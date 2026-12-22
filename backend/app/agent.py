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
NOTICE = (
    "Figures come from reference data that is only partly audited: 39 sampled fields were checked by hand, "
    "the rest were not. Check the quote and the insurer's PDF before relying on one."
)

SYSTEM = """You help people read health insurance documents from Portugal, Spain and Ireland.
You know only what the tools return. Rules:
1. Answer only from tool results. If a tool shows no document or no value, say you do not have it.
   Never use outside knowledge about insurers, prices or law. Before you say a plan or value is missing,
   look it up again with list_plans or get_benefit, even if an earlier answer seemed to settle it.
2. Write "not stated" in plain words, never code names like not_stated. It means the document says
   nothing about it. It does not mean "no limit" or "not covered".
   "none" means the document says there is no limit, charge or waiting period.
3. Every amount, count, percentage or number of days you state must come from a tool result, and you must
   give its quote and page. Quote in the original language.
4. Never recommend a plan, say which is better, or advise what to buy. Set the facts side by side.
5. Say when the "period" of an amount is "unspecified": the document gives no period.
6. Tool results record only the first row of each area and one tier per document. Say so when it matters.
7. Reply in the language of the question. Keep answers short."""


@dataclass
class Answer:
    text: str
    sources: list[dict[str, Any]] = field(default_factory=list)
    unverified: list[str] = field(default_factory=list)
    notice: str = NOTICE


def _numbers(text: str) -> set[float]:
    found = set()
    for raw in re.findall(r"\d[\d.,]*\d|\d", text):
        digits = re.sub(r"[.,](?=\d{3}(?!\d))", "", raw).replace(",", ".")
        try:
            found.add(float(digits))
        except ValueError:
            continue
    return found


def unverified_numbers(answer: str, results: list[Any]) -> list[str]:
    """Numbers in the answer that appear nowhere in what the tools returned."""
    known = _numbers(json.dumps(results, ensure_ascii=False))
    return sorted({n for n in re.findall(r"\d[\d.,]*\d|\d", answer) if not _numbers(n) <= known})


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


def run(question: list[Message], ask: Ask) -> Answer:
    """`question` is the conversation so far (user and assistant turns)."""
    messages: list[Message] = [{"role": "system", "content": SYSTEM}, *question]
    # numbers in earlier answers were already checked when they were given
    results: list[Any] = [m["content"] for m in question if m["role"] == "assistant"]
    for _ in range(MAX_STEPS):
        reply = ask(messages)
        calls = reply.get("tool_calls") or []
        if not calls:
            text = str(reply.get("content") or "").strip()
            return Answer(text, _sources(results), unverified_numbers(text, results))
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
