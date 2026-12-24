"""Compare the two labellers' outputs and prepare the human adjudication.

Usage:  python scripts/compare.py [--force]
Writes data/gold/drafts/<id>.json ("PENDING" where the labellers differ), data/gold/NOTES.md,
data/labels/{disagreements,audit,agreement}.md. Decisions and audit marks already entered are kept;
it stops rather than drop one, unless --force. Final gold is reset to drafts: run merge_gold.py after.
"""

import copy
import json
import random
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from labelling import LABELS, ROOT, RULES, Plan, prompt_sha256, sources

AUDIT_SEED, AUDIT_SIZE = 20261214, 20  # per sample
PENDING = "PENDING"
PAGES = ".pages"
# trailing legal forms, after punctuation is gone ("S.A." -> "s a"); not part of an insurer's identity
LEGAL_SUFFIX = r"(?: (?:dac|sa|s a|sau|s a u|sl|s l|slu|s l u|ltd|limited|plc|lda|ag|gmbh|inc))+$"
UNGRADED = ("tier_count", "plan_name")
EMPTY: tuple[Any, ...] = ("not_stated", None, [])  # False is a real answer
TOP = ["insurer", "product_name", "plan_name", "tier_count", "is_group_product", "network_model",
       "territorial_scope", "overall_limit_status", "general_excess_status",
       "general_waiting_status"]  # fmt: skip
TOP_VALUES = ["overall_annual_limit", "general_excess", "general_waiting_period_days"]
# plan field -> its plan_evidence key
EVIDENCE_KEY = {
    "is_group_product": "is_group_product",
    "network_model": "network_model",
    "territorial_scope": "territorial_scope",
    "general_waiting_status": "general_waiting",
    "overall_limit_status": "overall_limit",
    "general_excess_status": "general_excess",
    "general_waiting_period_days": "general_waiting",
}
SLOTS = {  # status field -> (value field, evidence field)
    "limits_status": ("limits", "limits_evidence"),
    "cost_sharing_status": ("cost_sharing", "cost_sharing_evidence"),
    "waiting_status": ("waiting_period_days", "waiting_evidence"),
}
NO_COVER = ("excluded", "not_stated")


@dataclass
class Field:
    value: Any
    pages: list[int]
    quotes: list[str]


def _field(value: Any, evidence: list[dict[str, Any]]) -> Field:
    return Field(value, sorted({e["page"] for e in evidence}), [e["quote"] for e in evidence])


