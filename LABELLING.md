# Labelling guidelines (gold set v2)

Schema: `backend/app/schema.py` (the source of truth; this file explains how to fill it).
One JSON file per document in `data/gold/<id>.json`. Reference labels come from two blind
LLM labellers plus human adjudication of disagreements (see §10); the same rules bind all three.

## 0. Golden rule
Label **only what this document states**. Don't use the insurer's website, other documents or market knowledge.
Silence = `not_stated`. Inventing a value is the worst error; missing one is the second worst.

## 1. Scope
- Health and dental plans only; group/company products preferred.
- One record per document. If a document describes several plan tiers or options, label the **first
  listed tier that includes outpatient cover** (`outpatient_gp`, `outpatient_specialist` or `diagnostics`
  as standard, not as a paid add-on); if none does, label the first listed tier. A value shared by all
  tiers is labelled normally; where tiers differ, use the labelled tier's value.
- `tier_count`: how many tiers the document describes (1 if it has one). When it is more than 1,
  `plan_name` is the plan name with the labelled tier in parentheses, e.g. "Médis PME (Opção 1)";
  otherwise `plan_name` is null.
- Documents with several tiers, and how many, are logged in `data/gold/NOTES.md`. Other tiers are not
  evaluated.
- `plan_id`, `source_url`, `doc_type`, `country`, `language` come from `sources.yaml` and are not graded.

## 2. Evidence
- `page`: 1-based **physical** PDF page. `quote`: shortest verbatim span that proves the label,
  original language, 1–25 words, whitespace fixed only.
- Evidence is **required** for: every area status except `not_stated`; every limit, cost share and exclusion;
  every `stated` or `none` waiting period (`waiting_evidence`); every `none` limits or cost-sharing slot
  (`limits_evidence`, `cost_sharing_evidence`, e.g. the "Full cover" quote); and every plan-level fact that is set
  (`plan_evidence` keys: `is_group_product`, `network_model`, `territorial_scope`, `general_waiting`,
  plus `overall_limit` and `general_excess` when their status is `none`).
- Evidence is **not** required for `insurer` and `product_name` (they're graded, but they're the document
  header), nor for `tier_count` and `plan_name`.
- `not_stated` never has evidence.

## 3. Coverage status (all 15 areas, every plan)
| IPID cue | Table-of-cover cue | Status |
|---|---|---|
| ✓ under "What is insured? / Que riscos são segurados? / ¿Qué se asegura?" | row with a value or "Full cover" | `covered` |
| ✗ under "What is not insured? / Que riscos não são segurados? / ¿Qué no está asegurado?" | "Not covered", "No benefit", "—" | `excluded` |
| "coberturas opcionais / coberturas opcionales / optional / add-on" | separate add-on table | `optional_addon` |
| not mentioned | not mentioned | `not_stated` |

`!` items ("restrictions on cover") don't change status; they feed limits, cost sharing and waiting periods.

Area cues (PT / ES / EN):
- `inpatient`: hospitalização, internamento, cirurgia / hospitalización, cirugía / in-patient, hospital cover
- `day_case`: cirurgia de ambulatório / cirugía ambulatoria / day-case, day-patient
- `outpatient_gp`: clínica geral, medicina geral e familiar / medicina general, atención primaria / GP
- `outpatient_specialist`: consultas de especialidade / especialidades médicas / consultant, specialist
- `diagnostics`: meios complementares de diagnóstico, exames / pruebas diagnósticas / scans, MRI, x-ray
- `emergency`: urgência / urgencias / A&E, emergency
- `maternity`: parto, gravidez / parto, embarazo / maternity, pre-natal, post-natal
- `mental_health`: psiquiatria, psicologia / psiquiatría, psicología / psychiatric, mental health
- `dental`: estomatologia, medicina dentária / odontología, bucodental / dental
- `optical`: óculos, lentes / gafas, óptica / optical (lenses and frames; eye *consultations* → specialist)
- `therapies`: fisioterapia, MFR / fisioterapia, rehabilitación / physiotherapy, occupational, speech
- `pharmacy`: medicamentos (outside hospital) / farmacia / prescriptions
- `oncology`: oncologia (cancer only) / oncología / cancer care
- `overseas_emergency`: assistência em viagem, urgência no estrangeiro / asistencia en viaje / overseas emergency
- `telemedicine`: consulta online, videoconsulta / videoconsulta / digital GP, virtual consultation

