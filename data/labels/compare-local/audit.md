# Audit of 39 agreed fields (seed 20261214)
Two samples of up to 20: `filled` (788 fields) and `all` (1413).
Check each against the PDF. Put x (right) or n (wrong) in the brackets.

### es_asisa_completa_pymes :: coverage.inpatient.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### es_asisa_completa_pymes :: coverage.mental_health.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [x]

### es_asisa_proxima_pymes :: insurer = "ASISA, Asistencia Sanitaria Interprovincial de Seguros, S.A.U."
- sample: filled
- agreed: "ASISA, Asistencia Sanitaria Interprovincial de Seguros, S.A.U." | pages [] | 
correct: [x]

### es_axa_complet_colectivos :: coverage.outpatient_specialist.cost_sharing_status = "none"
- sample: filled
- agreed: "none" | pages [1] | "Se trata de una modalidad de seguro sin copagos."
correct: [x]

### es_cigna_salud_plena :: coverage.pharmacy.status = "covered"
- sample: filled
- agreed: "covered" | pages [2] | "Reembolso en pediatría, ginecología, obstetricia y gastos farmacéuticos."
correct: [x]

### es_imq_azul :: coverage.mental_health.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [x]

### es_mgc_as_ideal :: coverage.inpatient.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### es_sanitas_mas_salud_familias_plus :: coverage.overseas_emergency.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### es_sanitas_mas_salud_familias_plus :: product_name = "Sanitas Más Salud Familias Plus"
- sample: all
- agreed: "Sanitas Más Salud Familias Plus" | pages [] | 
correct: [x]

### ie_irishlife_4d_health_5 :: coverage.overseas_emergency.cost_sharing_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### ie_irishlife_business_plan_extra :: coverage.day_case.limits_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### ie_irishlife_business_plan_extra :: coverage.day_case.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Day Case Covered"
correct: [x]

### ie_irishlife_business_plan_extra :: coverage.therapies.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [x]

### ie_laya_companycare_advanced :: coverage.pharmacy.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [x]

### ie_laya_companycare_advanced :: coverage.telemedicine.limits_status = "none"
- sample: filled, all
- agreed: "none" | pages [1] | "Full cover - unlimited consultations"
correct: [x]

### ie_laya_companycare_plus :: coverage.overseas_emergency.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Emergency hospital admission while overseas"
correct: [x]

### ie_laya_companyhealth :: coverage.dental.cost_sharing = [{"kind": "excess", "money": 150.0, "basis": "per_year"}]
- sample: all
- agreed: [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €150"
correct: [x]

### ie_laya_companyhealth :: coverage.dental.status = "covered"
- sample: all
- agreed: "covered" | pages [2] | "Routine dental: Up to €25 per year"
correct: [x]

### ie_laya_companyhealth :: coverage.oncology.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### ie_vhi_company_plan :: coverage.maternity.status = "covered"
- sample: filled
- agreed: "covered" | pages [4] | "In-patient maternity hospital stay (for normal confinement) 100% cover, 3 in-patient days per pregnancy"
correct: [x]

### ie_vhi_company_plan :: coverage.outpatient_specialist.cost_sharing_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [x]

### ie_vhi_company_plan_extra_l2 :: coverage.diagnostics.status = "covered"
- sample: filled
- agreed: "covered" | pages [6] | "Direct pay MRI scan 100% cover 100% cover"
correct: [x]

### ie_vhi_company_plan_extra_l2 :: coverage.outpatient_specialist.cost_sharing = [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}]
- sample: filled
- agreed: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [7] | "Consultant consultation2 75% cover, up to €190 per visit" / "€4,000 per renewal year; €10 excess per renewal year"
correct: [x]

### ie_vhi_company_plan_extra_l2 :: coverage.outpatient_specialist.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [x]

### ie_vhi_company_plan_extra_l2 :: coverage.overseas_emergency.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [x]

### ie_vhi_publicplus_care :: coverage.oncology.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### ie_vhi_publicplus_care :: coverage.overseas_emergency.status = "covered"
- sample: filled
- agreed: "covered" | pages [2] | "Emergency treatment abroad up to €65,000 per calendar year"
correct: [x]

### pt_ageas_medis_light_dental_empresas :: coverage.optical.status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### pt_ageas_medis_light_dental_empresas :: coverage.telemedicine.limits = [{"max_count": 2, "basis": "per_year"}]
- sample: filled
- agreed: [{"max_count": 2, "basis": "per_year"}] | pages [1] | "Consulta médico online – 2 por anuidade."
correct: [x]

### pt_ageas_medis_light_dental_empresas :: coverage.therapies.cost_sharing_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### pt_allianz_saude_empresas :: coverage.pharmacy.waiting_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [x]

### pt_allianz_saude_empresas :: is_group_product = true
- sample: filled
- agreed: true | pages [1] | "Seguro de Saúde para Clientes Empresa."
correct: [x]

### pt_caravela_medis_pme :: coverage.inpatient.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [x]

### pt_mapfre_saude_empresas :: network_model = "mixed"
- sample: filled
- agreed: "mixed" | pages [1] | "indemnização de despesas quando utilizados prestadores não pertencentes à Rede Médis ou prestações convencionadas quando utilizados prestadores da Rede Médis"
correct: [x]

### pt_mapfre_saude_individual :: network_model = "mixed"
- sample: filled
- agreed: "mixed" | pages [1] | "indemnização de despesas quando utilizados prestadores não pertencentes à Rede Médis ou prestações convencionadas quando utilizados prestadores da Rede Médis"
correct: [x]

### pt_novobanco_saude_negocios :: coverage.inpatient.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [x]

### pt_tranquilidade_saude_empresas :: coverage.inpatient.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Hospitalização: 15.000 € ou 165.000 €;"
correct: [x]

### pt_tranquilidade_saude_empresas :: coverage.oncology.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [x]

### pt_tranquilidade_saude_empresas :: coverage.optical.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Ortóteses Oculares: 250 € ou 500 € (reembolso);"
correct: [x]
