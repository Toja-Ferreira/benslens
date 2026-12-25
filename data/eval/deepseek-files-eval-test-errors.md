# `deepseek-files-eval` misses against gold, test split (6 documents)

Written by `scripts/errors.py`. Do not edit by hand.

| Cause | Misses |
|---|---|
| wrong row | 3 |
| wrong period | 3 |
| wrong amount | 0 |
| missed | 1 |
| invented | 10 |
| other | 8 |
| total | 25 |

| Document | Field | Reference | Output | Cause |
|---|---|---|---|---|
| es_asisa_completa_pymes | `coverage.dental.status` | optional_addon | covered | other |
| es_asisa_completa_pymes | `coverage.mental_health.limits` | basis=per_year max_count=20 | basis=per_year max_count=20; basis=per_year max_count=40 | invented |
| es_asisa_completa_pymes | `insurer` | ASISA, Asistencia Sanitaria Interprovincial de Seguros, S.A.U. | ASISA | other |
| es_asisa_completa_pymes | `network_model` | network | mixed | other |
| es_cigna_salud_plena | `territorial_scope` | national | worldwide | other |
| ie_irishlife_4d_health_5 | `coverage.dental.cost_sharing` | basis=unspecified kind=excess money=1.0 | basis=per_visit kind=coinsurance member_pct=50.0; basis=unspecified kind=excess money=10.0 | wrong row |
| ie_irishlife_4d_health_5 | `coverage.dental.limits` | basis=unspecified money=250.0 | basis=per_year money=50.0 | wrong row |
| ie_irishlife_4d_health_5 | `coverage.diagnostics.cost_sharing_status` | none | not_stated | missed |
| ie_irishlife_4d_health_5 | `coverage.overseas_emergency.limits` | basis=unspecified money=100000.0 | basis=per_event money=100000.0 | wrong period |
| ie_irishlife_4d_health_5 | `coverage.pharmacy.limits` | basis=per_visit money=20.0; basis=unspecified max_count=5 | basis=per_claim money=20.0; basis=unspecified max_count=5 | wrong period |
| ie_irishlife_4d_health_5 | `network_model` | network | mixed | other |
| ie_vhi_company_plan_extra_l2 | `coverage.dental.limits` | basis=per_visit money=40.0; basis=per_year max_count=12 | basis=per_visit money=40.0; basis=per_year max_count=12; basis=per_year money=4000.0 | invented |
| ie_vhi_company_plan_extra_l2 | `coverage.diagnostics.cost_sharing` | (empty) | basis=per_year kind=excess money=10.0 | invented |
| ie_vhi_company_plan_extra_l2 | `coverage.diagnostics.cost_sharing_status` | none | stated | other |
| ie_vhi_company_plan_extra_l2 | `coverage.emergency.limits` | basis=per_visit money=75.0; basis=per_year max_count=2 | basis=per_visit money=75.0; basis=per_year max_count=2; basis=per_year money=4000.0 | invented |
| ie_vhi_company_plan_extra_l2 | `coverage.inpatient.cost_sharing` | (empty) | basis=per_day kind=excess money=50.0 | invented |
| ie_vhi_company_plan_extra_l2 | `coverage.inpatient.cost_sharing_status` | none | stated | other |
| ie_vhi_company_plan_extra_l2 | `coverage.optical.cost_sharing` | basis=per_year kind=excess money=10.0; basis=unspecified kind=coinsurance member_pct=25.0 | basis=per_year kind=coinsurance member_pct=25.0 | wrong period |
| ie_vhi_company_plan_extra_l2 | `coverage.optical.limits` | basis=per_year money=30.0 | basis=per_year money=150.0 | wrong row |
| ie_vhi_company_plan_extra_l2 | `coverage.outpatient_gp.limits` | basis=per_visit money=60.0 | basis=per_visit money=60.0; basis=per_year money=4000.0 | invented |
| ie_vhi_company_plan_extra_l2 | `coverage.therapies.limits` | basis=per_visit money=40.0; basis=per_year max_count=12 | basis=per_visit money=40.0; basis=per_year max_count=12; basis=per_year money=4000.0 | invented |
| ie_vhi_company_plan_extra_l2 | `territorial_scope` | not_stated | worldwide | other |
| pt_novobanco_saude_negocios | `coverage.dental.limits` | basis=per_year money=50.0 | basis=per_year money=100.0; basis=per_year money=50.0; basis=per_year money=75.0 | invented |
| pt_novobanco_saude_negocios | `coverage.maternity.waiting_period_days` | (empty) | 90 | invented |
| pt_novobanco_saude_negocios | `coverage.maternity.waiting_status` | not_stated | stated | invented |
