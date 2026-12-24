import io
import json
import urllib.error
from email.message import Message
from pathlib import Path
from typing import Any

import pytest

import compare as compare_module
import label_chat
import merge_gold
from app.schema import CoverageArea, Plan
from compare import (
    PENDING,
    agreement_md,
    audit_md,
    compare,
    disagreements_md,
    draft,
    flatten,
    notes_md,
    read_decisions,
    read_marks,
)
from label_gemini import AuthError, DailyQuota, call, is_current, label, out_dir, prompt_sha
from labelling import (
    AGENT_FILE,
    LABELS,
    RULES,
    agent_file,
    build_prompt,
    finalize,
    llm_schema,
    prompt_sha256,
    to_plan,
)

SOURCE = {"id": "t", "url": "https://e.org/a.pdf", "doc_type": "ipid", "country": "PT", "language": "pt"}
EV = [{"page": 1, "quote": "q"}]


def reply(cov: dict[str, Any] | None = None, **kw: Any) -> str:
    areas: dict[str, dict[str, Any]] = {
        a.value: {"area": a.value, "status": "not_stated"} for a in CoverageArea
    }
    for name, extra in (cov or {}).items():
        areas[name] = {"area": name, "status": "covered", "evidence": EV, **extra}
    return json.dumps({"insurer": "X", "product_name": "Y", "coverage": list(areas.values()), **kw})


def plan(cov: dict[str, Any] | None = None, **kw: Any) -> dict[str, Any]:
    return to_plan(reply(cov, **kw), SOURCE).model_dump(mode="json")


def limit(amount: float, page: int = 1) -> dict[str, Any]:
    return {"money": {"amount": amount}, "basis": "per_year", "evidence": [{"page": page, "quote": "q"}]}


def dental(*limits: dict[str, Any]) -> dict[str, Any]:
    return {"dental": {"limits_status": "stated", "limits": list(limits)}}


def test_provenance_comes_from_sources_not_the_model() -> None:
    result = to_plan("```json\n" + reply(plan_id="zzz", country="ES") + "\n```", SOURCE)
    assert (result.plan_id, result.country) == ("t", "PT")


def test_several_tiers_need_a_plan_name() -> None:
    with pytest.raises(ValueError, match="plan_name must name"):
        plan(tier_count=3)


def test_schema_hides_provenance_and_string_amounts() -> None:
    schema = llm_schema()
    assert "plan_id" not in schema["properties"] and "coverage" in schema["required"]
    assert schema["$defs"]["Money"]["properties"]["amount"] == {
        "anyOf": [{"minimum": 0.0, "type": "number"}],
        "title": "Amount",
    }


def test_agent_file_is_in_sync_with_guidelines() -> None:
    assert AGENT_FILE.read_text(encoding="utf-8") == agent_file(), "run: python scripts/labelling.py agent"


def test_identical_labels_agree_and_structural_slots_are_not_counted() -> None:
    result = compare(plan(), plan())
    assert not result.disagreed
    assert "coverage.dental.status" in result.agreed and "coverage.dental.limits_status" not in result.agreed


def test_covered_against_not_stated_is_one_decision_for_the_whole_area() -> None:
    a, b = plan(), plan(dental(limit(50)))
    result = compare(a, b)
    assert list(result.disagreed) == ["coverage.dental.status"]
    area = next(c for c in draft(a, result)["coverage"] if c["area"] == "dental")
    assert area == {"area": "dental", "status": PENDING}
    merged = merge_gold.merge(a, b, {"coverage.dental.status": "b"}).model_dump(mode="json")
    assert flatten(merged) == flatten(b)


def test_hand_written_plan_values() -> None:
    a, b = plan(), plan(overall_limit_status="none", plan_evidence={"overall_limit": EV})
    assert list(compare(a, b).disagreed) == ["overall_limit_status"]
    custom = {"overall_limit_status": '{"value": "none", "page": 2, "quote": "unlimited"}'}
    assert merge_gold.merge(a, b, custom).plan_evidence["overall_limit"][0].page == 2


def test_limits_are_compared_as_sets_without_quotes() -> None:
    a = plan(dental(limit(50), limit(100)))
    b = plan(dental(limit(100.0), {**limit(50), "evidence": [{"page": 1, "quote": "other"}]}))
    assert not compare(a, b).disagreed
    assert not compare(plan(dental(limit(50), limit(50))), plan(dental(limit(50)))).disagreed


