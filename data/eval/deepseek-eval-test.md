# `deepseek-eval` against gold, test split (6 documents)

Written by `scripts/score.py`. Do not edit by hand.

- Split: read for error analysis on 2026-12-22: comparable with the scores already published, but not a fair test of any rule, prompt or model chosen since.
- Independent: yes, no part in it.
- Rules: v2. Sample: 6 documents, too few for a general claim.

| Measure | Score | Correct | Single documents |
|---|---|---|---|
| Area status (macro average over 15 areas) | 96.7% | | |
| Evidence on the right page | 97.6% | 122/125 | 92% to 100% |
| Limits and cost shares | 66.7% | 30/45 | 33% to 100% |
| Plan fields | 91.7% | 44/48 | 75% to 100% |
| Slot statuses | 97.4% | 263/270 | 93% to 100% |
| Waiting periods | 75.0% | 6/8 | 67% to 100% |
| Exclusions: precision / recall / F1 | 100.0% / 100.0% / 100.0% | | |

- Invented cover (not stated in gold, `covered` in output): 1
- Invented values (not stated in gold, `stated` in output): 2
- Documents: es_asisa_completa_pymes, es_cigna_salud_plena, ie_irishlife_4d_health_5, ie_vhi_company_plan_extra_l2, pt_ageas_medis_light_dental_empresas, pt_novobanco_saude_negocios
