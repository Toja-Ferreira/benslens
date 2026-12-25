# Figures `deepseek-files-eval` and `claude` agree on, test split (6 documents)

Written by `scripts/consensus.py`. Do not edit by hand. Rule: `docs/decisions.md`.

- Split: read for error analysis on 2026-12-22: comparable with the scores already published, but not a fair test of any rule, prompt or model chosen since.
- `claude` helped write the reference answers: its own column is not a fair score.

| Document | Figures | First wrong | Second wrong | Agreed | Agreed but wrong |
|---|---|---|---|---|---|
| es_asisa_completa_pymes | 2 | 1 | 0 | 1 | 0 |
| es_cigna_salud_plena | 2 | 0 | 0 | 2 | 0 |
| ie_irishlife_4d_health_5 | 18 | 4 | 3 | 12 | 0 |
| ie_vhi_company_plan_extra_l2 | 18 | 8 | 5 | 14 | 4 |
| pt_ageas_medis_light_dental_empresas | 1 | 0 | 0 | 1 | 0 |
| pt_novobanco_saude_negocios | 12 | 2 | 0 | 10 | 0 |
| **All** | 53 | 15 | 8 | 40 | 4 |

| Pass rule | All documents | Leaving out any one document |
|---|---|---|
| At least 90% of agreed figures are right | yes | fails without es_asisa_completa_pymes, es_cigna_salud_plena, ie_irishlife_4d_health_5, pt_ageas_medis_light_dental_empresas, pt_novobanco_saude_negocios |
| At most half as many wrong figures as the first model alone | yes | yes |
| At least 60% of figures are agreed | yes | yes |

`gemini-flash-eval` had no part in the reference answers. On the 6 documents it has read,
it gives the same figure for 34 of 40 agreed figures (85%).
Where the two differ, it sides with `deepseek-files-eval` on 4, with `claude` on 7 and with
neither on 2. Documents: es_asisa_completa_pymes, es_cigna_salud_plena, ie_irishlife_4d_health_5, ie_vhi_company_plan_extra_l2, pt_ageas_medis_light_dental_empresas, pt_novobanco_saude_negocios.
