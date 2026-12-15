# Audit of 35 agreed fields (seed 20261214)
Two samples of up to 20: `filled` (74 fields) and `all` (123).
Check each against the PDF. Put x (right) or n (wrong) in the brackets.

### ie_irishlife_business_plan_extra :: coverage.day_case.cost_sharing_status = "stated"
- sample: filled, all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.dental.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.diagnostics.status = "covered"
- sample: filled
- agreed: "covered" | pages [3] | "MRI Scan: approved centre Covered"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.emergency.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.inpatient.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Inpatient Consultant fees and Inpatient Scans are fully covered"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.maternity.cost_sharing = [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}]
- sample: filled, all
- agreed: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [3] | "Pre/Post natal medical expenses 50% up to €250"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.maternity.cost_sharing_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.mental_health.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.oncology.status = "covered"
- sample: filled, all
- agreed: "covered" | pages [2] | "Genetic Testing for Cancer Treatment Options - Foundation One CDx Covered"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.optical.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_gp.status = "covered"
- sample: all
- agreed: "covered" | pages [3] | "GP Visits 50% up to €30 x 25 visits"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_gp.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_specialist.status = "covered"
- sample: filled, all
- agreed: "covered" | pages [3] | "Consultant fees 50% up to €70 per visit"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.overseas_emergency.cost_sharing_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.pharmacy.limits = [{"money": 25.0, "basis": "per_year"}]
- sample: filled
- agreed: [{"money": 25.0, "basis": "per_year"}] | pages [3] | "Prescriptions 50% up to €25 per annum"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.pharmacy.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.therapies.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.therapies.status = "covered"
- sample: all
- agreed: "covered" | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.therapies.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: territorial_scope = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.diagnostics.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.inpatient.limits = [{"money": 20000.0, "basis": "unspecified"}]
- sample: filled
- agreed: [{"money": 20000.0, "basis": "unspecified"}] | pages [1] | "Hospitalização (internamento hospitalar) - € 20.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.maternity.cost_sharing_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.mental_health.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.mental_health.status = "covered"
- sample: filled, all
- agreed: "covered" | pages [1] | "Saúde Mental"
correct: [ ]

### pt_medis_pme :: coverage.outpatient_gp.limits = [{"money": 1000.0, "basis": "unspecified"}]
- sample: all
- agreed: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.outpatient_gp.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.outpatient_specialist.limits = [{"money": 1000.0, "basis": "unspecified"}]
- sample: all
- agreed: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.outpatient_specialist.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.therapies.status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: exclusions.pre_existing = true
- sample: filled
- agreed: true | pages [2] | "Doenças que tenha antes de fazer o seguro de saúde;"
correct: [ ]

### pt_medis_pme :: general_waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: insurer = "Médis - Companhia Portuguesa de Seguros de Saúde, S.A."
- sample: filled
- agreed: "Médis - Companhia Portuguesa de Seguros de Saúde, S.A." | pages [] | 
correct: [ ]

### pt_medis_pme :: network_model = "mixed"
- sample: filled
- agreed: "mixed" | pages [1] | "indemnização de despesas quando utilizados prestadores não pertencentes à Rede Médis ou prestações convencionadas quando utilizados prestadores da Rede Médis"
correct: [ ]

### pt_medis_pme :: overall_limit_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]
