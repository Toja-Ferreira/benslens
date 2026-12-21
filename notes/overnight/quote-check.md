# The 55 quote-check entries, checked

Each was checked against the text of the PDF (extracted with page markers; two layouts re-read in layout mode). Recommendations only: no decision is filled in.

**Result: keep A 42, keep B 8, needs you 5.**

| # | Document | Field | Verdict | Why | Page |
|---|---|---|---|---|---|
| 1 | es_asisa_completa_pymes | `coverage.mental_health.limits` | keep A (Claude) | One sentence gives 40 sessions for four named conditions and 20 for all the rest; 20 claims less (§8). First-row rule would say 40: low confidence. | 2 |
| 2 | es_asisa_completa_pymes | `coverage.therapies.status` | keep A (Claude) | The list names podiatry and psychotherapy but no physiotherapy or rehabilitation, so no therapies cue. | 1, 2 |
| 3 | es_asisa_completa_pymes | `exclusions.alcohol_drugs` | keep B (Qwen) | 'bajo la influencia de bebidas alcohólicas o estupefacientes' is in the exclusions list. | 1 |
| 4 | es_asisa_completa_pymes | `exclusions.other` | keep A (Claude) | Sex-change and bariatric surgery are in the exclusions list and fit only 'other'. | 1 |
| 5 | es_asisa_proxima_pymes | `coverage.therapies.status` | keep A (Claude) | Only generic 'Técnicas especiales de tratamiento'; no physiotherapy named. | 1 |
| 6 | es_asisa_proxima_pymes | `exclusions.compulsory_insurance` | keep B (Qwen) | Work accidents and compulsory motor insurance are listed as not insured. | 1 |
| 7 | es_asisa_proxima_pymes | `exclusions.other` | keep A (Claude) | Non-contracted providers are listed as not insured. | 1 |
| 8 | es_axa_complet_colectivos | `is_group_product` | keep A (Claude) | No group cue in the text; 'Empresa:' is the insurer's field label. | 1 |
| 9 | es_axa_premier_colectivos | `coverage.oncology.status` | keep A (Claude) | Chemotherapy and radiotherapy are listed as not insured. | 1 |
| 10 | es_axa_premier_colectivos | `exclusions.other` | keep A (Claude) | Dialysis is listed as not insured and fits only 'other'. | 1 |
| 11 | es_cigna_salud_plena | `coverage.telemedicine.status` | needs you | 'orientación médica telefónica 24 h.': is phone medical advice telemedicine? Needs a rule. | 2 |
| 12 | es_cigna_salud_plena | `network_model` | keep A (Claude) | Network, 'con excepción de' reimbursement for paediatrics, gynaecology, obstetrics and pharmacy. | 1, 2 |
| 13 | es_imq_azul | `coverage.mental_health.limits` | keep B (Qwen) | Psychotherapy (20 sessions) comes before psychiatric admission (50 days) and claims less. A's 50 is also a count of days. | 2 |
| 14 | es_imq_azul | `exclusions.other` | keep A (Claude) | Abortion, newborn care and transplants are listed exclusions. | 1 |
| 15 | es_mgc_as_ideal | `coverage.mental_health.limits` | keep A (Claude) | 'Hospitalización psiquiátrica: 90 días naturales al año' is a limit on treatment; B missed it. | 2 |
| 16 | es_mgc_as_ideal | `exclusions.experimental` | keep A (Claude) | Hyperbaric chamber is not an 'unproven or experimental' exclusion. | 1 |
| 17 | es_sanitas_mas_salud_familias_plus | `coverage.maternity.status` | keep B (Qwen) | '8 meses: Parto o cesárea' shows delivery is covered, with a 240-day wait. | 2 |
| 18 | es_sanitas_mas_salud_familias_plus | `coverage.mental_health.status` | keep B (Qwen) | 'Psicología: máx. 4 consultas/mes y límite de 20 sesiones' shows cover. Hand edit: B records '4 per visit' for a per-month cap. | 2 |
| 19 | ie_irishlife_business_plan_extra | `coverage.diagnostics.cost_sharing_status` | keep A (Claude) | 'Out-patient Benefits not subject to excess' heads the section with the MRI row. | 2, 3 |
| 20 | ie_irishlife_first_cover | `coverage.diagnostics.cost_sharing` | keep A (Claude) | Pathology sits under 'not subject to excess', so the €200 excess does not apply. | 2 |
| 21 | ie_irishlife_first_cover | `coverage.diagnostics.limits` | keep A (Claude) | The €1000 maximum belongs to the 'subject to excess' section. | 2 |
| 22 | ie_irishlife_first_cover | `coverage.emergency.status` | keep A (Claude) | 'Nurse on call' is not emergency care. | 2 |
| 23 | ie_irishlife_first_cover | `coverage.outpatient_gp.status` | keep A (Claude) | 'Nurse on call' and 'Digital Doctor' are not a GP benefit. | 2 |
| 24 | ie_laya_companycare_advanced | `coverage.diagnostics.cost_sharing_status` | keep A (Claude) | MRI, CT and PET are 'Full cover'. | 2 |
| 25 | ie_laya_companycare_advanced | `coverage.pharmacy.cost_sharing` | needs you | Prescriptions say '€80 per month' (A wrote per_year) and pharmacist visits add 25% member share. Neither label is right. | 2 |
| 26 | ie_laya_companycare_advanced | `insurer` | needs you | Header says 'AXA Insurance dac'; A adds '(laya healthcare)' from the trading-as line. Pick one convention. | 1 |
| 27 | ie_laya_companycare_plus | `coverage.pharmacy.status` | keep A (Claude) | A pharmacist visit is not a prescription benefit (§3 cue). Check it against the Advanced plan. | 2 |
| 28 | ie_laya_companyhealth | `coverage.day_case.limits` | keep A (Claude) | '€255 shortfall per day' is what the member pays, not a limit. | 1 |
| 29 | ie_laya_companyhealth | `coverage.pharmacy.status` | keep A (Claude) | Same as Laya Plus: pharmacist visits are not prescriptions. | 2 |
| 30 | ie_vhi_company_plan | `coverage.emergency.status` | keep A (Claude) | 'Emergency treatment abroad' belongs to overseas_emergency. | 5 |
| 31 | ie_vhi_company_plan | `coverage.telemedicine.limits` | keep A (Claude) | '12 combined visits' covers online physio, dietitian and speech therapy. | 7 |
| 32 | ie_vhi_company_plan | `coverage.therapies.limits` | keep A (Claude) | Same row; physiotherapy is named in the combined limit. | 7 |
| 33 | ie_vhi_enhancedcare_350 | `insurer` | keep A (Claude) | Ungraded-style spelling: 'Vhi Healthcare' is the legal name printed in the footer. | 1 |
| 34 | pt_ageas_medis_light_dental_empresas | `coverage.inpatient.status` | keep A (Claude) | 'Subsídio diário de hospitalização' is a daily allowance, a side benefit. | 1 |
| 35 | pt_ageas_medis_light_dental_empresas | `exclusions.cosmetic` | keep A (Claude) | Congenital malformations are not cosmetic surgery. | 1 |
| 36 | pt_ageas_medis_light_dental_empresas | `exclusions.other` | keep A (Claude) | Congenital conditions and treatment by relatives fit only 'other'. | 1 |
| 37 | pt_ageas_medis_light_dental_empresas | `plan_name` | keep A (Claude) | Médis Light and Médis Dental are products, not tiers. plan_name is not graded. | 1 |
| 38 | pt_allianz_saude_empresas | `coverage.oncology.waiting_period_days` | keep A (Claude) | The 90-day wait names outpatient, daily allowance and admissions, not oncology. | 2 |
| 39 | pt_allianz_saude_empresas | `coverage.oncology.waiting_status` | keep A (Claude) | Same as above. | 2 |
| 40 | pt_mapfre_saude_empresas | `coverage.dental.status` | keep A (Claude) | The labelled tier (Opção A) has no optional dental; the €250 belongs to Opção B. | 1 |
| 41 | pt_mapfre_saude_empresas | `coverage.outpatient_gp.status` | keep B (Qwen) | Opção A has 'Ambulatório (Consultas, ...)'. Claude gave GP cover for the same wording in two other Médis documents. | 1 |
| 42 | pt_mapfre_saude_individual | `coverage.maternity.status` | keep A (Claude) | Opção 1 has outpatient only as an add-on, so Opção 2 is the labelled tier (§1). B labelled the wrong tier. | 1 |
| 43 | pt_mapfre_saude_individual | `coverage.oncology.status` | keep A (Claude) | Same: Opção 2 is the labelled tier. | 1 |
| 44 | pt_medis_pme | `coverage.dental.status` | keep A (Claude) | Two-column layout: the €250 optional dental follows Opção B, not Opção A. | 1 |
| 45 | pt_novobanco_saude_negocios | `coverage.diagnostics.status` | keep A (Claude) | First tier with outpatient is Fórmula S+, which has Ambulatório €1.000. | 1 |
| 46 | pt_novobanco_saude_negocios | `coverage.maternity.status` | keep A (Claude) | Fórmula S+ has 'Sublimite Parto (1.500 €)'. | 1 |
| 47 | pt_novobanco_saude_negocios | `coverage.mental_health.status` | keep A (Claude) | Only chronic psychiatric illness is excluded, not the whole area. | 1 |
| 48 | pt_novobanco_saude_negocios | `coverage.outpatient_gp.limits` | keep A (Claude) | Fórmula S+ 'Ambulatório (Limite 1.000 €)'. | 1 |
| 49 | pt_novobanco_saude_negocios | `coverage.outpatient_gp.waiting_period_days` | keep A (Claude) | 'Dois meses para a garantia de: Ambulatório'. | 2 |
| 50 | pt_novobanco_saude_negocios | `coverage.outpatient_gp.waiting_status` | keep A (Claude) | Same waiting clause. | 2 |
| 51 | pt_novobanco_saude_negocios | `coverage.outpatient_specialist.status` | keep A (Claude) | Fórmula S+ 'Ambulatório (Limite 1.000 €)' covers consultations. | 1 |
| 52 | pt_tranquilidade_saude_empresas | `coverage.oncology.waiting_period_days` | keep B (Qwen) | '90 dias para Hospitalização e Onco-Risco' names the oncology programme. | 2 |
| 53 | pt_tranquilidade_saude_empresas | `coverage.oncology.waiting_status` | keep B (Qwen) | Same clause. | 2 |
| 54 | pt_tranquilidade_saude_empresas | `coverage.optical.waiting_period_days` | needs you | 60 days is for 'Próteses e Ortóteses'; optical cover is listed separately as 'Ortóteses Oculares'. Is that tied? | 1, 2 |
| 55 | pt_tranquilidade_saude_empresas | `coverage.optical.waiting_status` | needs you | Same question. | 1, 2 |

## Errors this turned up in Claude's labels

- `ie_laya_companycare_advanced` `pharmacy`: basis `per_year` for 'Up to €80 per month', and the pharmacist-visit member share is missing.
- `pt_mapfre_saude_empresas` `outpatient_gp`: `not_stated`, while the same 'Ambulatório (Consultas, ...)' wording is `covered` in two other Médis documents.
- `es_sanitas_mas_salud_familias_plus`: maternity and mental health missed; both appear on page 2.
- `es_imq_azul` and `es_asisa_completa_pymes` `mental_health.limits`: the first-row rule and the less-cover rule pull different ways when one area has several limits. Worth one line in LABELLING.md §5.
