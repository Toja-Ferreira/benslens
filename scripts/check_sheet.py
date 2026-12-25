"""Write docs/check-sheet.csv: 50 random values for a person to check against the documents, Portugal first.

Usage:  python scripts/check_sheet.py          refuses if the sheet exists: it may hold a person's answers
        python scripts/check_sheet.py --add=8 multicare victoria
                                               adds values from plans whose id has one of the words, after the
                                               rows already there, which stay as they are
Only values the app shows from the automatic plans and the public baseline, which nobody has checked.
"certo / errado" and "notas" are left empty for the person. Nothing here says whether a value is right.
"alterado depois" is written by hand when a value on the sheet was looked at again or changed in the app; the
row itself stays as it was drawn.
Half of each country's plan rows are figures, more than their share, so the result is not the error rate of
all values.
"""

import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from labelling import LABELS, ROOT

OUT = ROOT / "docs" / "check-sheet.csv"
SEED = 20261225
PLAN = {"PT": 30, "ES": 5, "FR": 4, "IT": 3}  # and PUBLIC from the public systems: 50 in all
PUBLIC = {"PT": 6, "FR": 1, "IT": 1}
HEAD = ["n", "país", "plano", "área", "o que verificar", "valor", "citação", "página", "ligação",
        "certo / errado", "notas", "alterado depois"]  # fmt: skip
STATUS = {"covered": "coberto", "excluded": "excluído", "optional_addon": "opcional, pago à parte"}
PUBLIC_STATUS = {"covered": "coberto", "partial": "coberto em parte", "not_covered": "não coberto"}
AREA = {
    "inpatient": "internamento", "day_case": "cirurgia de ambulatório", "outpatient_gp": "clínica geral",
    "outpatient_specialist": "consultas de especialidade", "diagnostics": "exames e análises",
    "emergency": "urgência", "maternity": "gravidez e parto", "mental_health": "saúde mental",
    "dental": "dentista", "optical": "óculos e lentes", "therapies": "fisioterapia e outras terapias",
    "pharmacy": "medicamentos", "oncology": "cancro", "overseas_emergency": "urgência no estrangeiro",
    "telemedicine": "consulta à distância",
}  # fmt: skip
BASIS = {
    "per_year": "por ano", "per_month": "por mês", "per_24_months": "de 2 em 2 anos",
    "per_event": "por ocorrência", "per_visit": "por consulta ou ato", "per_day": "por dia",
    "per_claim": "por pedido", "per_prescription": "por receita", "lifetime": "durante todo o contrato",
    "other": "outro período", "unspecified": "o documento não diz o período",
}  # fmt: skip
KIND = {"coinsurance": "percentagem", "excess": "franquia", "copay_fixed": "valor fixo"}
CHARGE = {"free": "gratuito", "charged": "paga uma parte"}

Row = dict[str, Any]


def amount(item: dict[str, Any]) -> str:
    if item.get("money"):
        what = f"{item['money']['amount']:g} EUR"
    elif item.get("member_pct") is not None:
        what = f"{item['member_pct']:g}% a cargo da pessoa"
    else:
        what = f"máx. {item['max_count']}"
    return f"{what} ({BASIS[item['basis']]})"


def plan_rows(plan: dict[str, Any]) -> list[Row]:
    rows: list[Row] = []
    url = plan["source_url"]

    def add(area: str, what: str, value: str, evidence: list[dict[str, Any]]) -> None:
        if evidence:  # a value with nothing to compare it with cannot be checked
            e = evidence[0]
            rows.append({"país": plan["country"], "plano": f"{plan['insurer']}: {plan['product_name']}",
                         "área": AREA[area], "o que verificar": what, "valor": value, "citação": e["quote"],
                         "página": e["page"], "ligação": f"{url}#page={e['page']}"})  # fmt: skip

    for a in plan["coverage"]:
        if a["status"] in STATUS:
            add(a["area"], "estado", STATUS[a["status"]], a["evidence"])
        for limit in a["limits"]:
            add(a["area"], "limite", amount(limit), limit["evidence"])
        for cost in a["cost_sharing"]:
            add(a["area"], f"o que a pessoa paga ({KIND[cost['kind']]})", amount(cost), cost["evidence"])
        if a["waiting_status"] == "stated":
            add(a["area"], "carência", f"{a['waiting_period_days']} dias", a["waiting_evidence"])
        for slot, what in (
            ("limits", "limite"),
            ("cost_sharing", "o que a pessoa paga"),
            ("waiting", "carência"),
        ):
            if a[f"{slot}_status"] == "none":
                add(a["area"], what, "nenhum: o documento diz isso", a[f"{slot}_evidence"])
    return rows


