# Entries that need you (38)
Each entry: what A (Claude) and B (Qwen) say, with their quotes (cut to 25 words) and pages, then what decides it.
Order: the 19 from proposals-different.md first (marked ★), then the rest. `disagreements.md` has the exact lines to decide.

### ★ `ie_irishlife_4d_health_5` · coverage.inpatient.cost_sharing
- Group: G14 different values: one-off
- A (Claude): [{"kind": "copay_fixed", "money": 1500.0, "basis": "per_event"}] | pages [1]
  - "Covered subject to €1,500 co-payment on certain orthopaedic procedures"
- B (Qwen): [{"kind": "excess", "money": 50.0, "basis": "per_claim"}] | pages [1]
  - "Private room Covered subject to €50 excess per claim"
- Decides it: human: A takes the €1,500 orthopaedic copay, B the €50 private-room excess. §5 says use the first private-hospital column; check which row comes first.

### ★ `ie_irishlife_4d_health_5` · coverage.outpatient_specialist.limits
- Group: G6 shared outpatient cap
- A (Claude): [{"money": 190.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [3]
  - "Consultant fees 75% up to €190 per visit"
  - "Maximum amount of outpatient benefits per member per policy year €4,000"
- B (Qwen): [{"money": 190.0, "basis": "per_visit"}] | pages [3]
  - "Consultant fees 75% up to €190 per visit"
- Decides it: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.

### ★ `ie_irishlife_4d_health_5` · coverage.emergency.limits
- Group: G6 shared outpatient cap
- A (Claude): [{"money": 50.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [3]
  - "Public A & E cover 50% up to €50 per visit"
  - "Maximum amount of outpatient benefits per member per policy year €4,000"
- B (Qwen): [{"money": 50.0, "basis": "per_visit"}] | pages [3]
  - "Public A & E cover 50% up to €50 per visit"
- Decides it: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.

### ★ `ie_irishlife_4d_health_5` · coverage.maternity.limits
- Group: G14 different values: one-off
- A (Claude): [{"max_count": 3, "basis": "per_event"}] | pages [1]
  - "Public hospital cover for maternity 3 nights accommodation"
- B (Qwen): [{"money": 4000.0, "basis": "per_event"}] | pages [1]
  - "Home birth Covered up to €4,000"
- Decides it: human: A's row is 3 nights of accommodation (excluded as a side benefit by §5). B's is a home-birth amount (a 'grant'?). If both are side benefits, the status is `not_stated`.

### ★ `ie_irishlife_4d_health_5` · coverage.dental.limits
- Group: G14 different values: one-off
- A (Claude): [{"money": 4000.0, "basis": "per_year"}, {"money": 250.0, "basis": "unspecified"}] | pages [3]
  - "Emergency dental care Up to €250"
  - "Maximum amount of outpatient benefits per member per policy year €4,000"
- B (Qwen): [{"money": 50.0, "basis": "per_year"}] | pages [4]
  - "Dentist Visits (Routine Treatment) 50% up to €50 per policy year"
- Decides it: human: A has emergency dental (€250) and the shared cap; B has routine dental (€50 per year). Which is the area's first row?

### ★ `ie_irishlife_4d_health_5` · coverage.dental.cost_sharing
- Group: G14 different values: one-off
- A (Claude): [{"kind": "excess", "money": 1.0, "basis": "unspecified"}] | pages [3]
  - "Individual excess €1"
- B (Qwen): [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4]
  - "Dentist Visits (Routine Treatment) 50% up to €50 per policy year"
  - "Individual Day-to-day excess €10"
- Decides it: human: follows [17].

### ★ `ie_irishlife_first_cover` · coverage.outpatient_specialist.limits
- Group: G14 different values: one-off
- A (Claude): [{"money": 50.0, "basis": "per_visit"}] | pages [2]
  - "Consultant fees €50 per visit"
- B (Qwen): [{"money": 1000.0, "basis": "per_year"}] | pages [2]
  - "Maximum amount of outpatient benefits per member per policy year €1000"
- Decides it: human: A has the per-visit fee, B the shared €1,000 cap. §5 would keep the visit row; a cap goes on the areas it is tied to (see the cap note).

### ★ `ie_laya_companycare_plus` · coverage.maternity.limits
- Group: G14 different values: one-off
- A (Claude): [{"money": 3500.0, "basis": "per_year"}, {"max_count": 3, "basis": "unspecified"}] | pages [1]
  - "Full cover for 3 nights in a public hospital"
  - "Full cover for 3 nights in a public hospital or up to €3,500 per year"
- B (Qwen): [{"money": 600.0, "basis": "per_event"}, {"money": 3500.0, "basis": "per_year"}] | pages [1]
  - "up to €3,500 per year"
  - "Maternity out-patient consultations (subject to annual out-patient excess): Up to €600 per pregnancy"
- Decides it: human: A's row mixes 3 nights of accommodation (excluded by §5) with the €3,500 home-birth amount; B takes the €600 consultation row too. Decide whether the home-birth amount counts.

### ★ `ie_laya_companyhealth` · coverage.maternity.limits
- Group: G14 different values: one-off
- A (Claude): [{"max_count": 3, "basis": "per_event"}, {"money": 3000.0, "basis": "per_year"}] | pages [1]
  - "Full cover for 3 nights in a public hospital"
  - "up to €3,000 per year towards homebirth costs"
- B (Qwen): [{"money": 250.0, "basis": "per_event"}, {"money": 3000.0, "basis": "per_year"}] | pages [1]
  - "up to €3,000 per year towards homebirth costs"
  - "Maternity out-patient consultations (subject to annual out-patient excess): Up to €250 per pregnancy"
- Decides it: human: same pattern as [54] (accommodation nights vs the home-birth amount and a consultation row).

### ★ `ie_laya_companyhealth` · coverage.oncology.limits_status
- Group: G14 different values: one-off
- A (Claude): "none" | pages [1]
  - "Breast prosthesis or hairpiece (following cancer treatment): Full cover for both"
- B (Qwen): "stated" | pages []
- Decides it: human: A cites breast prosthesis (after-cancer benefit), B the lymph-drainage therapy. Is either the area's first treatment row?

### ★ `ie_vhi_company_plan_extra_l2` · coverage.outpatient_gp.limits
- Group: G6 shared outpatient cap
- A (Claude): [{"money": 60.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [7]
  - "General practitioner 75% cover, up to €60 per visit"
  - "€4,000 per renewal year; €10 excess per renewal year"
- B (Qwen): [{"money": 60.0, "basis": "per_visit"}] | pages [7]
  - "General practitioner 75% cover, up to €60 per visit"
- Decides it: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.

### ★ `ie_vhi_company_plan_extra_l2` · coverage.emergency.limits
- Group: G6 shared outpatient cap
- A (Claude): [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7]
  - "Accident & emergency cover (Public Hospitals only) up to €75 per visit"
  - "up to €75 per visit; 2 visits per renewal year"
- B (Qwen): [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}] | pages [7]
  - "Accident & emergency cover (Public Hospitals only) up to €75 per visit; 2 visits per renewal year"
  - "Accident & emergency cover (Public Hospitals only) up to €75 per visit; 2 visits per renewal year"
- Decides it: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.

### ★ `ie_vhi_company_plan_extra_l2` · coverage.dental.limits
- Group: G6 shared outpatient cap
- A (Claude): [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7]
  - "Dental practitioner up to €40 per visit"
  - "Dental practitioner up to €40 per visit; 12 visits per renewal year"
- B (Qwen): [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}] | pages [7]
  - "Dental practitioner up to €40 per visit; 12 visits per renewal year"
  - "Dental practitioner up to €40 per visit; 12 visits per renewal year"
- Decides it: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.

### ★ `ie_vhi_company_plan_extra_l2` · coverage.therapies.limits
- Group: G6 shared outpatient cap
- A (Claude): [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7]
  - "Physiotherapist / Physical therapist up to €40 per visit"
  - "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year"
- B (Qwen): [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}] | pages [7]
  - "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year"
  - "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year"
- Decides it: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.

### ★ `ie_vhi_enhancedcare_350` · coverage.inpatient.cost_sharing
- Group: G14 different values: one-off
- A (Claude): [{"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [1]
  - "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"
- B (Qwen): [{"kind": "excess", "money": 175.0, "basis": "per_claim"}, {"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [1]
  - "Side room 100% cover 100% cover, €175 excess per claim"
  - "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"
- Decides it: human: A has the semi-private €350, B adds the side-room €175. Which row is first? §5 keeps one.

### ★ `ie_vhi_enhancedcare_350` · coverage.therapies.limits
- Group: G14 different values: one-off
- A (Claude): [{"max_count": 12, "basis": "per_year"}] | pages [6]
  - "12 combined visits per renewal year"
- B (Qwen): [{"money": 25.0, "basis": "per_visit"}, {"max_count": 6, "basis": "per_year"}] | pages [6]
  - "6 combined visits per renewal year"
  - "Acupuncturist; Dietitian up to €25 per visit"
- Decides it: human: A reads '12 combined visits', B reads '6 combined visits' plus €25 for acupuncture and dietitian. Different rows; check which is the first therapies row.

### ★ `ie_vhi_enhancedcare_350` · coverage.oncology.limits_status
- Group: G14 different values: one-off
- A (Claude): "none" | pages [1]
  - "Semi-private accommodation; Private accommodation 100% cover 100% cover"
- B (Qwen): "stated" | pages []
- Decides it: human: A's quote is accommodation, B's is an initial visit. Check which oncology row is first.

### ★ `pt_ageas_medis_light_dental_empresas` · tier_count
- Group: G14 different values: one-off
- A (Claude): 1 | pages []
- B (Qwen): 2 | pages []
- Decides it: human: A says 1 tier, B says 2. Count the tiers in the document.

### ★ `pt_mapfre_saude_empresas` · tier_count
- Group: G14 different values: one-off
- A (Claude): 5 | pages []
- B (Qwen): 4 | pages []
- Decides it: human: A says 5 tiers, B says 4. Count the tiers in the document.

## From the basis and fill groups

### `ie_irishlife_4d_health_5` · coverage.optical.cost_sharing
- Group: G9 basis: rule gap or period in the row
- A (Claude): [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4]
  - "Optical (eye test and/or glasses/lenses combined) 50% up to €150 per policy year"
  - "Individual Day-to-day excess €10"
- B (Qwen): [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_year"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4]
  - "Optical (eye test and/or glasses/lenses combined) 50% up to €150 per policy year"
  - "Individual Day-to-day excess €10"
- Decides it: A period word is in or next to the row: read the PDF (see human-entries.md).

### `ie_laya_companycare_advanced` · coverage.pharmacy.limits
- Group: G9 basis: rule gap or period in the row
- A (Claude): [{"money": 80.0, "basis": "per_year"}] | pages [2]
  - "Prescription costs: Up to €80 per month"
- B (Qwen): [{"money": 80.0, "basis": "per_day"}] | pages [2]
  - "Prescription costs: Up to €80 per month"
- Decides it: A period word is in or next to the row: read the PDF (see human-entries.md).

### `ie_irishlife_business_plan_extra` · territorial_scope
- Group: G15 territorial scope from an 'outside Ireland' heading
- A (Claude): null | pages []
- B (Qwen): "national" | pages [2]
  - "Elective Procedure abroad - for procedures that are not available in Ireland"
- Decides it: Quote names a section on cover abroad, not the scope. §6: emergency-only abroad doesn't widen scope.

### `ie_laya_companycare_advanced` · coverage.diagnostics.cost_sharing
- Group: G5 section-wide excess on every area
- A (Claude): null | pages []
- B (Qwen): [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2]
  - "Annual out-patient excess: €1"
- Decides it: Out-patient diagnostics may or may not sit under the excess; read the table.

### `ie_laya_companycare_plus` · coverage.maternity.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "Full cover for 3 nights in a public hospital"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_laya_companyhealth` · coverage.diagnostics.cost_sharing
- Group: G5 section-wide excess on every area
- A (Claude): null | pages []
- B (Qwen): [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | pages [2]
  - "Annual out-patient excess: €150"
- Decides it: Out-patient diagnostics may or may not sit under the excess; read the table.

### `ie_vhi_company_plan` · territorial_scope
- Group: G15 territorial scope from an 'outside Ireland' heading
- A (Claude): null | pages []
- B (Qwen): "national" | pages [5]
  - "Cover Outside Ireland Section"
- Decides it: Quote names a section on cover abroad, not the scope. §6: emergency-only abroad doesn't widen scope.

### `ie_vhi_company_plan` · coverage.oncology.limits_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "Private accommodation 100% cover 100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_company_plan` · coverage.oncology.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "Hospital excesses are payable by the member except for certain cancer treatments"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_company_plan` · coverage.telemedicine.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [7]
  - "Vhi Online Speech & Language Therapy 100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_company_plan_extra_l2` · territorial_scope
- Group: G15 territorial scope from an 'outside Ireland' heading
- A (Claude): null | pages []
- B (Qwen): "national" | pages [6]
  - "Cover Outside Ireland Section"
- Decides it: Quote names a section on cover abroad, not the scope. §6: emergency-only abroad doesn't widen scope.

### `ie_vhi_company_plan_extra_l2` · coverage.oncology.limits_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "Private accommodation 100% cover 100% cover 100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_company_plan_extra_l2` · coverage.oncology.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "Private accommodation 100% cover 100% cover 100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_company_plan_extra_l2` · coverage.telemedicine.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [8]
  - "Vhi Online Physiotherapy; Vhi Online Dietitian; Vhi Online Speech & Language Therapy 100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_enhancedcare_350` · territorial_scope
- Group: G15 territorial scope from an 'outside Ireland' heading
- A (Claude): null | pages []
- B (Qwen): "national" | pages [5]
  - "Cover Outside Ireland Section"
- Decides it: Quote names a section on cover abroad, not the scope. §6: emergency-only abroad doesn't widen scope.

### `ie_vhi_enhancedcare_350` · coverage.oncology.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "Semi-private accommodation; Private accommodation 100% cover 100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_publicplus_care` · territorial_scope
- Group: G15 territorial scope from an 'outside Ireland' heading
- A (Claude): null | pages []
- B (Qwen): "national" | pages [2]
  - "Cover Outside Ireland Section"
- Decides it: Quote names a section on cover abroad, not the scope. §6: emergency-only abroad doesn't widen scope.

### `ie_vhi_publicplus_care` · coverage.oncology.limits_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### `ie_vhi_publicplus_care` · coverage.oncology.cost_sharing_status
- Group: G3 'Full cover' = none
- A (Claude): "none" | pages [1]
  - "100% cover"
- B (Qwen): null | pages []
- Decides it: A's `none` quote is about accommodation, an excess exception or an online therapy row.

