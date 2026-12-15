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
- B: "mixed" | pages [2] | "Covered with our preferred provider, once per policy year subject to a €60 co-payment" / "Minor Injury Clinic Cover (Pay & Claim) 75% up to €400 per visit"
decision:

### coverage.outpatient_gp.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits"
decision:

### coverage.outpatient_specialist.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Consultant fees 50% up to €70 per visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 50% up to €70 per visit"
decision:

### coverage.emergency.cost_sharing_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision:

### coverage.emergency.cost_sharing
- A: [{"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Individual Day-to-day excess €10"
- B: [] | pages [] | 
decision:

### coverage.mental_health.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision:

### coverage.mental_health.limits
- A: [{"max_count": 150, "basis": "unspecified"}] | pages [2] | "Not related to substance abuse 150 days"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 91, "basis": "per_year"}, {"max_count": 150, "basis": "unspecified"}, {"max_count": 6, "basis": "unspecified"}, {"max_count": 8, "basis": "unspecified"}] | pages [2, 3] | "Not related to substance abuse 150 days (up to the level of Hospital Cover provided under your plan)" / "Related to substance abuse 91 days per 5 years (up to the level of Hospital Cover provided under your plan)" / "Healthy Minds Online access to mental health assessments and content and up to 6 counselling sessions"
decision:

### coverage.mental_health.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Child psychology 50% up to €30 x 8 visits"
decision:

### coverage.dental.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Dentist Visits 50% up to €30 x 25 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}, {"money": 250.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Dentist Visits 50% up to €30 x 25 visits" / "Emergency dental care Up to €250"
decision:

### coverage.dental.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits"
decision:

### coverage.optical.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"
decision:

### coverage.therapies.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 29, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 24, "basis": "per_year"}, {"max_count": 29, "basis": "unspecified"}, {"max_count": 8, "basis": "unspecified"}] | pages [3, 4] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Occupational therapist 50% up to €30 x 24 combined visits3"
decision:

### coverage.therapies.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Occupational therapist 50% up to €30 x 24 combined visits3" / "Child speech and language therapist 50% up to €30 x 8 visits"
decision:

### coverage.pharmacy.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Prescriptions 50% up to €25 per annum" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_year"}] | pages [3] | "Prescriptions 50% up to €25 per annum"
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
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 8, "basis": "unspecified"}] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits" / "Psycho-oncology counselling 50% up to €25 x 8 visits"
decision:

### coverage.oncology.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits"
decision:
