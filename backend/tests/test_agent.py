import json
from collections.abc import Iterator
from types import SimpleNamespace
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app import agent, main, tools
from app.main import app

PLAN = "ie_laya_companycare_plus"


@pytest.fixture(autouse=True)
def reset() -> Iterator[None]:
    main._asked.clear()
    yield
    app.dependency_overrides.clear()


def test_every_plan_loads_and_is_listed() -> None:
    assert sum(not p["automatic"] for p in tools.plans().values()) == 26
    assert {p["country"] for p in tools.list_plans()["plans"]} == {"PT", "ES", "FR", "IT", "IE"}
    assert [p["plan_id"] for p in tools.list_plans(country="IE", query="laya")["plans"]] == [
        "ie_laya_companycare_advanced",
        "ie_laya_companycare_plus",
        "ie_laya_companyhealth",
    ]


def test_the_chat_is_told_what_claude_settled_and_why_the_rest_is_open() -> None:
    settled = tools.get_benefit("pt_medis_light", "outpatient_gp")
    assert settled["settled_by_claude"] == ["outpatient_gp"] and "why_not_confirmed" not in settled
    still_open = tools.get_benefit("pt_medis_light", "telemedicine")
    assert still_open["status"] == "differs"
    assert "Médis Dental list" in still_open["why_not_confirmed"]["telemedicine"]
    assert "settled_by_claude" not in tools.get_plan(PLAN)


def test_a_plan_nobody_could_read_is_listed_by_name_and_link_only() -> None:
    found = tools.list_plans(country="PT", query="asisa")
    unread = {p["plan_id"] for p in found["name_only"]}
    assert "pt_asisa_essencial" in unread and not unread & set(tools.plans())
    assert found["count"] == len(found["plans"])  # counts are of documents that were read
    for result in (tools.get_plan("pt_asisa_essencial"), tools.get_benefit("pt_asisa_essencial", "dental")):
        assert "not read" in result["error"] and result["url"].startswith("https://")
        assert "status" not in result and "facts" not in result


def test_a_benefit_carries_its_quote_page_and_a_link_to_the_pdf() -> None:
    result = tools.get_benefit(PLAN, "emergency")
    limit = result["limits"][0]
    assert limit["amount_eur"] == 50 and limit["period"] == "per_visit"
    evidence = limit["evidence"][0]
    assert evidence["page"] == 2 and "€50" in evidence["quote"]
    assert evidence["link"].endswith("#page=2") and evidence["link"].startswith("https://")


def test_not_stated_is_kept_apart_from_none() -> None:
    result = tools.get_benefit(PLAN, "emergency")
    assert result["waiting"] == "not_stated"
    assert tools.get_benefit(PLAN, "diagnostics")["limits"] == "none"


def test_unknown_ids_and_areas_return_errors_the_model_can_read() -> None:
    assert "plan_ids" in tools.get_plan("nope")
    assert "areas" in tools.get_benefit(PLAN, "hair")
    assert "error" in tools.call("get_benefit", "not json")
    assert "error" in tools.call("drop_tables", "{}")


def test_compare_refuses_a_fifth_plan_instead_of_dropping_it() -> None:
    four = tools.compare(list(tools.plans())[:4], "dental")
    assert four["count"] == len(four["plans"]) == 4
    assert "at most 4" in tools.compare(list(tools.plans())[:5], "dental")["error"]


def test_list_plans_returns_its_own_count() -> None:
    laya = tools.list_plans(query="laya")
    assert (laya["count"], laya["total_documents"]) == (3, len(tools.plans()))
    assert tools.list_plans(query="bupa")["count"] == 0


def test_no_excess_is_told_apart_from_silence_and_none_carries_its_quote() -> None:
    for plan_id, p in tools.plans().items():
        facts = tools.get_plan(plan_id)["facts"]
        if not p["general_excess"]:
            assert facts["general_excess"] == p["general_excess_status"]
    diagnostics = tools.get_benefit(PLAN, "diagnostics")
    assert diagnostics["limits"] == "none" and diagnostics["limits_none_evidence"][0]["quote"]


def test_caveats_match_the_gold_they_correct_and_reach_the_answer() -> None:
    raw = json.loads((tools.gold_dir().parent / "caveats.json").read_text(encoding="utf-8"))
    for c in raw:
        if "flag" in c:
            assert c["flag"] in tools.plans()[c["plan_id"]]["flags"]
            continue
        gold = json.loads((tools.gold_dir() / f"{c['plan_id']}.json").read_text(encoding="utf-8"))
        item = next(a for a in gold["coverage"] if a["area"] == c["area"])[c["slot"]][c["index"]]
        assert item["basis"] == c["recorded"], c["plan_id"]  # gold was fixed: drop the caveat
        assert any(c["quote_has"] in e["quote"] for e in item["evidence"]), c["plan_id"]
        shown = tools.get_benefit(c["plan_id"], c["area"])[c["slot"]]
        if c.get("remove"):
            assert shown == "not_stated"
        else:
            assert shown[c["index"]]["period"] == c["period"]


