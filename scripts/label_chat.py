"""Labeller B by hand: the prompt and PDF go through a Gemini chat, the reply comes back here.

    label_chat.py prompt [FILE]                      write the prompt (default ~/benslens-chat/prompt.txt)
    label_chat.py todo [--out=NAME]                  documents with no valid label yet, with their PDF paths
    label_chat.py add ID REPLY_FILE --model=NAME [--out=NAME]
                                                     validate a pasted reply and save it as the label

Labels go to data/labels/NAME (--out is required for todo and add). `add` runs the same validation as
label_gemini.py; if the reply is invalid it prints the errors so you can paste them back into the chat.
"""

import sys
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from label_gemini import log_usage, prompt_sha
from labelling import LABELS, Plan, build_prompt, pdf_path, prompt_sha256, sources, to_plan, write_label

DEFAULT_PROMPT = Path.home() / "benslens-chat" / "prompt.txt"


def option(argv: list[str], name: str, default: str) -> str:
    values = [a.split("=", 1)[1] for a in argv if a.startswith(f"--{name}=")]
    return values[-1] if values else default


def out_dir(argv: list[str]) -> Path:
    name = option(argv, "out", "")
    if not name:
        raise SystemExit("--out=NAME is required (a folder under data/labels, e.g. --out=local).")
    if name in {"claude", "gold"} or "/" in name or name.startswith("."):
        raise SystemExit(f"--out must be a plain directory name under data/labels, not {name!r}")
    return LABELS / name


def has_label(out: Path, doc_id: str) -> bool:
    """A valid label made with the current prompt."""
    path = out / f"{doc_id}.json"
    try:
        return (
            path.exists()
            and Plan.model_validate_json(path.read_text(encoding="utf-8")).prompt_sha256 == prompt_sha256()
        )
    except ValueError:
        return False


def usage_record(doc_id: str, model: str, via: str = "chat", attempt: int = 1) -> dict[str, Any]:
    return {
        "id": doc_id,
        "model": model,
        "attempt": attempt,
        "via": via,
        "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "prompt_sha": prompt_sha(model),
        "prompt_sha256": prompt_sha256(),
    }


def add(
    doc_id: str,
    text: str,
    model: str,
    out: Path,
    log: bool = True,
    source: dict[str, Any] | None = None,
    check: Callable[[Plan], None] | None = None,
) -> str | None:
    """Save a valid reply as the label for doc_id and return None; otherwise return the error to send back.

    log=False leaves the usage record to the caller (label_local logs once, with the attempt).
    `source` is for a document outside sources.yaml. `check` may reject a valid plan by raising ValueError."""
    try:
        plan = to_plan(text, source or sources()[doc_id], stamp=prompt_sha256())
        if check:
            check(plan)
    except ValueError as e:
        return str(e)
    if plan.prompt_sha256 != prompt_sha256():
        return f"prompt_sha256 must be exactly {prompt_sha256()}"
    write_label(out, plan)
    if log:
        log_usage(out, usage_record(doc_id, model))
    return None


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    command = args[0] if args else ""
    if command == "prompt":
        target = Path(args[1]).expanduser() if len(args) > 1 else DEFAULT_PROMPT
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(build_prompt(), encoding="utf-8")
        print(f"Wrote {target} ({len(build_prompt()):,} characters). Attach it to the chat with the PDF.")
        return 0
    if command not in {"todo", "add"}:
        print(__doc__)
        return 2
    out = out_dir(argv)
    if command == "todo":
        for doc_id in sources():
            if not has_label(out, doc_id):
                print(f"{doc_id}\t{pdf_path(doc_id)}")
        return 0
    if command == "add" and len(args) == 3:
        model = option(argv, "model", "")
        if not model:
            print("Say which model made the reply: --model=NAME (as shown in the chat).")
            return 2
        if args[1] not in sources():
            print(f"Unknown document id {args[1]!r}.")
            return 2
        error = add(args[1], Path(args[2]).expanduser().read_text(encoding="utf-8"), model, out)
        if error:
            print(
                f"INVALID {args[1]}. Paste this into the chat and ask for the whole corrected JSON:\n{error}"
            )
            return 1
        print(f"ok     {args[1]} -> {out / (args[1] + '.json')}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
