# `gemini-flash-eval` misses against gold, test split (6 documents)

Written by `scripts/errors.py`. Do not edit by hand.

| Cause | Misses |
|---|---|
| wrong row | 3 |
| wrong period | 2 |
| wrong amount | 0 |
| missed | 5 |
| invented | 3 |
| other | 4 |
| total | 17 |

| Document | Field | Reference | Output | Cause |
|---|---|---|---|---|
| es_asisa_completa_pymes | `coverage.dental.status` | optional_addon | covered | other |
| es_asisa_completa_pymes | `coverage.mental_health.limits` | basis=per_year max_count=20 | basis=per_year max_count=50 | wrong row |
| es_asisa_completa_pymes | `insurer` | ASISA, Asistencia Sanitaria Interprovincial de Seguros, S.A.U. | ASISA | other |
| es_cigna_salud_plena | `coverage.telemedicine.status` | not_stated | covered | invented |
| ie_irishlife_4d_health_5 | `coverage.diagnostics.cost_sharing_status` | none | not_stated | missed |
| ie_irishlife_4d_health_5 | `coverage.maternity.limits` | basis=per_event max_count=3 | basis=unspecified money=4000.0 | wrong row |
| ie_irishlife_4d_health_5 | `coverage.optical.cost_sharing` | basis=unspecified kind=coinsurance member_pct=50.0; basis=unspecified kind=excess money=10.0 | basis=per_year kind=coinsurance member_pct=50.0; basis=unspecified kind=excess money=10.0 | wrong period |
| ie_irishlife_4d_health_5 | `coverage.pharmacy.limits` | basis=per_visit money=20.0; basis=unspecified max_count=5 | basis=per_claim money=20.0; basis=unspecified max_count=5 | wrong period |
| ie_irishlife_4d_health_5 | `network_model` | network | not_stated | other |
| ie_vhi_company_plan_extra_l2 | `coverage.day_case.limits_status` | none | not_stated | missed |
| ie_vhi_company_plan_extra_l2 | `coverage.diagnostics.limits_status` | none | not_stated | missed |
| ie_vhi_company_plan_extra_l2 | `coverage.inpatient.limits_status` | none | not_stated | missed |
| ie_vhi_company_plan_extra_l2 | `coverage.oncology.limits_status` | none | not_stated | missed |
| ie_vhi_company_plan_extra_l2 | `coverage.optical.limits` | basis=per_year money=30.0 | basis=per_year money=150.0 | wrong row |
| ie_vhi_company_plan_extra_l2 | `network_model` | mixed | not_stated | other |
| pt_ageas_medis_light_dental_empresas | `coverage.inpatient.status` | not_stated | covered | invented |
| pt_novobanco_saude_negocios | `coverage.mental_health.status` | not_stated | excluded | invented |