def test_the_cap_for_treatment_abroad_is_only_shown_there() -> None:
    plan_id = "ie_irishlife_business_plan_extra"
    assert tools.get_benefit(plan_id, "inpatient")["limits"] == "not_stated"
    assert tools.get_benefit(plan_id, "overseas_emergency")["limits"][0]["amount_eur"] == 100000


def scripted(*replies: dict[str, Any]) -> agent.Ask:
    queue = iter(replies)
    return lambda _messages: next(queue)


def tool_call(name: str, **arguments: Any) -> dict[str, Any]:
    call = {"id": "c1", "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}
    return {"content": None, "tool_calls": [call]}


def test_the_agent_looks_things_up_and_reports_sources() -> None:
    ask = scripted(
        tool_call("get_benefit", plan_id=PLAN, area="emergency"),
        {"content": "Casualty: €50 per visit (page 2)."},
    )
    answer = agent.run([{"role": "user", "content": "A&E limit?"}], ask)
    assert answer.text.startswith("Casualty")
    assert answer.unverified == []
    assert {s["page"] for s in answer.sources} == {2} and answer.sources[0]["plan_id"] == PLAN


def test_a_number_the_tools_never_returned_is_flagged() -> None:
    ask = scripted(
        tool_call("get_benefit", plan_id=PLAN, area="emergency"),
        {"content": "The limit is €50 per visit and €5.000 per year."},
    )
    assert agent.run([{"role": "user", "content": "q"}], ask).unverified == ["5.000"]


def test_the_agent_stops_after_a_few_steps() -> None:
    def ask(_messages: list[dict[str, Any]]) -> dict[str, Any]:
        return tool_call("list_plans")

    assert "could not finish" in agent.run([{"role": "user", "content": "q"}], ask).text


def test_the_model_sees_tool_results_and_the_rules() -> None:
    seen: list[list[dict[str, Any]]] = []

    def ask(messages: list[dict[str, Any]]) -> dict[str, Any]:
        seen.append(list(messages))
        return tool_call("get_plan", plan_id=PLAN) if len(seen) == 1 else {"content": "ok"}

    agent.run([{"role": "user", "content": "q"}], ask)
    assert seen[0][0]["role"] == "system" and "Never recommend" in seen[0][0]["content"]
    assert seen[1][-1]["role"] == "tool" and PLAN in seen[1][-1]["content"]


def test_chat_needs_a_configured_model(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LLM_BASE_URL", raising=False)
    response = TestClient(app).post("/chat", json={"messages": [{"role": "user", "content": "hi"}]})
    assert response.status_code == 503


def test_chat_returns_the_answer_and_rejects_bad_input(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_BASE_URL", "http://x")
    monkeypatch.setenv("LLM_MODEL", "m")
    monkeypatch.setattr(agent, "http_ask", lambda _m: {"content": "hello"})
    client = TestClient(app)
    good = client.post("/chat", json={"messages": [{"role": "user", "content": "hi"}]})
    assert good.status_code == 200 and good.json()["text"] == "hello" and good.json()["notice"]
    assert client.post("/chat", json={"messages": []}).status_code == 422
    assert client.post("/chat", json={"messages": [{"role": "system", "content": "x"}]}).status_code == 422
    monkeypatch.setattr(agent, "http_ask", lambda _m: (_ for _ in ()).throw(OSError("down")))
    assert client.post("/chat", json={"messages": [{"role": "user", "content": "hi"}]}).status_code == 502


def test_numbers_from_an_earlier_answer_are_not_flagged_again() -> None:
    earlier = [
        {"role": "user", "content": "q"},
        {"role": "assistant", "content": "The limit is €150."},
        {"role": "user", "content": "and which is best?"},
    ]
    assert agent.run(earlier, scripted({"content": "As said, €150."})).unverified == []
    assert agent.run(earlier, scripted({"content": "It is €999."})).unverified == ["999"]


def test_a_flagged_number_stays_flagged_when_repeated() -> None:
    earlier: list[dict[str, Any]] = [
        {"role": "user", "content": "q"},
        {"role": "assistant", "content": "€150, and €999 a year.", "unverified": ["999"]},
        {"role": "user", "content": "sure?"},
    ]
    seen: list[dict[str, Any]] = []

    def ask(messages: list[dict[str, Any]]) -> dict[str, Any]:
        seen.extend(messages)
        return {"content": "Yes, €150 and €999."}

    assert agent.run(earlier, ask).unverified == ["999"]
    assert all(set(m) == {"role", "content"} for m in seen)  # the model API is not sent our own field


RESULT = {
    "plan_id": "ie_x_350",
    "limits": [
        {"amount_eur": 50.0, "evidence": [{"page": 2, "quote": "€50", "link": "https://x.ie/75.pdf"}]}
    ],
}


@pytest.mark.parametrize(
    ("text", "flagged"),
    [
        ("€50 per visit (page 2).", []),
        ("See https://x.ie/75.pdf#page=2 for ie_x_350.", []),
        ("€2 per visit", ["2"]),  # a page number does not vouch for an amount
        ("350 € per year", ["350"]),  # nor does a plan id
        ("You pay 2%", ["2"]),
        ("75 visits", ["75"]),  # nor do digits in a link
        ("1.2.3 visits", ["1.2.3"]),  # not a number we can read, so not verified
    ],
)
def test_what_can_vouch_for_a_number(text: str, flagged: list[str]) -> None:
    assert agent.unverified_numbers(text, [RESULT]) == flagged


def test_only_a_tool_count_vouches_for_a_number_of_documents() -> None:
    listed = tools.list_plans(country="IE")
    n = listed["count"]
    assert agent.unverified_numbers(f"{n} Irish plans out of {len(tools.plans())} documents.", [listed]) == []
    assert agent.unverified_numbers("The 25 documents listed.", [listed, {"max_count": 25}]) == ["25"]
    assert agent.unverified_numbers("Há 25 documentos.", [listed, {"max_count": 25}]) == ["25"]


@pytest.mark.parametrize(
    "text",
    [
        "I'd recommend the Laya plan.",
        "I can't recommend one, but Laya is the best choice.",
        "It has no limit, so it is the better option.",
        "You should choose Vhi.",
        "Recomendo o plano da Médis.",
        "O plano da Médis é a melhor opção.",
        "Te conviene ASISA.",
        "La mejor opción es Sanitas.",
        "Recomendaría ASISA.",
        "I'd go for Vhi.",
        "Go with Laya.",
        "Laya is best for families.",
        "No doubt Laya is the best choice.",
    ],
)
def test_advice_is_withheld(text: str) -> None:
    answer = agent.run([{"role": "user", "content": "q"}], scripted({"content": text}))
    assert answer.withheld and answer.text == agent.WITHHELD


@pytest.mark.parametrize(
    "text",
    [
        "I can't recommend a plan or say which is the best option.",
        "I do not recommend plans.",
        "Não posso dizer qual é a melhor opção.",
        "No puedo decir cuál es la mejor opción.",
        "The limit is €50 per visit.",
        "You should get pre-approval before treatment.",
        "You asked for the best plan. The documents only list facts.",
        'The document says: "we recommend you contact us before travelling".',
        "I suggest checking the PDF.",
        "Deve contratar o seguro com 60 dias de antecedência.",
        agent.WITHHELD,
    ],
)
def test_a_refusal_or_a_fact_is_not_advice(text: str) -> None:
    assert not agent.gives_advice(text)


def test_chat_is_rate_limited(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_BASE_URL", "http://x")
    monkeypatch.setenv("LLM_MODEL", "m")
    monkeypatch.setattr(agent, "http_ask", lambda _m: {"content": "hello"})
    clock = [1000.0]
    monkeypatch.setattr("app.main.time", SimpleNamespace(monotonic=lambda: clock[0]))
    monkeypatch.setattr(main, "CHAT_LIMITS", ((60, 2), (3600, 3)))

    def ask() -> Any:
        return TestClient(app).post("/chat", json={"messages": [{"role": "user", "content": "hi"}]})

    assert [ask().status_code for _ in range(3)] == [200, 200, 429]
    assert ask().headers["Retry-After"] == "61"
    clock[0] += 60
    assert [ask().status_code for _ in range(2)] == [200, 429]  # the longer limit
    clock[0] += 3600
    assert ask().status_code == 200


def automatic_plan(monkeypatch: pytest.MonkeyPatch) -> None:
    marked = {**tools.plans(), PLAN: {**tools.plans()[PLAN], "automatic": True}}
    monkeypatch.setattr(tools, "plans", lambda: marked)


def test_an_answer_from_an_automatic_plan_says_so_whatever_the_model_writes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    question = [{"role": "user", "content": "?"}]
    lookups = [
        tool_call("get_benefit", plan_id=PLAN, area="emergency"),
        tool_call("get_plan", plan_id=PLAN),
        tool_call("compare", plan_ids=[PLAN], area="dental"),
    ]
    for lookup in lookups:
        assert agent.run(question, scripted(lookup, {"content": "Yes."})).notice == agent.NOTICE
    automatic_plan(monkeypatch)
    for lookup in lookups:
        notice = agent.run(question, scripted(lookup, {"content": "Yes."})).notice
        assert "nobody has reviewed" in notice and PLAN in notice
    listed = agent.run(question, scripted(tool_call("list_plans"), {"content": "Yes."}))
    assert listed.notice == agent.NOTICE  # a list states no figures


def test_a_reference_answer_replaces_an_automatic_one(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    gold, automatic = tmp_path / "gold", tmp_path / "labels" / "automatic"
    gold.mkdir()
    automatic.mkdir(parents=True)
    (tmp_path / "caveats.json").write_text("[]", encoding="utf-8")
    for folder, name in ((gold, "a"), (automatic, "a"), (automatic, "b"), (automatic, "c.error")):
        (folder / f"{name}.json").write_text(json.dumps({"plan_id": name}), encoding="utf-8")
    monkeypatch.setenv("GOLD_DIR", str(gold))
    tools.plans.cache_clear()
    try:
        assert {i: p["automatic"] for i, p in tools.plans().items()} == {"a": False, "b": True}
    finally:
        tools.plans.cache_clear()
