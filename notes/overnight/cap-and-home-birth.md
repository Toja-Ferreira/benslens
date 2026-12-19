# The shared outpatient cap and the home-birth question (LABELLING.md §5)

Written overnight. Counts come from the 359 disagreement entries and from scanning every limit in `data/labels/claude/` and `data/labels/local/`. Nothing is decided.

## 1. The shared "maximum outpatient benefits" cap

Seven Irish plans print one cap for a whole block of outpatient rows ("Maximum amount of outpatient benefits per member per policy year €4,000", "Out-patient limit €7,650", "€4,000 per renewal year"). The rules say:
- §5: a shared limit is recorded only on the areas the document **explicitly ties it to**; never copy it to an area the document does not name.
- §6: `overall_annual_limit` is a single cap on **everything** the plan pays; area caps go on the area.

### What the labellers did (scan of all 26 labels each)

| Plan | Claude (A) | Qwen (B) |
|---|---|---|
| `ie_irishlife_4d_health_5` | dental, emergency, outpatient_specialist | PLAN:overall_annual_limit |
| `ie_irishlife_business_plan_extra` | none | PLAN:overall_annual_limit |
| `ie_irishlife_first_cover` | none | diagnostics, emergency, outpatient_gp, outpatient_specialist |
| `ie_laya_companycare_advanced` | none | PLAN:overall_annual_limit |
| `ie_laya_companycare_plus` | none | PLAN:overall_annual_limit |
| `ie_laya_companyhealth` | none | PLAN:overall_annual_limit |
| `ie_vhi_company_plan_extra_l2` | dental, emergency, optical, outpatient_gp, therapies | none |

They never agree: A puts the cap on some outpatient areas (2 plans), B puts it in the plan-level overall limit (5 plans) or on four areas of one plan. Where A records it, it skips other areas of the same block (4D has it on specialist, emergency and dental, not on GP), so A is not consistent either.

### Entries affected: 15 of the 359 (limit entries only; their linked status entries follow)

