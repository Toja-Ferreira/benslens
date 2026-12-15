# Disagreements: A = Claude, B = Gemini
After each `decision:` write `a`, `b`, or on one line {"value": <as in the schema>, "page": 1,
"quote": "..."}. A `status` decision on an excluded or not stated area takes that whole area.

## ie_irishlife_business_plan_extra

### insurer
- A: "Irish Life Health" | pages [] | 
- B: "Irish Life Health dac" | pages [] | 
decision:

### is_group_product
- A: true | pages [1] | "Business Plan Extra"
- B: null | pages [] | 
decision:

### network_model
- A: "not_stated" | pages [] | 
- B: "mixed" | pages [1, 2, 4] | "The hospitals and treatment centres covered on this plan are set out in List 1" / "Minor Injury Clinic Cover (Pay & Claim)" / "You may submit receipts across any combination of practitioners showing a combined benefit."
decision:

### coverage.inpatient.limits_status
- A: "not_stated" | pages [] | 
- B: "none" | pages [1] | "Inpatient Consultant fees and Inpatient Scans are fully covered"
decision:

### coverage.inpatient.cost_sharing
- A: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Covered subject to €75 excess per claim"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}, {"kind": "excess", "money": 500.0, "basis": "per_claim"}, {"kind": "excess", "money": 75.0, "basis": "per_claim"}, {"kind": "coinsurance", "member_pct": 55.0, "basis": "unspecified"}, {"kind": "coinsurance", "member_pct": 65.0, "basis": "unspecified"}, {"kind": "copay_fixed", "money": 500.0, "basis": "unspecified"}] | pages [1] | "Covered subject to €75 excess per claim subject to €500 co-payment on certain orthopaedic procedures1" / "Covered subject to €75 excess per claim subject to €500 co-payment on certain orthopaedic procedures1" / "Mater Private and Blackrock Clinic 45% cover subject to €500 excess per claim."
decision:

### coverage.outpatient_gp.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
decision:

### coverage.outpatient_specialist.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Consultant fees 50% up to €70 per visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Consultant fees 50% up to €70 per visit" / "Individual Day-to-day excess €10"
decision:

### coverage.diagnostics.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [4] | "Radiology: Cost of test 50% Cover"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3, 4] | "Pathology: Cost of test 50% Cover" / "Radiology: Cost of test 50% Cover" / "Individual Day-to-day excess €10"
decision:

### coverage.maternity.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision:

### coverage.maternity.limits
- A: [{"max_count": 3, "basis": "unspecified"}, {"money": 3450.0, "basis": "unspecified"}] | pages [1] | "Public hospital cover for maternity 3 nights accommodation" / "Grant-in-aid amount Covered up to €3,450"
- B: [{"max_count": 3, "basis": "unspecified"}, {"money": 250.0, "basis": "unspecified"}, {"money": 3450.0, "basis": "unspecified"}] | pages [1, 3] | "Public hospital cover for maternity 3 nights accommodation" / "Grant-in-aid amount Covered up to €3,450" / "Home birth Covered up to €3,450"
decision:

### coverage.maternity.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Pre/Post natal medical expenses 50% up to €250" / "Individual Day-to-day excess €10"
decision:

### coverage.mental_health.limits
- A: [{"max_count": 150, "basis": "unspecified"}] | pages [2] | "Not related to substance abuse 150 days"
- B: [{"max_count": 91, "basis": "per_year"}, {"max_count": 150, "basis": "unspecified"}, {"max_count": 6, "basis": "unspecified"}] | pages [2] | "Not related to substance abuse 150 days (up to the level of Hospital Cover provided under your plan)" / "Related to substance abuse 91 days per 5 years (up to the level of Hospital Cover provided under your plan)" / "Online access to mental health assessments and content and up to 6 counselling sessions via phone, chat, video or face to face"
decision:

### coverage.dental.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Dentist Visits 50% up to €30 x 25 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}, {"money": 250.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Dentist Visits 50% up to €30 x 25 visits" / "Emergency dental care Up to €250"
decision:

### coverage.dental.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
decision:

### coverage.optical.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Individual Day-to-day excess €10"
decision:

### coverage.therapies.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 29, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 24, "basis": "per_year"}, {"max_count": 29, "basis": "unspecified"}] | pages [3, 4] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Occupational therapist 50% up to €30 x 24 combined visits3"
decision:

### coverage.therapies.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Individual Day-to-day excess €10"
decision:

### coverage.oncology.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision:

### coverage.oncology.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision:

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 100.0, "basis": "per_day"}, {"money": 25.0, "basis": "per_visit"}, {"money": 1500.0, "basis": "per_year"}, {"max_count": 8, "basis": "unspecified"}] | pages [2, 3] | "Cancer Support Benefit (for accommodation expenses when travelling more than 50km) Up to €100 per day up to a maximum of €1500 per calendar year" / "Cancer Support Benefit (for accommodation expenses when travelling more than 50km) Up to €100 per day up to a maximum of €1500 per calendar year" / "Psycho-oncology counselling 50% up to €25 x 8 visits"
decision:

### coverage.oncology.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits" / "Individual Day-to-day excess €10"
decision:

### coverage.overseas_emergency.limits
- A: [{"money": 100000.0, "basis": "unspecified"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
- B: [{"money": 1000.0, "basis": "unspecified"}, {"money": 100000.0, "basis": "unspecified"}, {"money": 1000000.0, "basis": "unspecified"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000" / "Repatriation expenses Covered up to €1 million" / "Expenses for companion who remains with you Covered up to €1,000"
decision:

### coverage.telemedicine.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "none" | pages [2] | "Out-patient Benefits not subject to excess" / "Digital Doctor Unlimited. See irishlifehealth.ie for further information."
decision:

## pt_medis_pme

### coverage.maternity.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision:

### coverage.maternity.limits
- A: [] | pages [] | 
- B: [{"money": 20000.0, "basis": "unspecified"}] | pages [1] | "Parto (incluído no capital de hospitalização);" / "Hospitalização (internamento hospitalar) - € 20.000,00;"
decision:
