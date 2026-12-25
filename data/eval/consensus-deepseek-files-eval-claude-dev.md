# Figures `deepseek-files-eval` and `claude` agree on, dev split (20 documents)

Written by `scripts/consensus.py`. Do not edit by hand. Rule: `docs/decisions.md`.

- Split: development documents: not a measure of anything new.
- `claude` helped write the reference answers: its own column is not a fair score.

| Document | Figures | First wrong | Second wrong | Agreed | Agreed but wrong |
|---|---|---|---|---|---|
| es_asisa_proxima_pymes | 2 | 0 | 0 | 2 | 0 |
| es_axa_complet_colectivos | 8 | 1 | 0 | 7 | 0 |
| es_axa_premier_colectivos | 3 | 0 | 0 | 3 | 0 |
| es_imq_azul | 3 | 0 | 1 | 2 | 0 |
| es_mgc_as_ideal | 7 | 2 | 0 | 5 | 0 |
| es_sanitas_mas_salud_familias_plus | 8 | 2 | 3 | 4 | 0 |
| ie_irishlife_business_plan_extra | 20 | 10 | 2 | 12 | 2 |
| ie_irishlife_first_cover | 12 | 7 | 0 | 5 | 0 |
| ie_laya_companycare_advanced | 21 | 8 | 2 | 14 | 1 |
| ie_laya_companycare_plus | 17 | 9 | 0 | 8 | 0 |
| ie_laya_companyhealth | 17 | 7 | 0 | 10 | 0 |
| ie_vhi_company_plan | 13 | 3 | 0 | 10 | 0 |
| ie_vhi_enhancedcare_350 | 12 | 0 | 0 | 12 | 0 |
| ie_vhi_publicplus_care | 8 | 3 | 1 | 5 | 0 |
| pt_allianz_saude_empresas | 12 | 2 | 1 | 11 | 1 |
| pt_caravela_medis_pme | 6 | 3 | 0 | 3 | 0 |
| pt_mapfre_saude_empresas | 6 | 1 | 1 | 5 | 0 |
| pt_mapfre_saude_individual | 8 | 1 | 0 | 7 | 0 |
| pt_medis_pme | 6 | 0 | 0 | 6 | 0 |
| pt_tranquilidade_saude_empresas | 12 | 5 | 2 | 7 | 1 |
| **All** | 201 | 64 | 13 | 138 | 5 |

| Pass rule | All documents | Leaving out any one document |
|---|---|---|
| At least 90% of agreed figures are right | yes | yes |
| At most half as many wrong figures as the first model alone | yes | yes |
| At least 60% of figures are agreed | yes | yes |

`gemini-flash-eval` had no part in the reference answers. On the 13 documents it has read,
it gives the same figure for 84 of 92 agreed figures (91%).
Where the two differ, it sides with `deepseek-files-eval` on 8, with `claude` on 38 and with
neither on 3. Documents: es_asisa_proxima_pymes, es_axa_complet_colectivos, es_axa_premier_colectivos, es_imq_azul, es_mgc_as_ideal, es_sanitas_mas_salud_familias_plus, ie_irishlife_business_plan_extra, ie_irishlife_first_cover, ie_laya_companycare_advanced, ie_laya_companycare_plus, ie_laya_companyhealth, ie_vhi_company_plan, ie_vhi_enhancedcare_350.