A grouped row ("consultations and diagnostics") gives the same status and evidence to both areas.
Items with no area (second medical opinion, wellness discounts) are not labelled.

## 4. The three-way slot status (limits, cost sharing, waiting periods)
Every covered or optional area has three slots, each `stated`, `none` or `not_stated`:

| Document says | Slot status | Value |
|---|---|---|
| a number ("€2,000 per year", "copago 5 €", "9 meses") | `stated` | filled in |
| explicitly nothing ("Full cover", "sem copagamento", "no waiting period") | `none` | empty, with evidence |
| nothing, or "capitais variam conforme contratado", "see policy conditions" | `not_stated` | empty |

Evidence for `none` goes in `limits_evidence`, `cost_sharing_evidence` or `waiting_evidence`. A `stated`
limit or cost share carries its own evidence, so `limits_evidence` and `cost_sharing_evidence` stay empty.
At plan level, `none` uses the `plan_evidence` keys `overall_limit`, `general_excess` and `general_waiting`.

`excluded` and `not_stated` areas: all three slots stay `not_stated` and empty.
The same three-way status applies to the plan-level `overall_limit_status`, `general_excess_status` and
`general_waiting_status`.

## 5. Numbers
- Write amounts as **JSON numbers** with no separators: `2.000€`, `€2,000` → `2000`; `12,50 €` → `12.5`.
  Strings are rejected by the schema.
- One fact = one object. "€50 per visit, up to 10 visits per year" → two limits:
  `{money 50, per_visit}` and `{max_count 10, per_year}`. A limit never has both money and a count.
- **Cost sharing is what the member pays.** "comparticipação 80%" or "insurer pays 80%" →
  `coinsurance, member_pct 20`. "copago 5 € por consulta" → `copay_fixed 5, per_visit`.
  "€150 excess per claim" → `excess 150, per_claim`.
- Bases: `per_year` (calendar or policy year), `per_event` (per admission, per pregnancy, per treatment),
  `per_visit` (per consultation or session), `per_day` (per night in hospital, as a cap on treatment cost), `per_claim` (per claim submitted),
  `lifetime` (for the life of the policy). If a period or unit is stated but none fits, use the closest and
  log it in `ambiguities`.
- A percentage on a visits row ("50% up to €30 x 25 visits", "50% per visit") has basis `per_visit`. The
  count in the same row (`max_count 25`) is `unspecified` unless the document gives a period.
- `unspecified`: only when the document gives an amount (money, a count or a **percentage**) but **no period
  or unit** it applies to, e.g. "Excess €10" or "comparticipação 80%". Never guess a basis.
- Waiting periods in days: 1 month = 30, 1 year = 365. "9 meses" → 270.

### What to record
- Record only limits and cost shares **on treatment itself**. Leave out travel, accommodation, companion,
  repatriation and room-class allowances, and other side benefits (classes, home help, grants, hospital cash,
  per-night allowances). If the only limits an area has are left-out side benefits, `limits_status` is
  `not_stated`. For `overseas_emergency`, record the cap on medical or hospital expenses abroad, not
  repatriation, travel or companion costs.
- A section-wide excess ("Individual Day-to-day excess €10") is recorded as a cost share (`excess`, basis
  `unspecified` unless a period is stated) on **every area it covers**.
- If an area lists several treatment rows (child psychology, psycho-oncology or occupational therapy after
  the main row), record only the **area's first row** and log the others in `ambiguities`.
- Where an excess or cover level differs by hospital, use the **first private-hospital column** and log the
  other values in `ambiguities`.
- A limit shared by several areas is recorded only on the areas the document **explicitly ties it to**
  ("Parto (incluído no capital de hospitalização)" ties €20.000 to inpatient and to maternity; the quote is
  the sharing wording). Never copy it to an area the document does not name as sharing it: there
  `limits_status` stays `not_stated`.

## 6. Plan-level fields
- `overall_annual_limit`: a single cap on everything the plan pays in a year ("capital anual €25.000",
  "overall annual limit"). Basis is `per_year`; a cap the document gives for
  the plan as a whole without naming a period also goes here, with basis `unspecified`. Area-specific caps go on the area, not here.
