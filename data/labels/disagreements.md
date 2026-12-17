# Disagreements: A = Claude, B = Gemini
After each `decision:` write `a`, `b`, or on one line {"value": <as in the schema>, "page": 1,
"quote": "..."}. A `status` decision on an excluded or not stated area takes that whole area.

## ie_irishlife_business_plan_extra

### network_model
- A: "not_stated" | pages [] | 
- B: "mixed" | pages [1, 2] | "The hospitals and treatment centres covered on this plan are set out in List 1" / "Minor Injury Clinic Cover (Pay & Claim) 75% up to €400 per visit"
decision:

### coverage.inpatient.limits_status
- A: "not_stated" | pages [] | 
- B: "none" | pages [1] | "Inpatient Consultant fees and Inpatient Scans are fully covered"
decision:

### coverage.inpatient.cost_sharing
- A: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}, {"kind": "copay_fixed", "money": 500.0, "basis": "per_event"}] | pages [1] | "Covered subject to €75 excess per claim" / "€500 co-payment on certain orthopaedic procedures"
- B: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}, {"kind": "copay_fixed", "money": 500.0, "basis": "unspecified"}] | pages [1] | "Covered subject to €75 excess per claim" / "subject to €500 co-payment on certain orthopaedic procedures1"
decision:

### coverage.day_case.limits_status
- A: "not_stated" | pages [] | 
- B: "none" | pages [1] | "Day Case Covered Covered subject to €75 excess per claim"
decision:

### coverage.diagnostics.limits_status
- A: "not_stated" | pages [] | 
- B: "none" | pages [3] | "MRI Scan: approved centre Covered"
decision:

### coverage.maternity.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision:

### coverage.maternity.limits
- A: [] | pages [] | 
- B: [{"max_count": 3, "basis": "unspecified"}] | pages [1] | "Public hospital cover for maternity 3 nights accommodation"
decision:

### coverage.oncology.limits_status
- A: "not_stated" | pages [] | 
- B: "none" | pages [2] | "Oncotype DX Covered"
decision:
