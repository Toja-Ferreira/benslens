# Audit of 37 agreed fields (seed 20261214)
Two samples of up to 20: `filled` (69 fields) and `all` (117).
Check each against the PDF. Put x (right) or n (wrong) in the brackets.

### ie_irishlife_business_plan_extra :: coverage.day_case.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.dental.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.emergency.cost_sharing = [{"kind": "excess", "money": 10.0, "basis": "unspecified"}]
- sample: filled
- agreed: [{"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Individual Day-to-day excess €10"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.emergency.limits = [{"money": 66.0, "basis": "per_visit"}, {"max_count": 2, "basis": "unspecified"}]
- sample: filled
- agreed: [{"money": 66.0, "basis": "per_visit"}, {"max_count": 2, "basis": "unspecified"}] | pages [3] | "Public A&E Cover €66 x 2 visits" / "Public A&E Cover €66 x 2 visits"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.inpatient.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.maternity.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.maternity.status = "covered"
- sample: all
- agreed: "covered" | pages [1] | "Public hospital cover for maternity 3 nights accommodation"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.mental_health.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.oncology.status = "covered"
- sample: all
- agreed: "covered" | pages [2] | "Genetic Testing for Cancer Treatment Options - Foundation One CDx Covered"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.optical.limits = [{"money": 25.0, "basis": "per_visit"}, {"max_count": 1, "basis": "unspecified"}]
- sample: all
- agreed: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 1, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.optical.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_gp.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_specialist.limits = [{"money": 70.0, "basis": "per_visit"}]
- sample: all
- agreed: [{"money": 70.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 50% up to €70 per visit"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_specialist.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.overseas_emergency.limits_status = "stated"
- sample: filled, all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.overseas_emergency.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.pharmacy.limits = [{"money": 25.0, "basis": "per_year"}]
- sample: filled
- agreed: [{"money": 25.0, "basis": "per_year"}] | pages [3] | "Prescriptions 50% up to €25 per annum"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.telemedicine.limits_status = "none"
- sample: all
- agreed: "none" | pages [2] | "Digital Doctor Unlimited."
correct: [ ]

### ie_irishlife_business_plan_extra :: overall_limit_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: product_name = "Business Plan Extra"
- sample: filled, all
- agreed: "Business Plan Extra" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.diagnostics.limits = [{"money": 1000.0, "basis": "unspecified"}]
- sample: all
- agreed: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.diagnostics.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.inpatient.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.maternity.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Parto (incluído no capital de hospitalização);"
correct: [ ]

### pt_medis_pme :: coverage.mental_health.limits = [{"max_count": 20, "basis": "unspecified"}]
- sample: all
- agreed: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;" / "Psicologia e Psicoterapia – 20 sessões;"
correct: [ ]

### pt_medis_pme :: coverage.mental_health.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.mental_health.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Saúde Mental"
correct: [ ]

### pt_medis_pme :: coverage.outpatient_gp.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.outpatient_gp.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.outpatient_specialist.limits = [{"money": 1000.0, "basis": "unspecified"}]
- sample: filled
- agreed: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
correct: [ ]

### pt_medis_pme :: coverage.outpatient_specialist.limits_status = "stated"
- sample: filled, all
- agreed: "stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: coverage.telemedicine.status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: exclusions.compulsory_insurance = true
- sample: filled
- agreed: true | pages [2] | "Acidentes ou doenças que estejam abrangidas por seguros obrigatórios (acidentes de trabalho e de viação);"
correct: [ ]

### pt_medis_pme :: exclusions.hazardous_sports = true
- sample: filled
- agreed: true | pages [2] | "Acidentes com a prática profissional de desportos e participação como amador;"
correct: [ ]

### pt_medis_pme :: exclusions.pre_existing = true
- sample: filled
- agreed: true | pages [2] | "Doenças que tenha antes de fazer o seguro de saúde;"
correct: [ ]

### pt_medis_pme :: general_waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### pt_medis_pme :: territorial_scope = "national"
- sample: all
- agreed: "national" | pages [2] | "Portugal Continental e Ilhas."
correct: [ ]