def _norm_items(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Limits and cost shares are sets: drop evidence and empty keys, sort."""
    plain = [{k: v for k, v in i.items() if k != "evidence" and v is not None} for i in items]
    for item in plain:
        if "money" in item:
            item["money"] = item["money"]["amount"]
    unique = {json.dumps(i, sort_keys=True): i for i in plain}
    return [unique[key] for key in sorted(unique)]


def flatten(plan: dict[str, Any]) -> dict[str, Field]:
    out: dict[str, Field] = {}
    for name in TOP:
        out[name] = _field(plan[name], plan["plan_evidence"].get(EVIDENCE_KEY.get(name, ""), []))
    for name in ("overall_annual_limit", "general_excess"):
        item = plan[name]
        out[name] = _field(_norm_items([item])[0] if item else None, item["evidence"] if item else [])
    out["general_waiting_period_days"] = _field(plan["general_waiting_period_days"], [])
    for area in plan["coverage"]:
        prefix = f"coverage.{area['area']}."
        out[prefix + "status"] = _field(area["status"], area["evidence"])
        for status, (_, evidence) in SLOTS.items():
            out[prefix + status] = _field(area[status], area[evidence] if area[status] == "none" else [])
        for name in ("limits", "cost_sharing"):
            out[prefix + name] = _field(
                _norm_items(area[name]), [e for i in area[name] for e in i["evidence"]]
            )
        days = area["waiting_period_days"]
        out[prefix + "waiting_period_days"] = _field(days, area["waiting_evidence"] if days else [])
    for item in plan["exclusions"]:
        out[f"exclusions.{item['category']}"] = _field(True, item["evidence"])
    return out


def _same(path: str, a: Any, b: Any) -> bool:
    if path == "plan_name" and a and b:  # the tier in parentheses is what matters
        a, b = (re.findall(r"\(([^()]*)\)", v)[-1:] or [v] for v in (a, b))
        a, b = a[0], b[0]
    if isinstance(a, str) and isinstance(b, str):
        a, b = (" ".join(re.sub(r"[^\w]+", " ", v.casefold()).split()) for v in (a, b))
        if path == "insurer":
            a, b = (re.sub(LEGAL_SUFFIX, "", v) for v in (a, b))
    return bool(a == b)


@dataclass
class Result:
    agreed: dict[str, Field]
    disagreed: dict[str, tuple[Field, Field]]


def _whole_area(fields: dict[str, Field], path: str, status: Field) -> Field:
    """For a status decision that takes the whole area, show what comes with it."""
    prefix = path.removesuffix("status")
    extra = {
        p.removeprefix(prefix): f.value
        for p, f in fields.items()
        if p.startswith(prefix) and p != path and f.value not in EMPTY
    }
    return Field({"status": status.value, **extra}, status.pages, status.quotes) if extra else status


def compare(a: dict[str, Any], b: dict[str, Any]) -> Result:
    fa, fb = flatten(a), flatten(b)
    empty = Field(False, [], [])
    result = Result({}, {})
    for path in [*fa, *(p for p in fb if p not in fa)]:
        x, y = fa.get(path, empty), fb.get(path, empty)
        parts = path.split(".")
        leaf = parts[-1]
        if parts[0] == "coverage" and leaf != "status":
            status = f"coverage.{parts[1]}.status"
            if {fa[status].value, fb[status].value} & set(NO_COVER):
                continue  # forced by the schema on that side; the status decision takes the whole area
        is_value = leaf in TOP_VALUES or leaf in ("limits", "cost_sharing", "waiting_period_days")
        if is_value and not x.value and not y.value:
            continue  # the status field already covers "nothing here"
        if not _same(path, x.value, y.value):
            if parts[0] == "coverage" and leaf == "status" and {x.value, y.value} & set(NO_COVER):
                x, y = _whole_area(fa, path, x), _whole_area(fb, path, y)
            result.disagreed[path] = (x, y)
            continue
        result.agreed[path] = x
        if x.pages and y.pages:
            if set(x.pages) & set(y.pages):
                result.agreed[path + PAGES] = Field(x.pages, x.pages, x.quotes)
            else:
                result.disagreed[path + PAGES] = (
                    Field(x.pages, x.pages, x.quotes),
                    Field(y.pages, y.pages, y.quotes),
                )
    return result


def field_type(path: str) -> str:
    if path.endswith(PAGES):
        return "evidence_pages"
    if path.startswith("exclusions."):
        return "exclusion"
    leaf = path.split(".")[-1]
    if leaf == "status":
        return "area_status"
    if leaf.endswith("_status"):
        return "slot_status"
    if leaf in ("limits", "overall_annual_limit"):
        return "limits"
    if leaf in ("cost_sharing", "general_excess"):
        return "cost_sharing"
    if leaf.endswith("waiting_period_days"):
        return "waiting_days"
    return "plan_field"


def _area(plan: dict[str, Any], name: str) -> dict[str, Any]:
    found: dict[str, Any] = next(c for c in plan["coverage"] if c["area"] == name)
    return found


def apply(target: dict[str, Any], source: dict[str, Any], path: str) -> None:
    """Copy the value at `path`, with its evidence, from one label into another."""
    parts = path.removesuffix(PAGES).split(".")
    if parts[0] == "coverage":
        to, frm, leaf = _area(target, parts[1]), _area(source, parts[1]), parts[2]
        if leaf == "status" and {to["status"], frm["status"]} & set(NO_COVER):
            to.update(copy.deepcopy(frm))
            return
        keys = [leaf]
        if leaf == "status":
            keys.append("evidence")
        elif leaf in SLOTS:
            keys.append(SLOTS[leaf][1])
        elif leaf == "waiting_period_days":
            keys.append("waiting_evidence")
        for key in keys:
            to[key] = copy.deepcopy(frm[key])
    elif parts[0] == "exclusions":
        others = [e for e in target["exclusions"] if e["category"] != parts[1]]
        target["exclusions"] = others + [e for e in source["exclusions"] if e["category"] == parts[1]]
    else:
        name = parts[0]
        target[name] = copy.deepcopy(source[name])
        if name in EVIDENCE_KEY:
            key = EVIDENCE_KEY[name]
            target["plan_evidence"].pop(key, None)
            if key in source["plan_evidence"]:
                target["plan_evidence"][key] = source["plan_evidence"][key]


def draft(a: dict[str, Any], result: Result) -> dict[str, Any]:
    """A's label with "PENDING" wherever a decision is open, so it cannot validate as final gold."""
    out = copy.deepcopy(a)
    for path in result.disagreed:
        parts = path.removesuffix(PAGES).split(".")
        pages = path.endswith(PAGES)
        if parts[0] == "coverage":
            area, leaf = _area(out, parts[1]), parts[2]
            if pages:
                if leaf == "status":
                    area["evidence"] = PENDING
                elif leaf in SLOTS:
                    area[SLOTS[leaf][1]] = PENDING
                else:
                    area["waiting_evidence" if leaf == "waiting_period_days" else leaf] = PENDING
                continue
            slots = [f"coverage.{parts[1]}.{s}" for s in SLOTS]
            if leaf == "status" and not any(s in result.agreed or s in result.disagreed for s in slots):
                area.clear()  # the status decision takes the whole area
                area["area"] = parts[1]
            area[leaf] = PENDING
        elif parts[0] == "exclusions":
            out["exclusions"] = [e for e in out["exclusions"] if e["category"] != parts[1]]
            out["exclusions"].append({"category": parts[1], "evidence": PENDING})
        elif pages and parts[0] in EVIDENCE_KEY:
            out["plan_evidence"][EVIDENCE_KEY[parts[0]]] = PENDING
        else:
            out[parts[0]] = PENDING
    return out


def gold_vendor() -> str | None:
    """Which labeller B the final gold was built with. Gold without the marker is from gemini."""
    gold = ROOT / "data" / "gold"
    if (gold / "VENDOR").exists():
        return (gold / "VENDOR").read_text(encoding="utf-8").strip()
    return "gemini" if any(gold.glob("*.json")) else None


def write_draft(doc: str, a: dict[str, Any], result: Result) -> None:
    drafts = ROOT / "data" / "gold" / "drafts"
    drafts.mkdir(parents=True, exist_ok=True)
    body = json.dumps(draft(a, result), indent=2, ensure_ascii=False)
    (drafts / f"{doc}.json").write_text(body + "\n", encoding="utf-8")
    (ROOT / "data" / "gold" / f"{doc}.json").unlink(missing_ok=True)  # never leave a stale final file


def _line(label: str, f: Field) -> str:
    quotes = " / ".join(json.dumps(q, ensure_ascii=False) for q in f.quotes[:3])
    return f"- {label}: {json.dumps(f.value, ensure_ascii=False)} | pages {f.pages} | {quotes}"


Key = tuple[str, str, str, str]


def read_decisions(text: str) -> dict[Key, str]:
    """(id, path, A line, B line) -> decision, for every entry that has one."""
    found: dict[Key, str] = {}
    doc = path = a = b = ""
    for line in text.splitlines():
        if line.startswith("## "):
            doc = line[3:].strip()
        elif line.startswith("### "):
            path = line[4:].strip()
        elif line.startswith("- A"):
            a = line
        elif line.startswith("- B"):
            b = line
        elif line.startswith("decision:") and line[9:].strip():
            found[(doc, path, a, b)] = line[9:].strip()
    return found


def decision_keys(doc: str, result: Result) -> dict[str, Key]:
    """A decision only counts for the exact A and B values it was written against."""
    return {p: (doc, p, _line("A", x), _line("B", y)) for p, (x, y) in result.disagreed.items()}


def disagreements_md(
    results: dict[str, Result], old: dict[Key, str], vendor: str = "gemini"
) -> tuple[str, set[Key]]:
    lines = [
        f"# Disagreements: A = Claude, B = {vendor.capitalize()}",
        'After each `decision:` write `a`, `b`, or on one line {"value": <as in the schema>, "page": 1,',
        '"quote": "..."}. A `status` decision on an excluded or not stated area takes that whole area.',
    ]
    used: set[Key] = set()
    for doc, result in results.items():
        if not result.disagreed:
            continue
        lines += ["", f"## {doc}"]
        for path, key in decision_keys(doc, result).items():
            a, b = key[2:]
            used.add(key)
            lines += ["", f"### {path}", a, b, f"decision: {old.get(key, '')}".rstrip()]
    return "\n".join(lines) + "\n", set(old) - used


def read_marks(text: str) -> dict[str, str]:
    return {
        m[1]: m[2]
        for m in re.finditer(r"^### (.+)\n(?:- .*\n)+correct: \[([^\]\n]*\S[^\]\n]*)\]", text, re.M)
    }


def audit_md(results: dict[str, Result], old: dict[str, str]) -> tuple[str, set[str], dict[str, list[str]]]:
    """Two independent samples of agreed fields. Returns the text, dropped marks and title -> samples."""
    pool = sorted(
        (doc, path)
        for doc, r in results.items()
        for path in r.agreed
        if not path.endswith(PAGES) and path not in UNGRADED
    )
    filled = [(doc, path) for doc, path in pool if results[doc].agreed[path].value not in EMPTY]
    samples: dict[tuple[str, str], list[str]] = defaultdict(list)
    for name, population in (("filled", filled), ("all", pool)):
        rng = random.Random(f"{AUDIT_SEED}-{name}")
        for item in rng.sample(population, min(AUDIT_SIZE, len(population))):
            samples[item].append(name)
    lines = [
        f"# Audit of {len(samples)} agreed fields (seed {AUDIT_SEED})",
        f"Two samples of up to {AUDIT_SIZE}: `filled` ({len(filled)} fields) and `all` ({len(pool)}).",
        "Check each against the PDF. Put x (right) or n (wrong) in the brackets.",
    ]
    membership = {}
    for doc, path in sorted(samples):
        f = results[doc].agreed[path]
        title = f"{doc} :: {path} = {json.dumps(f.value, ensure_ascii=False)}"
        membership[title] = samples[(doc, path)]
        lines += ["", f"### {title}", f"- sample: {', '.join(membership[title])}", _line("agreed", f)]
        lines.append(f"correct: [{old.get(title, ' ')}]")
    return "\n".join(lines) + "\n", set(old) - set(membership), membership


def agreement_md(
    results: dict[str, Result],
    meta: dict[str, tuple[str, str]],
    marks: dict[str, str],
    membership: dict[str, list[str]],
    usage: list[str],
) -> str:
    counts: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for doc, result in results.items():
        for agreed, paths in ((1, result.agreed), (0, result.disagreed)):
            for path in paths:
                if path in UNGRADED:
                    continue
                kind = field_type(path)
                groups = [("field type", kind)]
                if kind != "evidence_pages":
                    groups += [
                        ("overall", "all values"),
                        ("language", meta[doc][0]),
                        ("doc type", meta[doc][1]),
                    ]
                    if not agreed or result.agreed[path].value not in EMPTY:
                        groups.append(("overall", "values either labeller filled"))
                for group, name in groups:
                    counts[group][name][0] += agreed
                    counts[group][name][1] += 1
    lines = [f"# Agreement between labellers ({len(results)} documents)",
             "Overall and per language count values only.",
             "Evidence pages agree if the two page sets overlap."]  # fmt: skip
    for group in ("overall", "language", "doc type", "field type"):
        lines += ["", f"| {group} | agreed | fields | rate |", "|---|---|---|---|"]
        lines += [f"| {n} | {a} | {t} | {a / t:.0%} |" for n, (a, t) in sorted(counts[group].items())]
    lines += ["", "| document | disagreements |", "|---|---|"]
    lines += [f"| {doc} | {len(result.disagreed)} |" for doc, result in results.items()]
    lines += ["", *usage, ""]
    for name, label in (("filled", "filled values"), ("all", "all values")):
        titles = [t for t, names in membership.items() if name in names]
        checked = [m for t in titles if (m := marks.get(t, "").strip().lower()) in ("x", "n")]
        lines.append(
            f"Audit, {label}: {checked.count('x')} of {len(checked)} checked are correct "
            f"(sample of {len(titles)})."
        )
    return "\n".join(lines) + "\n"


def notes_md(old: str, labels: dict[str, tuple[dict[str, Any], dict[str, Any]]]) -> str:
    start, end = "<!-- tiers:start -->", "<!-- tiers:end -->"
    rows = [
        f"- {doc}: {a['tier_count']} tiers (A), {b['tier_count']} (B); "
        f"labelled: {a['plan_name'] or b['plan_name']}"
        for doc, (a, b) in labels.items()
        if max(a["tier_count"], b["tier_count"]) > 1
    ]
    unsure = [
        f"- {doc} ({who}): {note}"
        for doc, pair in labels.items()
        for who, label in zip("AB", pair, strict=True)
        for note in label["ambiguities"]
    ]
    heading = "## Documents with several tiers (one labelled: LABELLING.md §1)"
    block = "\n".join([start, heading, *rows, "", "## Ambiguities logged by the labellers", *unsure, end])
    if start in old:
        return old[: old.index(start)] + block + old[old.index(end) + len(end) :]
    return (old or "# Labelling notes\n") + "\n" + block + "\n"


def load(vendor: str, doc: str) -> dict[str, Any] | None:
    path = LABELS / vendor / f"{doc}.json"
    if not path.exists():
        return None
    return Plan.model_validate_json(path.read_text(encoding="utf-8")).model_dump(mode="json")


def labelled(vendor: str = "gemini") -> dict[str, tuple[dict[str, Any], dict[str, Any]]]:
    """Documents with both labels, both made with the same known version of the rules."""
    pairs = {doc: (load("claude", doc), load(vendor, doc)) for doc in sorted(sources())}
    return {
        doc: (a, b)
        for doc, (a, b) in pairs.items()
        if a and b and a["prompt_sha256"] == b["prompt_sha256"] and a["prompt_sha256"] in RULES
    }


def stale(vendor: str = "gemini") -> list[str]:
    """`vendor/doc` for every label left out by `labelled` and not made with the current prompt."""
    done = labelled(vendor)
    return [
        f"{who}/{doc}"
        for doc in sorted(sources())
        for who in ("claude", vendor)
        if doc not in done
        and (label := load(who, doc)) and label["prompt_sha256"] != prompt_sha256()
    ]


def usage_lines(vendor: str = "gemini") -> list[str]:
    path = LABELS / vendor / "usage.jsonl"
    records = [json.loads(line) for line in _read(path).splitlines() if line]
    lines = []
    for name, rows in (
        ("all attempts, any prompt", records),
        ("labels on the current prompt", [r for r in records if r.get("prompt_sha256") == prompt_sha256()]),
    ):
        keys = ("prompt_tokens", "output_tokens", "thought_tokens", "total_tokens")
        tokens = {k: sum(r.get(k) or 0 for r in rows) for k in keys}
        seconds = sum(r.get("seconds") or 0 for r in rows)
        # a run that logged no usage (a local model) must not read as "0 tokens, 0 s"
        if not any(r.get(k) for r in rows for k in (*keys, "seconds")):
            lines.append(f"{vendor}, {name}: {len(rows)} calls, tokens and time not recorded.")
            continue
        lines.append(
            f"{vendor}, {name}: {len(rows)} calls, {tokens['total_tokens']:,} tokens "
            f"({tokens['prompt_tokens']:,} in, {tokens['output_tokens']:,} out, "
            f"{tokens['thought_tokens']:,} thinking), {seconds:,.0f} s."
        )
    return lines


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def vendor_option(argv: list[str]) -> str:
    """The labeller B directory under data/labels: gemini unless --vendor=<name>."""
    names = [a.split("=", 1)[1] for a in argv if a.startswith("--vendor=")]
    name = names[-1] if names else "gemini"
    if (
        not name
        or name in {"claude", "gold"}
        or "/" in name
        or name.startswith(".")
        or name.startswith("compare-")
    ):
        raise SystemExit(f"--vendor must be a plain labeller directory under data/labels, not {name!r}")
    return name


def main(argv: list[str]) -> int:
    vendor = vendor_option(argv)
    trial = vendor != "gemini"  # a trial labeller never touches the shared reports or the gold files
    out = LABELS / f"compare-{vendor}" if trial else LABELS
    out.mkdir(parents=True, exist_ok=True)
    owner = gold_vendor()
    keep_gold = trial or owner not in (None, "gemini")
    if owner not in (None, "gemini") and not trial:
        print(f"data/gold was built with --vendor={owner}: reports only, gold left untouched.")
    labels = labelled(vendor)
    results = {doc: compare(a, b) for doc, (a, b) in labels.items()}
    dis_file, audit_file = out / "disagreements.md", out / "audit.md"
    dis, lost = disagreements_md(results, read_decisions(_read(dis_file)), vendor)
    audit, lost_marks, membership = audit_md(results, read_marks(_read(audit_file)))
    if (lost or lost_marks) and "--force" not in argv:
        print(f"Stopped: {len(lost)} decisions and {len(lost_marks)} audit marks would be dropped (--force).")
        return 1
    if not keep_gold:
        for doc, result in results.items():
            write_draft(doc, labels[doc][0], result)  # merge_gold.py turns these into final gold
        for doc in set(sources()) - set(labels):  # a label went away: its gold is stale
            (ROOT / "data" / "gold" / f"{doc}.json").unlink(missing_ok=True)
            (ROOT / "data" / "gold" / "drafts" / f"{doc}.json").unlink(missing_ok=True)
    dis_file.write_text(dis, encoding="utf-8")
    audit_file.write_text(audit, encoding="utf-8")
    meta = {doc: (sources()[doc]["language"], sources()[doc]["doc_type"]) for doc in results}
    report = agreement_md(results, meta, read_marks(audit), membership, usage_lines(vendor))
    (out / "agreement.md").write_text(report, encoding="utf-8")
    gold = ROOT / "data" / "gold"
    if not keep_gold:
        (gold / "NOTES.md").write_text(notes_md(_read(gold / "NOTES.md"), labels), encoding="utf-8")
    old = stale(vendor)
    if old:
        print(f"{len(old)} labels were made with another prompt and were left out; re-run: {', '.join(old)}")
    missing = sorted(set(sources()) - set(labels))
    print(f"{len(results)} compared, {sum(len(r.disagreed) for r in results.values())} disagreements")
    if missing:
        print(f"{len(missing)} without both labels")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
