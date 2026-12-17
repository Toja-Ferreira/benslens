# Audit of 34 agreed fields (seed 20261214)
Two samples of up to 20: `filled` (56 fields) and `all` (79).
Check each against the PDF. Put x (right) or n (wrong) in the brackets.

### ie_irishlife_business_plan_extra :: coverage.day_case.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.day_case.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Day Case Covered"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.dental.cost_sharing_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.diagnostics.cost_sharing_status = "none"
- sample: filled
- agreed: "none" | pages [2] | "Out-patient Benefits not subject to excess"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.emergency.cost_sharing = [{"kind": "excess", "money": 10.0, "basis": "unspecified"}]
- sample: filled
- agreed: [{"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Individual Day-to-day excess €10"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.emergency.cost_sharing_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.inpatient.cost_sharing_status = "stated"
- sample: filled, all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.inpatient.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.maternity.status = "covered"
- sample: filled, all
- agreed: "covered" | pages [1] | "Public hospital cover for maternity 3 nights accommodation"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.mental_health.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.oncology.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.optical.cost_sharing = [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}]
- sample: filled, all
- agreed: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Individual Day-to-day excess €10"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.optical.limits = [{"money": 25.0, "basis": "per_visit"}, {"max_count": 1, "basis": "unspecified"}]
- sample: filled
- agreed: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 1, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.optical.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_gp.limits = [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}]
- sample: filled
- agreed: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "GP Visits 50% up to €30 x 25 visits"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_gp.limits_status = "stated"
- sample: filled, all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_gp.status = "covered"
- sample: all
- agreed: "covered" | pages [3] | "GP Visits 50% up to €30 x 25 visits"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_specialist.cost_sharing = [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}]
- sample: filled
- agreed: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Consultant fees 50% up to €70 per visit" / "Individual Day-to-day excess €10"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_specialist.limits = [{"money": 70.0, "basis": "per_visit"}]
- sample: all
- agreed: [{"money": 70.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 50% up to €70 per visit"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.outpatient_specialist.status = "covered"
- sample: filled, all
- agreed: "covered" | pages [3] | "Consultant fees 50% up to €70 per visit"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.overseas_emergency.limits_status = "stated"
- sample: all
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.overseas_emergency.status = "covered"
- sample: filled
- agreed: "covered" | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.pharmacy.cost_sharing = [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}]
- sample: filled, all
- agreed: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Prescriptions 50% up to €25 per annum" / "Individual Day-to-day excess €10"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.pharmacy.limits_status = "stated"
- sample: filled
- agreed: "stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.telemedicine.cost_sharing_status = "none"
- sample: filled
- agreed: "none" | pages [2] | "Out-patient Benefits not subject to excess"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.telemedicine.limits_status = "none"
- sample: all
- agreed: "none" | pages [2] | "Digital Doctor Unlimited"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.telemedicine.status = "covered"
- sample: filled
- agreed: "covered" | pages [2] | "Digital Doctor Unlimited"
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.telemedicine.waiting_status = "not_stated"
- sample: all
- agreed: "not_stated" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: coverage.therapies.cost_sharing_status = "stated"
- sample: filled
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

### ie_irishlife_business_plan_extra :: insurer = "Irish Life Health"
- sample: all
- agreed: "Irish Life Health" | pages [] | 
correct: [ ]

### ie_irishlife_business_plan_extra :: product_name = "Business Plan Extra"
- sample: filled
- agreed: "Business Plan Extra" | pages [] | 
correct: [ ]
