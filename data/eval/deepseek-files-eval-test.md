# `deepseek-files-eval` against gold, test split (6 documents)

Written by `scripts/score.py`. Do not edit by hand.

- Split: read for error analysis on 2026-12-22: comparable with the scores already published, but not a fair test of any rule, prompt or model chosen since.
- Independent: yes, no part in it.
- Rules: v2. Sample: 6 documents, too few for a general claim.

| Measure | Score | Correct | Single documents |
|---|---|---|---|
| Area status (macro average over 15 areas) | 98.9% | | |
| Evidence on the right page | 97.6% | 123/126 | 91% to 100% |
| Limits and cost shares | 68.9% | 31/45 | 50% to 100% |
| Plan fields | 89.6% | 43/48 | 75% to 100% |
| Slot statuses | 98.5% | 266/270 | 96% to 100% |
| Waiting periods | 87.5% | 7/8 | 83% to 100% |
| Exclusions: precision / recall / F1 | 100.0% / 100.0% / 100.0% | | |

- Invented cover (not stated in gold, `covered` in output): 0
- Invented values (not stated in gold, `stated` in output): 1
- Documents: es_asisa_completa_pymes, es_cigna_salud_plena, ie_irishlife_4d_health_5, ie_vhi_company_plan_extra_l2, pt_ageas_medis_light_dental_empresas, pt_novobanco_saude_negocios
