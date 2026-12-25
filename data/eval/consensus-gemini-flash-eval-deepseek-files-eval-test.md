# Figures `gemini-flash-eval` and `deepseek-files-eval` agree on, test split (6 documents)

Written by `scripts/consensus.py`. Do not edit by hand. Rule: `docs/decisions.md`.

- Split: read for error analysis on 2026-12-22: comparable with the scores already published, but not a fair test of any rule, prompt or model chosen since.

| Document | Figures | First wrong | Second wrong | Agreed | Agreed but wrong |
|---|---|---|---|---|---|
| es_asisa_completa_pymes | 2 | 1 | 1 | 1 | 0 |
| es_cigna_salud_plena | 2 | 0 | 0 | 2 | 0 |
| ie_irishlife_4d_health_5 | 18 | 3 | 4 | 13 | 1 |
| ie_vhi_company_plan_extra_l2 | 18 | 1 | 8 | 11 | 1 |
| pt_ageas_medis_light_dental_empresas | 1 | 0 | 0 | 1 | 0 |
| pt_novobanco_saude_negocios | 12 | 0 | 2 | 10 | 0 |
| **All** | 53 | 5 | 15 | 38 | 2 |

| Pass rule | All documents | Leaving out any one document |
|---|---|---|
| At least 90% of agreed figures are right | yes | yes |
| At most half as many wrong figures as the first model alone | yes | yes |
| At least 60% of figures are agreed | yes | yes |
