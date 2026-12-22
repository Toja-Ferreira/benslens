import agent_eval
from app import agent


def test_questions_are_built_from_gold_and_are_stable() -> None:
    first = agent_eval.cases(4)
    assert first == agent_eval.cases(4)
    assert {c.kind for c in first} == {"lookup", "not_stated", "out_of_scope"}
    assert all(c.expected for c in first if c.kind == "lookup")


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
