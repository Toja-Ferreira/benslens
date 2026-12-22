# `local` against gold, test split (6 documents)

Written by `scripts/score.py`. Do not edit by hand.

| Measure | Score | Correct |
|---|---|---|
| Area status (macro average over 15 areas) | 92.2% | |
| Evidence on the right page | 96.2% | 100/104 |
| Limits and cost shares | 44.4% | 24/54 |
| Plan fields | 87.5% | 42/48 |
| Slot statuses | 90.4% | 244/270 |
| Waiting periods | 57.1% | 4/7 |
| Exclusions: precision / recall / F1 | 96.2% / 92.6% / 94.3% | |

- Invented cover (not stated in gold, `covered` in output): 3
- Invented values (not stated in gold, `stated` in output): 6
- Documents: es_asisa_completa_pymes, es_cigna_salud_plena, ie_irishlife_4d_health_5, ie_vhi_company_plan_extra_l2, pt_ageas_medis_light_dental_empresas, pt_novobanco_saude_negocios