def public_rows(data: dict[str, Any]) -> list[Row]:
    rows: list[Row] = []
    for a in data["areas"]:
        for field, evidence, names in (
            ("status", "evidence", PUBLIC_STATUS),
            ("charge", "charge_evidence", CHARGE),
        ):
            if a[field] in names and a[evidence]:
                e = a[evidence][0]
                source = data["sources"][e["source"]]
                link = f"{source['url']}#page={e['page']}" if source["pdf"] else source["url"]
                rows.append({"país": data["country"], "plano": f"SISTEMA PÚBLICO: {source['title']}",
                             "área": AREA[a["area"]],
                             "o que verificar": "estado" if field == "status" else "custo",
                             "valor": names[a[field]],
                             "citação": e["quote"], "página": e["page"], "ligação": link})  # fmt: skip
    return rows


def pick(rows: list[Row], count: int, rng: random.Random) -> list[Row]:
    """At random, one from each plan in turn, so that a long document does not fill the sheet."""
    by_plan: dict[str, list[Row]] = defaultdict(list)
    for row in rows:
        by_plan[row["ligação"].split("#")[0]].append(row)
    piles = [rng.sample(v, len(v)) for _, v in sorted(by_plan.items())]
    rng.shuffle(piles)
    turns = [pile[i] for i in range(max(map(len, piles), default=0)) for pile in piles if i < len(pile)]
    if len(turns) < count:
        raise ValueError(f"only {len(turns)} values, {count} needed")
    return sorted(turns[:count], key=lambda r: (r["plano"], r["página"]))


def build(plans: list[dict[str, Any]], public: dict[str, dict[str, Any]], seed: int = SEED) -> list[Row]:
    rng = random.Random(seed)
    chosen: list[Row] = []
    for country in PLAN:
        rows = [r for p in plans if p["country"] == country for r in plan_rows(p)]
        states = PLAN[country] // 2  # the rest are figures, where the readings go wrong more often
        chosen += pick([r for r in rows if r["o que verificar"] != "estado"], PLAN[country] - states, rng)
        chosen += pick([r for r in rows if r["o que verificar"] == "estado"], states, rng)
        if country in PUBLIC:
            chosen += pick(public_rows(public[country]), PUBLIC[country], rng)
    return chosen


def extra(plans: list[dict[str, Any]], count: int, seed: int = SEED) -> list[Row]:
    """Half figures, half statuses, one from each plan in turn."""
    rng = random.Random(seed)
    rows = [r for p in plans for r in plan_rows(p)]
    figures = pick([r for r in rows if r["o que verificar"] != "estado"], count - count // 2, rng)
    return figures + pick([r for r in rows if r["o que verificar"] == "estado"], count // 2, rng)


def append(path: Path, rows: list[Row]) -> None:
    with path.open(encoding="utf-8-sig", newline="") as file:
        there = list(csv.DictReader(file))
    if {r["ligação"].split("#")[0] for r in there} & {r["ligação"].split("#")[0] for r in rows}:
        raise ValueError("the sheet already has values from these plans")
    ends = path.read_bytes().endswith(b"\n")  # a spreadsheet may have saved it without the last line break
    with path.open("a", encoding="utf-8", newline="") as file:
        file.write("" if ends else "\r\n")
        csv.DictWriter(file, HEAD, restval="").writerows(
            {"n": n, **row} for n, row in enumerate(rows, len(there) + 1)
        )


def load(path: Path) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def main(argv: list[str]) -> int:
    plans = [
        load(p) for p in sorted((LABELS / "automatic").glob("*.json")) if not p.name.endswith(".error.json")
    ]
    if argv and argv[0].startswith("--add="):
        found = extra([p for p in plans if any(w in p["plan_id"] for w in argv[1:])], int(argv[0][6:]))
        append(OUT, found)
        print(f"{len(found)} values added to {OUT.relative_to(ROOT)}")
        return 0
    if OUT.exists():
        print(f"{OUT.name} exists and may hold answers. Move it away to draw a new one.")
        return 1
    rows = build(plans, {c: load(ROOT / "data" / "baseline" / f"{c}.json") for c in PUBLIC})
    with OUT.open("w", encoding="utf-8-sig", newline="") as file:  # the mark lets Excel read the accents
        writer = csv.DictWriter(file, HEAD, restval="")
        writer.writeheader()
        writer.writerows({"n": n, **row} for n, row in enumerate(rows, 1))
    print(f"{len(rows)} values in {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