- `ie_irishlife_4d_health_5` coverage.outpatient_specialist.limits (A: [{"money": 190.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | B: [{"money": 190.0, "basis": "per_visit"}])
- `ie_irishlife_4d_health_5` coverage.emergency.limits (A: [{"money": 50.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | B: [{"money": 50.0, "basis": "per_visit"}])
- `ie_irishlife_4d_health_5` coverage.dental.limits (A: [{"money": 4000.0, "basis": "per_year"}, {"money": 250.0, "basis": "unspecified" | B: [{"money": 50.0, "basis": "per_year"}])
- `ie_irishlife_first_cover` coverage.outpatient_specialist.limits (A: [{"money": 50.0, "basis": "per_visit"}] | B: [{"money": 1000.0, "basis": "per_year"}])
- `ie_vhi_company_plan_extra_l2` coverage.outpatient_gp.limits (A: [{"money": 60.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | B: [{"money": 60.0, "basis": "per_visit"}])
- `ie_vhi_company_plan_extra_l2` coverage.emergency.limits (A: [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}, { | B: [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}])
- `ie_vhi_company_plan_extra_l2` coverage.dental.limits (A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"},  | B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}])
- `ie_vhi_company_plan_extra_l2` coverage.optical.limits (A: [{"money": 150.0, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | B: [{"money": 150.0, "basis": "per_year"}, {"money": 30.0, "basis": "per_year"}])
- `ie_vhi_company_plan_extra_l2` coverage.therapies.limits (A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"},  | B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}])
- `ie_irishlife_4d_health_5` overall_annual_limit (A: null | B: {"money": 4000.0, "basis": "per_year"})
- `ie_irishlife_business_plan_extra` overall_annual_limit (A: null | B: {"money": 4000.0, "basis": "per_year"})
- `ie_irishlife_first_cover` coverage.diagnostics.limits (A: null | B: [{"money": 1000.0, "basis": "per_year"}])
- `ie_laya_companycare_advanced` overall_annual_limit (A: null | B: {"money": 7650.0, "basis": "per_year"})
- `ie_laya_companycare_plus` overall_annual_limit (A: null | B: {"money": 7650.0, "basis": "per_year"})
- `ie_laya_companyhealth` overall_annual_limit (A: null | B: {"money": 6400.0, "basis": "per_year"})

### Options

**C1. Record it on every outpatient area of the block.** Needs the document to "tie" the cap to areas; the Irish tables only say "outpatient benefits". Settles the 15 entries by choosing the side with the cap on outpatient areas, but it also needs new hand-written fields: in each of the 7 plans both labels omit the cap on most areas of the block. I cannot count those additions without reading each table (my guess is 3 to 6 per plan, so 20 to 40 fields). High effort, and the audit would find any miss.

**C2. Never record it as an area limit or an overall limit; leave it in `ambiguities`.** This is what §5 and §6 say if you read "explicitly ties it to the areas it names" strictly. Effect on the 15 entries: 13 settle with a plain `a` or `b` (in 7 plans the side without the cap is exactly the other side; Qwen's 5 overall limits and First Cover's 4 areas go to `a`/`b` the same way). 2 need a hand-written value: `ie_irishlife_4d_health_5` dental (A: €250 emergency dental plus the cap, B: €50 routine dental, so you pick the row first) and `ie_vhi_company_plan_extra_l2` optical (A: €150 plus the cap, B: €150 plus a €30 eye test). Cost: the cap is invisible to the gap analysis. The honest follow-up is a new field for section caps (a schema change, so Evening 3 scope, not tonight).

**C3. Allow it as `overall_annual_limit` (per_year) for these plans.** Fits Qwen's 5 plan-level entries and removes A's area caps, but it contradicts §6 ("a single cap on everything"): out-patient cover would show a cap that the in-patient cover does not have. Needs a rule change, and the gap flags would read it as a whole-plan cap. Not recommended.

**Recommendation: C2.** It follows the rules as written, settles 13 of 15 entries mechanically, and adds no fields. Tell me if you would rather change the schema (then C1 plus a `section_caps` field is the clean answer).

## 2. Home-birth amounts and maternity limits

§5 says leave out "travel, accommodation, companion, repatriation and room-class allowances, and other side benefits (classes, home help, grants, hospital cash, per-night allowances)". It does not say whether "up to €3,750 per year towards homebirth costs" is a grant or the cost of the birth itself.

### What the labellers did

| Plan | Claude (A) maternity limits | Qwen (B) maternity limits |
|---|---|---|
| 4D Health 5 | 3 nights hospital cover | home birth €4,000 per event |
| Laya CompanyCare Advanced | home-birth €3,750 per year | €2,500 per pregnancy (consultations) + €3,750 per year; also €3,750 under *inpatient* |
| Laya CompanyCare Plus | 3 nights + €3,500 per year | €600 per pregnancy + €3,500 per year; also €3,500 under *inpatient* |
| Laya CompanyHealth | 3 nights + €3,000 per year | €250 per pregnancy + €3,000 per year |
| VHI Company Plan Extra L2 | 3 in-patient days | home birth €3,500 + care €500 per pregnancy |
| VHI EnhancedCare 350 | 3 in-patient days | 3 days + home birth, post-natal nursing and other extras |
| Irish Life Business Plan Extra | none | 'Grant-in-aid' €3,450 + €250 consultations |

So **9 entries** hinge on this (7 maternity limit lists plus 2 where B put the home-birth amount under inpatient; the inpatient ones are settled by the area rule whatever you choose).

### Options

**H1. Home-birth amounts are side benefits: leave them out.** Maternity limits keep only the hospital stay and consultation rows. Plain `a`: 4D, VHI Extra L2, VHI EnhancedCare (3). Hand-written values: Laya Advanced (A minus the €3,750: empty), Plus and CompanyHealth (A minus the amount: 3 nights), Business Plan Extra (B minus the grant) (4). Consistent with the word "grants", but a home birth is arguably the treatment itself.

**H2. They are maternity treatment limits: keep them.** Everything B recorded stays and A gains the missing ones. Plain `b`: none, because each side is missing something. Hand-written values in all 7. Conflicts with the first-row rule (B adds later rows).

**H3. The first-row rule decides.** Only the area's first row is recorded (§5); an amount in that row counts as a cost of treatment, a flat 'grant-in-aid' sum or a later row does not. Plain `a`: 4D, Laya Plus, Laya CompanyHealth, VHI Extra L2, VHI EnhancedCare (5); Laya Advanced is plain `a` too if page 1 shows the first row is the home-birth amount alone (A omitted the "3 nights" there while including them in Plus and CompanyHealth: check) ; Business Plan Extra is yours (is the 'Grant-in-aid' row a grant?). 6 mechanical, 1 yours.

**Recommendation: H3.** It uses a rule that already exists, and it settles the most entries without hand-written values. Ask me to add one sentence to LABELLING.md §5 if you choose it (I have not touched the file).

Caveat: I did not open the PDF pages for every row above; the table is built from the labels and their quotes.

Evidence for C2 from the labels themselves: Claude's own ambiguity note for `ie_irishlife_business_plan_extra` (in `data/gold/NOTES.md`) says "'Maximum limits per policy €4000' applies only to the Day to Day Benefits section, not the whole plan; left not_stated". That is the §6 reading, which Qwen did not follow in 5 plans.
