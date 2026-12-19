# Audit candidates (39 agreed fields)

**These are the script's own samples, not new picks.** `compare.py` draws the audit with a fixed seed (20261214): 20 from the 788 agreed fields that are filled (`filled`) and 20 from all 1413 agreed fields (`all`); one field is in both. Re-picking by hand would break §10's reproducibility (re-running `compare.py` would silently change the sample), so I enriched the existing picks instead. `audit.md` is untouched: you mark it.

- `filled` sample: 20 fields. `all` sample: 20 fields. In both: 1.
- How to check one: open the PDF at the page, find the quote, and decide whether the **value** is right (not only the quote). For `not_stated` fields, search the PDF for the area's cue words (LABELLING.md §3) and confirm nothing states a value or the slot says `none`.
- A slot status (`limits_status = "stated"`) is right only if a value exists; the matching value entry is a separate field.

## Sample 1: filled and agreed (20)

| # | document | field | agreed value | pages | evidence or where to look |
|---|---|---|---|---|---|
| 1 | `es_asisa_proxima_pymes` | insurer | "ASISA, Asistencia Sanitaria Interprovincial de Seguros, S.A | – | header field: page 1. |
| 2 | `es_axa_complet_colectivos` | coverage.outpatient_specialist.cost_sharing_status | "none" | [1] | "Se trata de una modalidad de seguro sin copagos." |
| 3 | `es_cigna_salud_plena` | coverage.pharmacy.status | "covered" | [2] | "Reembolso en pediatría, ginecología, obstetricia y gastos farmacéuticos." |
| 4 | `ie_irishlife_business_plan_extra` | coverage.day_case.status | "covered" | [1] | "Day Case Covered" |
| 5 | `ie_laya_companycare_advanced` | coverage.telemedicine.limits_status | "none" | [1] | "Full cover - unlimited consultations" |
| 6 | `ie_laya_companycare_plus` | coverage.overseas_emergency.status | "covered" | [1] | "Emergency hospital admission while overseas" |
| 7 | `ie_vhi_company_plan` | coverage.maternity.status | "covered" | [4] | "In-patient maternity hospital stay (for normal confinement) 100% cover, 3 in-patient days per pregnancy" |
| 8 | `ie_vhi_company_plan` | coverage.outpatient_specialist.cost_sharing_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [4, 6, 7]. |
| 9 | `ie_vhi_company_plan_extra_l2` | coverage.diagnostics.status | "covered" | [6] | "Direct pay MRI scan 100% cover 100% cover" |
| 10 | `ie_vhi_company_plan_extra_l2` | coverage.outpatient_specialist.cost_sharing | [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_v | [7] | "Consultant consultation2 75% cover, up to €190 per visit" / "€4,000 per renewal year; €10 excess per renewal year" |
| 11 | `ie_vhi_company_plan_extra_l2` | coverage.overseas_emergency.limits_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [5, 6, 8]. |
| 12 | `ie_vhi_publicplus_care` | coverage.overseas_emergency.status | "covered" | [2] | "Emergency treatment abroad up to €65,000 per calendar year" |
| 13 | `pt_ageas_medis_light_dental_empresas` | coverage.telemedicine.limits | [{"max_count": 2, "basis": "per_year"}] | [1] | "Consulta médico online – 2 por anuidade." |
| 14 | `pt_allianz_saude_empresas` | coverage.pharmacy.waiting_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 15 | `pt_allianz_saude_empresas` | is_group_product | true | [1] | "Seguro de Saúde para Clientes Empresa." |
| 16 | `pt_mapfre_saude_empresas` | network_model | "mixed" | [1] | "indemnização de despesas quando utilizados prestadores não pertencentes à Rede Médis ou prestações convencionadas quando utilizados prestadores da Rede Médis" |
| 17 | `pt_mapfre_saude_individual` | network_model | "mixed" | [1] | "indemnização de despesas quando utilizados prestadores não pertencentes à Rede Médis ou prestações convencionadas quando utilizados prestadores da Rede Médis" |
| 18 | `pt_novobanco_saude_negocios` | coverage.inpatient.limits_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 19 | `pt_tranquilidade_saude_empresas` | coverage.inpatient.status | "covered" | [1] | "Hospitalização: 15.000 € ou 165.000 €;" |
| 20 | `pt_tranquilidade_saude_empresas` | coverage.optical.status | "covered" | [1] | "Ortóteses Oculares: 250 € ou 500 € (reembolso);" |

## Sample 2: any agreed field (20)

| # | document | field | agreed value | pages | evidence or where to look |
|---|---|---|---|---|---|
| 1 | `es_asisa_completa_pymes` | coverage.inpatient.waiting_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 2 | `es_asisa_completa_pymes` | coverage.mental_health.limits_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 3 | `es_imq_azul` | coverage.mental_health.limits_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 4 | `es_mgc_as_ideal` | coverage.inpatient.waiting_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 5 | `es_sanitas_mas_salud_familias_plus` | coverage.overseas_emergency.waiting_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 6 | `es_sanitas_mas_salud_familias_plus` | product_name | "Sanitas Más Salud Familias Plus" | – | header field: page 1. |
| 7 | `ie_irishlife_4d_health_5` | coverage.overseas_emergency.cost_sharing_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 8 | `ie_irishlife_business_plan_extra` | coverage.day_case.limits_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1]. |
| 9 | `ie_irishlife_business_plan_extra` | coverage.therapies.cost_sharing_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [3]. |
| 10 | `ie_laya_companycare_advanced` | coverage.pharmacy.cost_sharing_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [2]. |
| 11 | `ie_laya_companycare_advanced` | coverage.telemedicine.limits_status | "none" | [1] | "Full cover - unlimited consultations" |
| 12 | `ie_laya_companyhealth` | coverage.dental.cost_sharing | [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | [2] | "Annual out-patient excess: €150" |
| 13 | `ie_laya_companyhealth` | coverage.dental.status | "covered" | [2] | "Routine dental: Up to €25 per year" |
| 14 | `ie_laya_companyhealth` | coverage.oncology.waiting_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1]. |
| 15 | `ie_vhi_company_plan_extra_l2` | coverage.outpatient_specialist.cost_sharing_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [4, 5, 7, 9]. |
| 16 | `ie_vhi_publicplus_care` | coverage.oncology.waiting_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2, 3]. |
| 17 | `pt_ageas_medis_light_dental_empresas` | coverage.optical.status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: none. |
| 18 | `pt_ageas_medis_light_dental_empresas` | coverage.therapies.cost_sharing_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1]. |
| 19 | `pt_caravela_medis_pme` | coverage.inpatient.waiting_status | "not_stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |
| 20 | `pt_tranquilidade_saude_empresas` | coverage.oncology.limits_status | "stated" | – | no evidence given (the label says nothing here). Pages where the area's cue words appear: [1, 2]. |

## Notes
- 17 of the 20 `all` fields are `not_stated` or empty with no evidence. They are cheap to be right about and hard to check (you must look for an absence). That is how the script's sample behaves; it is not a bug.
- Two ungraded fields (`tier_count`, `plan_name`) are excluded by the script.