def test_differences_are_reported_with_pages() -> None:
    a, b = plan(dental(limit(50))), plan(dental(limit(60)))
    assert list(compare(a, b).disagreed) == ["coverage.dental.limits"]
    far = plan(dental(limit(50, page=2)))
    assert list(compare(a, far).disagreed) == ["coverage.dental.limits.pages"]


def test_plan_name_compares_the_tier_only() -> None:
    a = plan(tier_count=2, plan_name="Medis PME (Opção 1)")
    b = plan(tier_count=2, plan_name="Seguro Saúde Médis (opção 1)")
    assert not compare(a, b).disagreed


def test_exclusion_listed_by_one_labeller() -> None:
    a = plan(exclusions=[{"category": "cosmetic", "evidence": EV}])
    result = compare(a, plan())
    assert list(result.disagreed) == ["exclusions.cosmetic"]
    assert draft(a, result)["exclusions"] == [{"category": "cosmetic", "evidence": PENDING}]


def test_merge_applies_decisions() -> None:
    a = plan(dental(limit(50)), network_model="network", plan_evidence={"network_model": EV})
    b = plan()
    paths = compare(a, b).disagreed
    with pytest.raises(ValueError, match="undecided"):
        merge_gold.merge(a, b, {})
    assert flatten(merge_gold.merge(a, b, dict.fromkeys(paths, "a")).model_dump(mode="json")) == flatten(a)
    assert flatten(merge_gold.merge(a, b, dict.fromkeys(paths, "b")).model_dump(mode="json")) == flatten(b)


def test_merge_custom_value_and_dependent_fields() -> None:
    a, b = plan(dental(limit(50))), plan()
    decisions = dict.fromkeys(compare(a, b).disagreed, "a")
    decisions["coverage.dental.status"] = '{"value": "excluded", "page": 2, "quote": "not covered"}'
    result = merge_gold.merge(a, b, decisions)
    area = next(c for c in result.coverage if c.area == "dental")
    assert (area.status, area.limits_status, area.limits) == ("excluded", "not_stated", [])
    assert isinstance(result, Plan)


def test_hand_written_status_keeps_the_other_labellers_limits() -> None:
    a, b = plan(), plan(dental(limit(50)))
    custom = {"coverage.dental.status": '{"value": "covered", "page": 2, "quote": "q2"}'}
    area = next(c for c in merge_gold.merge(a, b, custom).coverage if c.area == "dental")
    assert area.limits[0].money is not None and area.evidence[0].page == 2
    assert compare(a, b).disagreed["coverage.dental.status"][1].value["status"] == "covered"


def test_contradicting_decisions_are_rejected() -> None:
    a = plan({"dental": {"limits_status": "none", "limits_evidence": EV}})
    b = plan(dental(limit(50)))
    with pytest.raises(ValueError):
        merge_gold.merge(a, b, {"coverage.dental.limits_status": "a", "coverage.dental.limits": "b"})


def test_pages_only_draft_cannot_pass_as_final() -> None:
    a, b = plan(dental(limit(50))), plan(dental(limit(50, page=2)))
    with pytest.raises(ValueError):
        Plan.model_validate(draft(a, compare(a, b)))


def test_stale_decisions_are_not_applied(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    gold, labels = tmp_path / "data" / "gold", tmp_path / "labels"
    labels.mkdir()
    for module in (compare_module, merge_gold):
        monkeypatch.setattr(module, "ROOT", tmp_path)
        monkeypatch.setattr(module, "LABELS", labels)
    pair = {"t": (plan(dental(limit(50))), plan(dental(limit(60))))}
    monkeypatch.setattr(merge_gold, "labelled", lambda vendor: pair)
    text, _ = disagreements_md({"t": compare(*pair["t"])}, {})
    assert text.startswith("# Disagreements: A = Claude, B = Gemini\n")
    assert disagreements_md({}, {}, "local")[0].startswith("# Disagreements: A = Claude, B = Local\n")
    (labels / "disagreements.md").write_text(text.replace("decision:\n", "decision: b\n"), encoding="utf-8")
    assert merge_gold.main([]) == 0
    assert '"amount": 60.0' in (gold / "t.json").read_text()

    pair["t"] = (pair["t"][0], plan(dental(limit(70))))  # B re-run: the old "b" must not pick up 70
    assert merge_gold.main([]) == 1
    assert PENDING in (gold / "drafts" / "t.json").read_text()
    assert not (gold / "t.json").exists(), "an old final file must not survive"


def test_decisions_and_marks_survive_a_rerun() -> None:
    results = {"t": compare(plan(dental(limit(50))), plan(dental(limit(60))))}
    text, _ = disagreements_md(results, {})
    decided = text.replace("decision:\n", "decision: b\n")
    again, lost = disagreements_md(results, read_decisions(decided))
    assert again == decided and not lost
    assert disagreements_md({}, read_decisions(decided))[1], "a vanished decision must be reported"

    audit, _, _ = audit_md(results, {})
    assert audit_md(results, {})[0] == audit
    marked = audit.replace("correct: [ ]", "correct: [x]", 1)
    assert audit_md(results, read_marks(marked))[0] == marked


def test_agreement_and_notes() -> None:
    a, b = plan(tier_count=2, plan_name="P (A)"), plan(tier_count=3, plan_name="P (A)")
    samples = {"one": ["filled", "all"], "two": ["all"], "three": ["filled"]}
    marks = {"one": "x", "two": "n", "three": " "}
    report = agreement_md({"t": compare(a, b)}, {"t": ("pt", "ipid")}, marks, samples, ["usage line"])
    assert "| pt |" in report and "| ipid |" in report and "| t | 1 |" in report and "usage line" in report
    assert "filled values: 1 of 1 checked are correct (sample of 2)" in report
    assert "all values: 1 of 2 checked are correct (sample of 2)" in report
    notes = notes_md("# Mine\nkeep me\n", {"t": (a, b)})
    assert "keep me" in notes and "- t: 2 tiers (A), 3 (B)" in notes
    assert notes_md(notes, {"t": (a, b)}) == notes


def test_finalize_keeps_the_error_after_giving_up(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("labelling.sources", lambda: {"t": SOURCE})
    (tmp_path / "t.json").write_text("{}", encoding="utf-8")
    assert finalize("t", tmp_path, give_up=False) == 1 and (tmp_path / "t.json").exists()
    assert finalize("t", tmp_path, give_up=True) == 1
    assert (tmp_path / "t.error.json").exists() and not (tmp_path / "t.json").exists()


def gemini(text: str) -> dict[str, Any]:
    return {"candidates": [{"content": {"parts": [{"text": text}]}}], "usageMetadata": {"totalTokenCount": 7}}


def test_gemini_retries_once_with_the_errors(tmp_path: Path) -> None:
    replies, sent = [gemini("{}"), gemini(reply())], []

    def post(body: dict[str, Any]) -> dict[str, Any]:
        sent.append(len(body["contents"]))
        return replies.pop(0)

    assert label("t", SOURCE, b"%PDF-", "m", post, tmp_path)
    assert sent == [1, 3] and (tmp_path / "t.json").exists()
    assert len((tmp_path / "usage.jsonl").read_text().splitlines()) == 2


def test_gemini_saves_the_error_and_moves_on(tmp_path: Path) -> None:
    def post(body: dict[str, Any]) -> dict[str, Any]:
        raise http_error(400, {"error": "bad request"})

    assert not label("t", SOURCE, b"%PDF-", "m", post, tmp_path)
    assert "HTTP 400" in (tmp_path / "t.error.json").read_text()


def test_audit_has_a_filled_sample_and_an_overall_one() -> None:
    both = plan(dental(limit(50)), network_model="network", plan_evidence={"network_model": EV})
    _, _, membership = audit_md({"t": compare(both, both)}, {})
    filled = [title for title, names in membership.items() if "filled" in names]
    assert filled and not any(t.endswith(('"not_stated"', "null", "[]")) for t in filled)
    assert any(t.endswith('"not_stated"') for t, names in membership.items() if "all" in names)


def test_unspecified_basis() -> None:
    value = {"money": {"amount": 10}, "basis": "unspecified", "evidence": EV}
    result = plan(dental(value), overall_limit_status="stated", overall_annual_limit=value)
    assert result["overall_annual_limit"]["basis"] == "unspecified"


def http_error(code: int, body: dict[str, Any]) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("u", code, "x", Message(), io.BytesIO(json.dumps(body).encode()))


def quota_error(quota_id: str, delay: str = "7s") -> urllib.error.HTTPError:
    details = [{"violations": [{"quotaId": quota_id}]}, {"retryDelay": delay}]
    return http_error(429, {"error": {"details": details}})


def test_gemini_waits_out_a_per_minute_limit() -> None:
    results: list[Any] = [quota_error("RequestsPerMinute"), quota_error("RequestsPerMinute"), gemini("{}")]
    waits: list[float] = []

    def post(body: dict[str, Any]) -> dict[str, Any]:
        result = results.pop(0)
        if isinstance(result, Exception):
            raise result
        return result  # type: ignore[no-any-return]

    assert call(post, {}, waits.append) == gemini("{}")
    assert waits == [7.0, 7.0]


def test_gemini_stops_on_the_daily_quota_without_saving_an_error(tmp_path: Path) -> None:
    def post(body: dict[str, Any]) -> dict[str, Any]:
        raise quota_error("GenerateRequestsPerDayPerProjectPerModel-FreeTier")

    with pytest.raises(DailyQuota, match="PerDay"):
        label("t", SOURCE, b"%PDF-", "m", post, tmp_path, lambda _: None)
    assert not list(tmp_path.glob("t.*"))


def test_a_failed_rerun_does_not_leave_a_current_label(tmp_path: Path) -> None:
    label("t", SOURCE, b"%PDF-", "old", lambda _: gemini(reply()), tmp_path)
    assert not label("t", SOURCE, b"%PDF-", "new", lambda _: gemini("{}"), tmp_path)
    assert not is_current(tmp_path, "t", prompt_sha("new")) and not (tmp_path / "t.json").exists()


def test_an_unnamed_429_that_never_clears_stops_the_run() -> None:
    def post(body: dict[str, Any]) -> dict[str, Any]:
        raise http_error(429, {"error": {}})

    with pytest.raises(DailyQuota, match="persisted"):
        call(post, {}, lambda _: None)


def test_gemini_keeps_the_body_of_other_http_errors(tmp_path: Path) -> None:
    def post(body: dict[str, Any]) -> dict[str, Any]:
        raise http_error(503, {"error": "overloaded"})

    assert not label("t", SOURCE, b"%PDF-", "m", post, tmp_path, lambda _: None)
    assert "overloaded" in (tmp_path / "t.error.json").read_text()


def test_gemini_resumes_only_documents_with_a_current_label(tmp_path: Path) -> None:
    label("t", SOURCE, b"%PDF-", "m", lambda _: gemini(reply()), tmp_path)
    assert is_current(tmp_path, "t", prompt_sha("m"))
    assert not is_current(tmp_path, "t", prompt_sha("another-model"))
    assert not is_current(tmp_path, "other", prompt_sha("m"))
    (tmp_path / "t.json").write_text("{}", encoding="utf-8")
    assert not is_current(tmp_path, "t", prompt_sha("m"))


def test_legal_suffixes_are_not_an_insurer_disagreement() -> None:
    same = [
        ("Irish Life Health", "Irish Life Health dac"),
        ("Médis S.A.", "médis"),
        ("Foo Ltd", "FOO Limited"),
    ]
    for a, b in same:
        assert not compare(plan(insurer=a), plan(insurer=b)).disagreed, (a, b)
    assert "insurer" in compare(plan(insurer="Irish Life"), plan(insurer="Irish Health")).disagreed


def test_the_prompt_hash_is_in_the_prompt_and_stamped_on_labels() -> None:
    assert f'"{prompt_sha256()}"' in build_prompt() and prompt_sha256() in agent_file()
    assert to_plan(reply(), SOURCE, stamp=prompt_sha256()).prompt_sha256 == prompt_sha256()
    assert to_plan(reply(), SOURCE).prompt_sha256 is None


def test_labels_from_another_prompt_are_left_out_and_listed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(compare_module, "LABELS", tmp_path)
    monkeypatch.setattr(compare_module, "sources", lambda: {"t": SOURCE, "u": {**SOURCE, "id": "u"}})
    for vendor in ("claude", "gemini"):
        (tmp_path / vendor).mkdir()
        (tmp_path / vendor / "t.json").write_text(
            to_plan(reply(), SOURCE, stamp=prompt_sha256()).model_dump_json()
        )
        (tmp_path / vendor / "u.json").write_text(to_plan(reply(), {**SOURCE, "id": "u"}).model_dump_json())
    assert list(compare_module.labelled()) == ["t"]
    assert compare_module.stale() == ["claude/u", "gemini/u"]


@pytest.mark.parametrize(
    "error", [http_error(403, {"error": {}}), http_error(400, {"error": "API_KEY_INVALID"})]
)
def test_a_bad_key_is_reported_as_one_not_as_a_quota(error: urllib.error.HTTPError) -> None:
    def post(body: dict[str, Any]) -> dict[str, Any]:
        raise error

    with pytest.raises(AuthError, match="invalid or revoked"):
        call(post, {}, lambda _: None)


def test_out_option_keeps_another_models_labels_apart() -> None:
    assert out_dir([]) == LABELS / "gemini"
    assert out_dir(["--out=gemini-flash-lite", "x"]) == LABELS / "gemini-flash-lite"
    for bad in ("--out=", "--out=claude", "--out=../x", "--out=a/b"):
        with pytest.raises(SystemExit):
            out_dir([bad])


def test_a_trial_vendor_reports_on_its_own_and_leaves_gold_alone(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    gold = tmp_path / "data" / "gold"
    (gold / "drafts").mkdir(parents=True)
    (gold / "kept.json").write_text("{}")
    (gold / "NOTES.md").write_text("notes")
    labels = tmp_path / "labels"
    monkeypatch.setattr(compare_module, "ROOT", tmp_path)
    monkeypatch.setattr(compare_module, "LABELS", labels)
    monkeypatch.setattr(compare_module, "sources", lambda: {"t": SOURCE, "kept": {**SOURCE, "id": "kept"}})
    for vendor in ("claude", "trial"):
        (labels / vendor).mkdir(parents=True)
        (labels / vendor / "t.json").write_text(
            to_plan(reply(), SOURCE, stamp=prompt_sha256()).model_dump_json()
        )
    assert compare_module.main(["--vendor=trial"]) == 0
    assert (labels / "compare-trial" / "agreement.md").exists()
    assert not (labels / "agreement.md").exists() and not (labels / "audit.md").exists()
    assert (gold / "kept.json").exists() and (gold / "NOTES.md").read_text() == "notes"
    assert not (gold / "drafts" / "t.json").exists()
    for bad in ("--vendor=", "--vendor=claude", "--vendor=compare-x", "--vendor=a/b"):
        with pytest.raises(SystemExit):
            compare_module.vendor_option([bad])


def test_a_chat_reply_is_validated_and_saved_like_an_api_label(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(label_chat, "sources", lambda: {"t": SOURCE})
    assert not label_chat.has_label(tmp_path, "t")
    assert label_chat.add("t", "not json", "gemini-x", tmp_path)
    assert not (tmp_path / "t.json").exists() and not (tmp_path / "usage.jsonl").exists()
    assert label_chat.add("t", reply(), "gemini-x", tmp_path) is None
    assert label_chat.has_label(tmp_path, "t")
    assert '"model": "gemini-x"' in (tmp_path / "usage.jsonl").read_text()
    assert label_chat.main(["add", "t", str(tmp_path / "t.json"), "--out=x"]) == 2, "the model must be named"
    with pytest.raises(SystemExit):
        label_chat.out_dir(["--out=claude"])
    for argv in ([], ["--out="]):  # no default folder: a forgotten --out must not land in another labeller's
        with pytest.raises(SystemExit, match="--out=NAME is required"):
            label_chat.out_dir(argv)
    with pytest.raises(SystemExit):
        label_chat.main(["todo"])
    with pytest.raises(SystemExit):
        label_chat.main(["add", "t", str(tmp_path / "t.json"), "--model=m"])
    assert label_chat.main(["prompt", str(tmp_path / "prompt.txt")]) == 0, "prompt needs no --out"


def test_usage_lines_say_not_recorded_not_zero(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(compare_module, "LABELS", tmp_path)

    def log(vendor: str, rows: list[dict[str, Any]]) -> None:
        (tmp_path / vendor).mkdir()
        lines = "".join(json.dumps(r) + "\n" for r in rows)
        (tmp_path / vendor / "usage.jsonl").write_text(lines, encoding="utf-8")

    log("local", [{"id": "a", "via": "local"}, {"id": "b", "via": "local"}])
    expected = "local, all attempts, any prompt: 2 calls, tokens and time not recorded."
    assert compare_module.usage_lines("local")[0] == expected
    row = {"id": "a", "total_tokens": 1500, "prompt_tokens": 1000, "output_tokens": 500, "seconds": 2.4}
    log("api", [row])
    assert compare_module.usage_lines("api")[0].startswith("api, all attempts, any prompt: 1 calls, 1,500")
    assert compare_module.usage_lines("nobody")[0].endswith("0 calls, tokens and time not recorded.")


def test_merge_gold_reads_another_vendors_decisions(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    labels = tmp_path / "data" / "labels"
    for module in (compare_module, merge_gold):
        monkeypatch.setattr(module, "ROOT", tmp_path)
        monkeypatch.setattr(module, "LABELS", labels)
    a, b = plan(), plan({"dental": {"status": "excluded", "evidence": [{"page": 1, "quote": "x"}]}})
    seen = []

    def pairs(vendor: str) -> dict[str, tuple[dict[str, Any], dict[str, Any]]]:
        seen.append(vendor)
        return {"t": (a, b)}

    monkeypatch.setattr(merge_gold, "labelled", pairs)
    with pytest.raises(SystemExit, match="--vendor=local"):
        merge_gold.main(["--vendor=local"])
    with pytest.raises(SystemExit, match="Usage"):
        merge_gold.main(["--vendor", "local"])
    text, _ = compare_module.disagreements_md({"t": compare(a, b)}, {}, "local")
    (labels / "compare-local").mkdir(parents=True)
    gold = tmp_path / "data" / "gold" / "t.json"
    (labels / "compare-local" / "disagreements.md").write_text(text)
    assert merge_gold.main(["--vendor=local"]) == 1  # nothing decided yet
    assert not gold.exists()
    (labels / "compare-local" / "disagreements.md").write_text(text.replace("decision:", "decision: b"))
    assert merge_gold.main(["--vendor=local"]) == 0
    assert gold.exists() and set(seen) == {"local"}
    assert (tmp_path / "data" / "gold" / "VENDOR").read_text() == "local\n"

    before = gold.read_text()
    with pytest.raises(SystemExit, match="built with local"):
        merge_gold.main([])  # the gemini flow must not delete or overwrite it
    monkeypatch.setattr(compare_module, "labelled", lambda vendor: {})
    monkeypatch.setattr(compare_module, "sources", lambda: {"t": SOURCE})
    monkeypatch.setattr(compare_module, "stale", lambda vendor: [])
    assert compare_module.main([]) == 0
    assert gold.read_text() == before
    (tmp_path / "data" / "gold" / "VENDOR").unlink()  # unmarked gold counts as gemini's
    with pytest.raises(SystemExit, match="built with gemini"):
        merge_gold.main(["--vendor=local"])
    assert gold.read_text() == before


def test_adjudication_rulings_stay_out_of_the_labelling_prompt() -> None:
    assert "Adjudication rulings" not in build_prompt()


def test_hand_written_status_can_correct_a_slot() -> None:
    a, b = plan(), plan(dental(limit(50)))
    slot = {"limits_status": "not_stated", "limits": []}
    fixed = json.dumps({"value": "covered", "page": 2, "quote": "q2", "area": slot})
    merged = merge_gold.merge(a, b, {"coverage.dental.status": fixed})
    area = next(c for c in merged.coverage if c.area == "dental")
    assert (area.status, area.limits) == ("covered", [])


def test_the_current_rules_are_the_newest_registered_version() -> None:
    """Changed LABELLING.md or the schema on purpose? Add the new hash to RULES as a new version."""
    assert prompt_sha256() == list(RULES)[-1]


def test_the_labeller_is_not_sent_the_project_owners_instructions() -> None:
    prompt = build_prompt()
    assert "## 8. Ambiguity" in prompt
    assert "Held-out test split" not in prompt and "you decide" not in prompt


def test_labels_made_with_the_same_older_rules_still_compare(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    v2, v3 = list(RULES)[:2]
    monkeypatch.setattr(compare_module, "LABELS", tmp_path)
    monkeypatch.setattr(compare_module, "sources", lambda: {d: {**SOURCE, "id": d} for d in ("t", "u")})
    for vendor, stamps in (("claude", {"t": v2, "u": v2}), ("gemini", {"t": v2, "u": v3})):
        (tmp_path / vendor).mkdir()
        for doc, stamp in stamps.items():
            text = to_plan(reply(), {**SOURCE, "id": doc}, stamp=stamp).model_dump_json()
            (tmp_path / vendor / f"{doc}.json").write_text(text)
    assert list(compare_module.labelled()) == ["t"]  # u was labelled under two different sets of rules
    assert compare_module.stale() == ["claude/u"]
