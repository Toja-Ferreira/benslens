# `local` against gold, test split (6 documents)

Written by `scripts/score.py`. Do not edit by hand.

- Split: read for error analysis on 2026-12-22: comparable with the scores already published, but not a fair test of any rule, prompt or model chosen since.
- Independent: **no**, this labeller helped write the gold.
- Rules: v2. Sample: 6 documents, too few for a general claim.

| Measure | Score | Correct | Single documents |
|---|---|---|---|
| Area status (macro average over 15 areas) | 92.2% | | |
| Evidence on the right page | 96.2% | 100/104 | 92% to 100% |
| Limits and cost shares | 44.4% | 24/54 | 0% to 72% |
| Plan fields | 87.5% | 42/48 | 75% to 100% |
| Slot statuses | 90.4% | 244/270 | 76% to 100% |
| Waiting periods | 57.1% | 4/7 | 40% to 100% |
| Exclusions: precision / recall / F1 | 96.2% / 92.6% / 94.3% | | |

- Invented cover (not stated in gold, `covered` in output): 3
- Invented values (not stated in gold, `stated` in output): 6
- Documents: es_asisa_completa_pymes, es_cigna_salud_plena, ie_irishlife_4d_health_5, ie_vhi_company_plan_extra_l2, pt_ageas_medis_light_dental_empresas, pt_novobanco_saude_negocios
