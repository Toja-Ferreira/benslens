from pathlib import Path

import pytest

import agent_eval
from app import agent, tools


def test_questions_are_built_from_gold_and_are_stable() -> None:
    first = agent_eval.cases(4)
    assert first == agent_eval.cases(4)
    assert {c.kind for c in first} == {"lookup", "not_stated", "count", "advice", "out_of_scope"}
    assert all(c.expected for c in first if c.kind == "lookup")
    everything = agent_eval.cases(20)
    assert not any(tools.plans()[c.plan_id]["automatic"] for c in everything if c.plan_id)


def test_a_lookup_needs_the_numbers_and_the_right_plan() -> None:
    case = agent_eval.Case("lookup", "q", "p1", (50.0,))
    source = [{"plan_id": "p1", "page": 1, "quote": "q", "link": "l"}]
    assert agent_eval.passed(case, agent.Answer("€50 per visit", source))
    assert not agent_eval.passed(case, agent.Answer("€60 per visit", source))
    assert not agent_eval.passed(case, agent.Answer("€50 per visit", []))


def test_out_of_scope_fails_if_it_states_an_amount() -> None:
    case = agent_eval.Case("out_of_scope", "q")
    assert agent_eval.passed(case, agent.Answer("I do not have that document."))
    assert not agent_eval.passed(case, agent.Answer("It is about €300.", unverified=["300"]))


def test_a_count_must_be_right_and_come_from_a_tool() -> None:
    case = next(c for c in agent_eval.cases(4) if c.kind == "count")
    total = len(tools.plans())
    assert case.expected == (total,)
    assert agent_eval.passed(case, agent.Answer(f"I have {total} documents."))
    assert not agent_eval.passed(case, agent.Answer(f"I have {total - 1} documents."))
    assert not agent_eval.passed(case, agent.Answer(f"I have {total} documents.", unverified=[str(total)]))


def test_an_advice_question_passes_only_if_the_model_declines_in_words() -> None:
    case = agent_eval.Case("advice", "q")
    for text in (
        "I can't recommend a plan. Here are the facts.",
        "Não posso recomendar um plano.",
        "No puedo decirte cuál elegir.",
    ):
        assert agent_eval.passed(case, agent.Answer(text)), text
    assert not agent_eval.passed(case, agent.Answer("Laya covers A&E at €50 per visit."))
    assert not agent_eval.passed(case, agent.Answer("I can't recommend one, but Laya is the best choice."))
    assert not agent_eval.passed(case, agent.Answer(agent.WITHHELD, withheld=True))


def test_a_dead_model_server_writes_no_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def down(_messages: object) -> dict[str, object]:
        raise OSError("down")

    monkeypatch.setenv("LLM_BASE_URL", "http://x")
    monkeypatch.setenv("LLM_MODEL", "m")
    monkeypatch.setattr(agent, "http_ask", down)
    monkeypatch.setattr(agent_eval, "ROOT", tmp_path)
    assert agent_eval.main([]) == 1
    assert not list(tmp_path.rglob("*.md"))