- `general_excess`: an excess that applies to the whole plan, not one area. Kind is always `excess`.
- `general_waiting_period_days`: a waiting period for all cover ("período de carência geral").
  Area-specific periods (maternity: 10 months) go on the area.
- `network_model`: "prestações convencionadas / cuadro médico concertado / approved network" → `network`;
  "reembolso / reembolso de gastos / refund" → `reimbursement`; both → `mixed`.
- `territorial_scope` (from "Where am I covered? / Onde estou coberto? / ¿Dónde estoy cubierto?"):
  `national` = only the country of sale; `europe` = EU/EEA or "Europe"; `worldwide` = anywhere, with or
  without exceptions (e.g. "except USA"). Emergency-only cover abroad doesn't widen the scope;
  it sets `overseas_emergency`.
- `is_group_product`: `true` when the document text, **including the printed product name**, contains a group
  cue: Empresas, PME, Pymes, Colectivo(s), Company, Business, Corporate, or an employer scheme. Filenames and
  URLs do not count. `false` only if the document says individual ("Particulares", "Individual e Familiar") and
  has no group cue; otherwise null.

## 7. Exclusions
Only from the general exclusions list. One entry per category; several items in the same category →
one entry with several evidences. Area-level exclusions ("dental not covered") go to coverage `excluded`.

| Category | Includes |
|---|---|
| `pre_existing` | conditions known or existing before the start date |
| `cosmetic` | aesthetic or plastic surgery not medically needed |
| `fertility` | infertility treatment, IVF, assisted reproduction |
| `self_inflicted` | suicide attempts, deliberate self-injury |
| `alcohol_drugs` | alcoholism, drug use, intoxication |
| `hazardous_sports` | professional sport, dangerous or competitive sport |
| `compulsory_insurance` | events covered by compulsory insurance (work accidents, road traffic) |
| `epidemics` | declared epidemics or pandemics |
| `war_terrorism` | war, riots, terrorism, nuclear events |
| `experimental` | unproven, experimental or non-clinically necessary treatment |
| `other` | anything else (use sparingly) |

## 8. Ambiguity
If two readings are plausible, choose the one that claims **less** cover, and log `plan_id`, field and
reason in `ambiguities` (`scripts/compare.py` copies these into `data/gold/NOTES.md`). Logged fields are
reported separately in error analysis.

## 9. Held-out test split
Before running any extraction model: pick 6 docs (2 per language, at least 1 Irish table), write their ids to
`data/splits/test.txt` and commit. Never look at extraction outputs on them while iterating prompts.

## 10. How reference labels are made
1. Two labellers from different vendors each label every document blind, with these rules as their prompt.
2. Fields where they agree → accepted; you audit them against the PDF: 20 random agreed fields whose value
   is filled (not `not_stated` or empty) and 20 random agreed fields overall, accuracy reported separately.
3. Fields where they disagree → you decide, using these rules.

## 11. Eval mapping
- Area status: accuracy per area, macro-averaged; `not_stated → covered` (invented cover) reported on its own.
- Slot statuses: accuracy; `not_stated → stated` (invented value) reported on its own.
- Numbers: exact match after normalisation; a wrong `basis` or `kind` counts as wrong (`unspecified` is a
  value of its own).
- Waiting periods: exact days.
- Exclusions: precision, recall and F1 over categories.
- `tier_count` and `plan_name` are recorded, not graded.
- Evidence: page accuracy; every quote must appear in the text of its cited page, ignoring case, spacing and
  punctuation (`scripts/check_quotes.py`; checked, not graded).

<!-- adjudication-rulings -->
## 12. Adjudication rulings
Made after both labellers had finished (2026-12-21), so they are not part of the labelling prompt. They
bind every `decision:` and the audit. Add them to the sections above before any relabelling.

- **A bare "Covered" (§4)** states cover, not the absence of a limit or cost: the slot is `not_stated`.
  "Full cover" stays `none`.
- **A cap on a block of benefits (§5, §6)**, such as "maximum amount of outpatient benefits €4,000", is
  neither an area limit nor `overall_annual_limit`, unless the document names the areas it applies to. Log it
  in `ambiguities`.
- **Home birth (§5)** follows the first-row rule: an amount in the maternity area's first row is recorded;
  a flat grant or an amount in a later row is not.
