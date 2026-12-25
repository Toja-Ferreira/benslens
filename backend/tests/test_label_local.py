import io
import json
import urllib.request
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

import check_quotes
import label_chat
import label_local
from label_local import Message
from labelling import build_prompt


def fake_add(quote: str, errors: list[str]) -> Any:
    """Stands in for label_chat.add: fail with the queued errors, then save a label citing `quote`."""

    def add(doc_id: str, text: str, model: str, out: Path, log: bool, source: Any, check: Any) -> str | None:
        if errors:
            return errors.pop(0)
        label = {"coverage": [{"evidence": [{"page": 1, "quote": quote}]}]}
        try:
            check(SimpleNamespace(model_dump=lambda mode: label))
        except ValueError as e:
            return str(e)
        (out / f"{doc_id}.json").write_text(json.dumps(label), encoding="utf-8")
        return None

    return add


@pytest.fixture(autouse=True)
def one_page(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(check_quotes, "page_texts", lambda doc_id: ["Excess is 50 euro"])


def run(tmp_path: Path, retries: int = 2) -> tuple[str | None, list[list[Message]]]:
    seen: list[list[Message]] = []

    def ask(messages: list[Message]) -> str:
        seen.append([dict(m) for m in messages])
        return f"reply {len(seen)}"

    return label_local.label_doc("doc", ask, "m", tmp_path, retries), seen


def test_prompt_is_the_system_message_and_pages_are_marked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(label_chat, "add", fake_add("Excess is 50 euro", []))
    error, seen = run(tmp_path)
    assert error is None
    assert len(seen) == 1
    assert seen[0][0] == {"role": "system", "content": build_prompt()}
    assert "--- PAGE 1 ---\nExcess is 50 euro" in seen[0][1]["content"]


def test_schema_error_is_sent_back_then_accepted(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(label_chat, "add", fake_add("Excess is 50 euro", ["bad field"]))
    error, seen = run(tmp_path)
    assert error is None
    assert [m["role"] for m in seen[1]] == ["system", "user", "assistant", "user"]
    assert seen[1][2]["content"] == "reply 1"
    assert "bad field" in seen[1][3]["content"]


def test_quote_not_on_the_page_is_retried_then_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(label_chat, "add", fake_add("made up", []))
    error, seen = run(tmp_path, retries=1)
    assert len(seen) == 2
    assert error is not None
    assert "made up" in error


def test_gives_up_after_the_retries(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(label_chat, "add", fake_add("x", ["e1", "e2", "e3", "e4"]))
    error, seen = run(tmp_path, retries=2)
    assert (error, len(seen)) == ("e3", 3)
    assert (tmp_path / "doc.error.json").exists()


def test_a_failed_label_is_replaced_by_an_error_file_so_the_next_run_redoes_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(label_chat, "add", fake_add("made up", []))
    (tmp_path / "doc.json").write_text("{}", encoding="utf-8")  # an older label must not outlive the failure
    error, _ = run(tmp_path, retries=1)
    assert error is not None
    assert not (tmp_path / "doc.json").exists()
    assert "reply 2" in (tmp_path / "doc.error.json").read_text(encoding="utf-8")
    assert not (tmp_path / "usage.jsonl").exists()


def test_usage_is_logged_once_with_the_attempt_that_worked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(label_chat, "add", fake_add("Excess is 50 euro", ["e1", "e2"]))
    assert run(tmp_path, retries=2)[0] is None
    lines = (tmp_path / "usage.jsonl").read_text(encoding="utf-8").splitlines()
    records = [json.loads(line) for line in lines]
    assert [(r["id"], r["via"], r["attempt"], r["model"]) for r in records] == [("doc", "local", 3, "m")]


def test_chat_sends_the_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    sent: dict[str, Any] = {}

    def urlopen(request: Any, timeout: int) -> io.BytesIO:
        sent.update(json.loads(request.data), url=request.full_url, auth=request.get_header("Authorization"))
        return io.BytesIO(json.dumps({"choices": [{"message": {"content": "{}"}}]}).encode())

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    assert label_local.chat("http://h/v1", "m", [], 0.2, "none") == "{}"
    assert (sent["auth"], sent["max_tokens"]) == ("Bearer local", 32768)
    monkeypatch.setenv("LLM_API_KEY", "k")
    label_local.chat("http://h/v1", "m", [], 0.2, "none", 9)
    assert (sent["auth"], sent["max_tokens"]) == ("Bearer k", 9)
    assert sent["url"] == "http://h/v1/chat/completions"
    assert (sent["temperature"], sent["reasoning_effort"]) == (0.2, "none")


def test_chat_rejects_a_reply_without_choices(monkeypatch: pytest.MonkeyPatch) -> None:
    body = b'{"error": {"message": "overloaded"}}'
    monkeypatch.setattr(urllib.request, "urlopen", lambda request, timeout: io.BytesIO(body))
    with pytest.raises(ValueError, match="overloaded"):
        label_local.chat("http://h/v1", "m", [], 0.2, "none")


def test_model_name_is_the_full_id(monkeypatch: pytest.MonkeyPatch) -> None:
    body = json.dumps({"data": [{"id": "hf:org/repo/model.gguf"}]}).encode()
    monkeypatch.setattr(urllib.request, "urlopen", lambda url, timeout: io.BytesIO(body))
    assert label_local.model_name("http://h/v1") == "hf:org/repo/model.gguf"


def test_main_refuses_the_gemini_folder_and_bad_start_up(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(label_chat, "LABELS", tmp_path)
    monkeypatch.setattr(label_local, "sources", lambda: {"a": {}})
    assert label_local.main(["--out=gemini-chat"]) == 2
    assert label_local.main(["--temperature=hot"]) == 2
    assert label_local.main(["--retries=many"]) == 2

    def down(base: str) -> str:
        raise OSError("connection refused")

    monkeypatch.setattr(label_local, "model_name", down)
    assert label_local.main([]) == 2
    assert "Cannot start" in capsys.readouterr().out
    assert not (tmp_path / "gemini-chat").exists()


def test_a_failing_document_does_not_stop_the_batch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(label_chat, "LABELS", tmp_path)
    monkeypatch.setattr(label_local, "sources", lambda: {"a": {}, "b": {}})
    monkeypatch.setattr(label_local, "model_name", lambda base: "m")

    def doc(doc_id: str, *rest: Any) -> str | None:
        if doc_id == "a":
            raise OSError("timed out")
        return None

    monkeypatch.setattr(label_local, "label_doc", doc)
    assert label_local.main([]) == 1
    shown = capsys.readouterr().out
    assert "FAILED  a" in shown
    assert "ok      b" in shown


def test_usage_record_carries_via_and_attempt() -> None:
    record = label_chat.usage_record("t", "m", "local", 3)
    assert (record["id"], record["model"], record["via"], record["attempt"]) == ("t", "m", "local", 3)
    assert label_chat.usage_record("t", "m")["via"] == "chat"


def test_main_labels_only_the_todo_and_fails_loudly(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(label_chat, "LABELS", tmp_path)
    monkeypatch.setattr(label_local, "sources", lambda: {"a": {}, "b": {}, "c": {}})
    monkeypatch.setattr(label_local, "model_name", lambda base: "m")
    monkeypatch.setattr(label_chat, "has_label", lambda out, doc_id: doc_id == "a")
    results = {"b": None, "c": "boom"}
    monkeypatch.setattr(label_local, "label_doc", lambda doc_id, *a: results[doc_id])
    assert label_local.main([]) == 1
    shown = capsys.readouterr().out
    assert "ok      b" in shown
    assert "FAILED  c: boom" in shown
    assert "  a" not in shown
    assert (tmp_path / "local").is_dir()
    assert label_local.main(["zzz"]) == 2


def test_files_go_with_their_page_and_after_the_purpose(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: list[Any] = []

    def ask(messages: list[Message]) -> str:
        seen.append(messages[1]["content"])
        return "{}"

    monkeypatch.setattr("check_quotes.page_texts", lambda doc_id: ["one", "two"])
    monkeypatch.setattr(label_chat, "add", lambda *a, **k: "bad")
    label_local.label_doc("doc", ask, "m", tmp_path, 0, ["f1", "f2"])
    blocks = [b.get("file_id") or b["text"] for b in seen[0]]
    assert blocks[1:5] == ["--- PAGE 1 ---\none\n", "f1", "--- PAGE 2 ---\ntwo\n", "f2"]

    def urlopen(request: Any, timeout: int) -> io.BytesIO:
        seen.append(request.data)
        return io.BytesIO(b'{"id": "f9"}')

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    assert label_local.upload_page("http://h", b"%PDF") == "f9"
    assert seen[1].index(b'name="purpose"') < seen[1].index(b'name="file"') < seen[1].index(b"%PDF")


def test_table_rows_keep_each_value_with_its_label(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    rows = [["", None, "Public"], ["Digital\nDoctor", None, "Unlimited"], ["GP", None, ""], ["", None, ""]]
    assert label_local.table_text(rows) == " | Public\nDigital Doctor | Unlimited\nGP | "
    assert label_local.table_text([["", None]]) == ""

    seen: list[str] = []

    def ask(messages: list[Message]) -> str:
        seen.append(messages[1]["content"])
        return "{}"

    monkeypatch.setattr("check_quotes.page_texts", lambda doc_id: ["one", "two"])
    monkeypatch.setattr(label_chat, "add", lambda *a, **k: "bad")
    label_local.label_doc("doc", ask, "m", tmp_path, 0, tables=["a | b", ""])
    assert "--- PAGE 1 ---\none\n--- TABLES ON PAGE 1 ---\na | b\n--- PAGE 2 ---\ntwo\n" in seen[0]
    assert "TABLES ON PAGE 2" not in seen[0]
