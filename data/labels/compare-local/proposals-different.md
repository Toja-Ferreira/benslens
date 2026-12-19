# Draft proposals: different values on both sides (110 entries)
Written by hand from disagreements.md, LABELLING.md §1 to §8 and the quotes. Proposals only: nothing here is a decision.
I have NOT opened the PDFs for these. Where a proposal says 'check', the quote alone can't settle it. Each proposal names the rule it rests on.
Totals: 110 entries. a: 79, b: 3, check: 9, human: 19.

## es_asisa_completa_pymes

### [0] coverage.mental_health.limits
- **Proposal: check: A and B cite different rows (20 sessions general vs 40 for eating disorders). Take the area's first row (§5) once you see page 2.**
- A: [{"max_count": 20, "basis": "per_year"}] | pages [2] | "hasta 20 sesiones/anualidad de seguro, para el conjunto de patologías restantes cubiertas para esta prestación"
- B: [{"max_count": 40, "basis": "per_year"}] | pages [2] | "Psicoterapia: Hasta 40 sesiones/anualidad de seguro para trastornos alimentarios"

### [1] coverage.dental.status
- **Proposal: b: §8 (choose less cover). B's quote names a separate 'Seguro Dental' product, so an add-on is plausible. Check the PDF.**
- A: "covered" | pages [1] | "preparación al parto, estomatología, segunda opinión y medicina preventiva"
- B: "optional_addon" | pages [1] | "Seguro Dental: Asistencia dental conforme al cuadro de coberturas y franquicias"

## es_axa_complet_colectivos

### [2] network_model
- **Proposal: a: the quotes show both a network and a refund, which §6 calls `mixed`.**
- A: "mixed" | pages [1] | "*Garantías cubiertas por Cuadro Médico y Reembolso." / "seguro de asistencia sanitaria por cuadro médico concertado"
- B: "network" | pages [1] | "seguro de asistencia sanitaria por cuadro médico concertado"

### [3] coverage.overseas_emergency.limits.pages
- **Proposal: a: same 15.000 € cap; A's quote also gives the period ('por asegurado y año'). Page 1 is also valid evidence.**
- A: [2] | pages [2] | "el capital asegurado máximo es de 15.000€ por asegurado y año."
- B: [1] | pages [1] | "Asistencia en viaje (15.000 €)."

## es_cigna_salud_plena

### [4] network_model
- **Proposal: check: the two quotes conflict (A: refund for some services; B: all services only through the network). Read page 1-2.**
- A: "mixed" | pages [1, 2] | "Asistencia Sanitaria, con Cuadro Médico concertado" / "Reembolso en pediatría, ginecología, obstetricia y gastos farmacéuticos."
- B: "network" | pages [1] | "Cuadro Médico concertado y siendo todos los servicios prestados solo a través de el mismo"

## es_imq_azul

### [5] coverage.mental_health.limits
- **Proposal: check: A quotes psychiatric hospitalisation (50 days), B quotes psychotherapy (20 sessions). Which row is first in the area?**
- A: [{"max_count": 50, "basis": "per_year"}] | pages [2] | "hospitalización psiquiátrica están limitadas a 50 días por anualidad."
- B: [{"max_count": 20, "basis": "per_year"}] | pages [2] | "La psicoterapia, está limitada a 20 sesiones por anualidad."

## es_mgc_as_ideal

### [6] coverage.optical.status
- **Proposal: a: A's quote is about glasses and lenses (the optical area). B's quote is about macular degeneration treatment, which is not optical.**
- A: "excluded" | pages [2] | "Gafas, lentes de contacto y lentes intraoculares derivadas de la corrección quirúrgica de la presbicia."
- B: "covered" | pages [1] | "Tratamiento de las degeneraciones maculares oculares y la medicación utilizada al efecto."

### [7] coverage.pharmacy.status
- **Proposal: a: A's quote excludes pharmaceuticals outside hospital, which is what the pharmacy area is. Check the PDF context.**
- A: "excluded" | pages [1] | "Productos farmacéuticos no distribuidos ni administrados en régimen de hospitalización."
- B: "covered" | pages [1] | "gastos por medicación."

## es_sanitas_mas_salud_familias_plus

### [8] coverage.therapies.waiting_period_days
- **Proposal: a: A's row names fisioterapia, which is the therapies area (6 months = 180). B's row is a generic 'Métodos terapéuticos'. Check the PDF.**
- A: 180 | pages [2] | "6 meses: Servicios de anatomía patológica,arteriografía digital, densitometría ósea, fisioterapia, láser, litotricia, logofoniatría, rehabilitación"
- B: 300 | pages [2] | "10 meses: Métodos terapéuticos."

## ie_irishlife_4d_health_5

### [9] coverage.inpatient.limits_status
- **Proposal: b: B records a real inpatient limit (€100,000 hospital bill). A's quote is a different row ('Consultants fees Covered'). Check the PDF.**
- A: "none" | pages [1] | "Consultants fees Covered"
- B: "stated" | pages [] | 

### [10] coverage.inpatient.cost_sharing
- **Proposal: human: A takes the €1,500 orthopaedic copay, B the €50 private-room excess. §5 says use the first private-hospital column; check which row comes first.**
- A: [{"kind": "copay_fixed", "money": 1500.0, "basis": "per_event"}] | pages [1] | "Covered subject to €1,500 co-payment on certain orthopaedic procedures"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}] | pages [1] | "Private room Covered subject to €50 excess per claim"

### [11] coverage.outpatient_specialist.limits
- **Proposal: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.**
- A: [{"money": 190.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [3] | "Consultant fees 75% up to €190 per visit" / "Maximum amount of outpatient benefits per member per policy year €4,000"
- B: [{"money": 190.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 75% up to €190 per visit"

### [12] coverage.diagnostics.cost_sharing_status
- **Proposal: a: §5 first row for diagnostics is 'Inpatient scans Covered' (`none`). B's `stated` comes from outpatient pathology, a later row.**
- A: "none" | pages [1] | "Inpatient scans Covered"
- B: "stated" | pages [] | 

### [13] coverage.emergency.limits
- **Proposal: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.**
- A: [{"money": 50.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [3] | "Public A & E cover 50% up to €50 per visit" / "Maximum amount of outpatient benefits per member per policy year €4,000"
- B: [{"money": 50.0, "basis": "per_visit"}] | pages [3] | "Public A & E cover 50% up to €50 per visit"

### [14] coverage.maternity.limits
- **Proposal: human: A's row is 3 nights of accommodation (excluded as a side benefit by §5). B's is a home-birth amount (a 'grant'?). If both are side benefits, the status is `not_stated`.**
- A: [{"max_count": 3, "basis": "per_event"}] | pages [1] | "Public hospital cover for maternity 3 nights accommodation"
- B: [{"money": 4000.0, "basis": "per_event"}] | pages [1] | "Home birth Covered up to €4,000"

### [15] coverage.mental_health.status.pages
- **Proposal: a: follows [16] (A's row is the earlier one on page 2). Either page is valid evidence.**
- A: [2] | pages [2] | "Not related to substance abuse 120 days"
- B: [4] | pages [4] | "Psychologist €25 x 10 visits"

### [16] coverage.mental_health.limits
- **Proposal: a: the inpatient psychiatric row (page 2) comes before the psychologist row (page 4), so §5 first row = A. Check the PDF.**
- A: [{"max_count": 120, "basis": "unspecified"}] | pages [2] | "Not related to substance abuse 120 days"
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 10, "basis": "per_year"}] | pages [4] | "Psychologist €25 x 10 visits" / "Psychologist €25 x 10 visits"

### [17] coverage.dental.limits
- **Proposal: human: A has emergency dental (€250) and the shared cap; B has routine dental (€50 per year). Which is the area's first row?**
- A: [{"money": 4000.0, "basis": "per_year"}, {"money": 250.0, "basis": "unspecified"}] | pages [3] | "Emergency dental care Up to €250" / "Maximum amount of outpatient benefits per member per policy year €4,000"
- B: [{"money": 50.0, "basis": "per_year"}] | pages [4] | "Dentist Visits (Routine Treatment) 50% up to €50 per policy year"

### [18] coverage.dental.cost_sharing
- **Proposal: human: follows [17].**
- A: [{"kind": "excess", "money": 1.0, "basis": "unspecified"}] | pages [3] | "Individual excess €1"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4] | "Dentist Visits (Routine Treatment) 50% up to €50 per policy year" / "Individual Day-to-day excess €10"

### [19] coverage.oncology.status.pages
- **Proposal: a: psycho-oncology is the §5 example of a later row. A's first row is Oncotype DX.**
- A: [2] | pages [2] | "Oncotype DX Covered" / "Genetic Testing for Cancer Treatment Options - Foundation One CDx Covered"
- B: [3] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits"

### [20] coverage.oncology.limits_status
- **Proposal: a: same reason as [19]: B's values come from psycho-oncology.**
- A: "none" | pages [2] | "Oncotype DX Covered"
- B: "stated" | pages [] | 

### [21] coverage.oncology.cost_sharing_status
- **Proposal: a: same reason as [19].**
- A: "none" | pages [2] | "Oncotype DX Covered"
- B: "stated" | pages [] | 

## ie_irishlife_business_plan_extra

### [22] coverage.inpatient.cost_sharing
- **Proposal: a: §5 says use the first private-hospital column. B adds the €50 column and the Mater column. Check that the €500 orthopaedic copay belongs to this area.**
- A: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}, {"kind": "copay_fixed", "money": 500.0, "basis": "per_event"}] | pages [1] | "Covered subject to €75 excess per claim" / "€500 co-payment on certain orthopaedic procedures"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}, {"kind": "excess", "money": 500.0, "basis": "per_claim"}, {"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Covered subject to €75 excess per claim" / "Mater Private and Blackrock Clinic 45% cover subject to €500 excess per claim." / "Covered subject to €50 excess per claim"

### [23] coverage.day_case.cost_sharing
- **Proposal: a: same as [22]: B adds a second column.**
- A: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Covered subject to €75 excess per claim"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}, {"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Day Case Covered Covered subject to €75 excess per claim" / "Covered subject to €50 excess per claim"

### [24] coverage.outpatient_gp.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits"

### [25] coverage.outpatient_specialist.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Consultant fees 50% up to €70 per visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 50% up to €70 per visit"

### [26] coverage.diagnostics.cost_sharing_status
- **Proposal: check: A's quote says outpatient benefits are not subject to the excess, but B found a 50% pathology share. Which row is first for diagnostics?**
- A: "none" | pages [2] | "Out-patient Benefits not subject to excess"
- B: "stated" | pages [] | 

### [27] coverage.dental.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits"

### [28] coverage.optical.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"

### [29] coverage.therapies.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"

### [30] coverage.pharmacy.cost_sharing
- **Proposal: a for the €10 excess (§5). Basis of the 50%: the quote says 'per annum', so B's `per_year` may be right. Check the PDF.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Prescriptions 50% up to €25 per annum" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_year"}] | pages [3] | "Prescriptions 50% up to €25 per annum"

## ie_irishlife_first_cover

### [31] coverage.outpatient_specialist.limits
- **Proposal: human: A has the per-visit fee, B the shared €1,000 cap. §5 would keep the visit row; a cap goes on the areas it is tied to (see the cap note).**
- A: [{"money": 50.0, "basis": "per_visit"}] | pages [2] | "Consultant fees €50 per visit"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [2] | "Maximum amount of outpatient benefits per member per policy year €1000"

### [32] coverage.outpatient_specialist.cost_sharing
- **Proposal: a: B's €50 'copay per visit' is the consultant fee limit, which is a limit, not what the member pays.**
- A: [{"kind": "excess", "money": 200.0, "basis": "unspecified"}] | pages [2] | "Outpatient excess per person €200"
- B: [{"kind": "excess", "money": 200.0, "basis": "per_claim"}, {"kind": "copay_fixed", "money": 50.0, "basis": "per_visit"}] | pages [2] | "Outpatient excess per person €200" / "Consultant fees €50 per visit"

### [33] coverage.diagnostics.cost_sharing
- **Proposal: check: B adds the €200 outpatient excess (§5 would apply it to every outpatient area) but also sets the 50% basis to `per_visit` with no visit unit in the quote. Read the table.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [2] | "Pathology: Cost of test 50% Cover"
- B: [{"kind": "excess", "money": 200.0, "basis": "per_claim"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Outpatient excess per person €200" / "Pathology: Cost of test 50% Cover"

## ie_laya_companycare_advanced

### [34] insurer
- **Proposal: check: the printed insurer name. Read the first page.**
- A: "AXA Insurance dac (laya healthcare)" | pages [] | 
- B: "AXA Insurance dac" | pages [] | 

### [35] network_model
- **Proposal: a: A cites a refund for appliances, so `mixed` is plausible (§6). Weak evidence: check the PDF.**
- A: "mixed" | pages [2, 3] | "You are covered in laya healthcare participating hospitals" / "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres" / "Refund for the amount shown for approved appliances on laya healthcare appliance list"
- B: "network" | pages [3] | "covered in laya healthcare participating hospitals, on the island of Ireland"

### [36] coverage.inpatient.limits_status
- **Proposal: a: A's first row 'Semi-private: Full cover' is `none` (§4). B's €3,750 is a home-birth benefit, a side benefit under §5.**
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 

### [37] coverage.inpatient.cost_sharing_status
- **Proposal: a: the annual out-patient excess does not apply to a semi-private stay, so `none` stands.**
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 

### [38] coverage.day_case.cost_sharing_status
- **Proposal: a: same as [37].**
- A: "none" | pages [1] | "Day-case/Out-patient surgical: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 

### [39] coverage.diagnostics.limits_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover"
- B: "stated" | pages [] | 

### [40] coverage.diagnostics.cost_sharing_status
- **Proposal: check: §5 would put the €1 out-patient excess on every area it covers, but A's first diagnostics row is 'Full cover'. Read the table.**
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover"
- B: "stated" | pages [] | 

### [41] coverage.maternity.limits
- **Proposal: a: first-row rule; B adds a second row (outpatient consultations). Whether €3,750 for a home birth counts as treatment or a grant is for you.**
- A: [{"money": 3750.0, "basis": "per_year"}] | pages [1] | "up to €3,750 per year towards homebirth costs"
- B: [{"money": 2500.0, "basis": "per_event"}, {"money": 3750.0, "basis": "per_year"}] | pages [1] | "up to €3,750 per year towards homebirth costs" / "Maternity out-patient consultations (subject to annual out-patient excess): Up to €2,500 per pregnancy"

### [42] coverage.mental_health.cost_sharing_status
- **Proposal: a: psychiatric treatment 'Full cover' is `none`; the out-patient excess does not apply.**
- A: "none" | pages [1] | "Psychiatric treatment: Full cover"
- B: "stated" | pages [] | 

### [43] coverage.mental_health.limits
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"max_count": 100, "basis": "per_year"}] | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year"
- B: [{"max_count": 100, "basis": "per_year"}, {"max_count": 91, "basis": "per_year"}] | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year" / "Drug, Alcohol, Gambling & substance abuse: Full cover up to 91 days every 5 years"

### [44] coverage.optical.limits
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"money": 500.0, "basis": "per_year"}] | pages [2] | "Optical: Up to €500 per year"
- B: [{"money": 200.0, "basis": "lifetime"}, {"money": 500.0, "basis": "per_year"}] | pages [2] | "Optical: Up to €500 per year" / "Laser Eye Surgery: Up to €200 per eye - payable once per lifetime"

### [45] coverage.pharmacy.cost_sharing
- **Proposal: check: A's €1 excess is the §5 section-wide excess. B's 25% is for 'Pharmacist visits', which may not be the pharmacy (prescriptions) area. Read the table.**
- A: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "Pharmacist visits: 75% of costs up to €30 per visit"

## ie_laya_companycare_plus

### [46] network_model
- **Proposal: a: same as [35]; weak evidence (sleeping caps refund).**
- A: "mixed" | pages [1, 3] | "You are covered in laya healthcare participating hospitals" / "Sleeping caps: Full refund for 1 sleeping cap per membership year"
- B: "network" | pages [3] | "covered in laya healthcare participating hospitals, on the island of Ireland"

### [47] coverage.inpatient.limits_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 

### [48] coverage.inpatient.cost_sharing_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 

### [49] coverage.day_case.cost_sharing_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [1] | "Day-case/Out-patient surgical: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 

### [50] coverage.outpatient_gp.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "GP/Nurse visits: 75% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "GP/Nurse visits: 75% of costs"

### [51] coverage.outpatient_specialist.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "Consultant visits: 75% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "Consultant visits: 75% of costs"

### [52] coverage.diagnostics.cost_sharing_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: "stated" | pages [] | 

### [53] coverage.emergency.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "Hospital casualty charge: 50% of costs up to €50 per visit" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Hospital casualty charge: 50% of costs up to €50 per visit"

### [54] coverage.maternity.limits
- **Proposal: human: A's row mixes 3 nights of accommodation (excluded by §5) with the €3,500 home-birth amount; B takes the €600 consultation row too. Decide whether the home-birth amount counts.**
- A: [{"money": 3500.0, "basis": "per_year"}, {"max_count": 3, "basis": "unspecified"}] | pages [1] | "Full cover for 3 nights in a public hospital" / "Full cover for 3 nights in a public hospital or up to €3,500 per year"
- B: [{"money": 600.0, "basis": "per_event"}, {"money": 3500.0, "basis": "per_year"}] | pages [1] | "up to €3,500 per year" / "Maternity out-patient consultations (subject to annual out-patient excess): Up to €600 per pregnancy"

### [55] coverage.dental.cost_sharing
- **Proposal: a for the €10 excess (§5). Basis of the 50%: the quote has 'up to €300 per year', so check B's `per_visit`.**
- A: [{"kind": "excess", "money": 10.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [2] | "Routine dental: 50% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Routine dental: 50% of costs up to €300 per year"

### [56] coverage.optical.cost_sharing
- **Proposal: a for the €10 excess (§5). Basis of the 50%: check, same as [55].**
- A: [{"kind": "excess", "money": 10.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [2] | "Optical: 50% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Optical: 50% of costs up to €150 per year"

### [57] coverage.therapies.cost_sharing
- **Proposal: a: §5 says a section-wide excess is recorded on every area it covers. B left it out.**
- A: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "Physiotherapy: 75% of costs - 25 visits per year" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "Physiotherapy: 75% of costs - 25 visits per year"

## ie_laya_companyhealth

### [58] coverage.inpatient.cost_sharing
- **Proposal: a: §5 first column/row (semi-private €255). B lists three private levels. Check whether `copay_fixed` or `excess` fits a 'shortfall per night'.**
- A: [{"kind": "copay_fixed", "money": 255.0, "basis": "per_day"}] | pages [1] | "Semi-private: €255 shortfall per night"
- B: [{"kind": "excess", "money": 255.0, "basis": "per_day"}, {"kind": "excess", "money": 55.0, "basis": "per_day"}, {"kind": "excess", "money": 600.0, "basis": "per_day"}] | pages [1] | "Private: €55 shortfall per night" / "Private: €255 shortfall per night" / "Private: €600 shortfall per night"

### [59] coverage.day_case.cost_sharing
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"kind": "copay_fixed", "money": 255.0, "basis": "per_day"}] | pages [1] | "Day-case/Out-patient surgical: €255 shortfall per day"
- B: [{"kind": "excess", "money": 255.0, "basis": "per_day"}, {"kind": "excess", "money": 600.0, "basis": "per_day"}] | pages [1] | "Day-case/Out-patient surgical: €255 shortfall per day" / "Day-case/Out-patient surgical: €600 shortfall per day"

### [60] coverage.diagnostics.status.pages
- **Proposal: a: follows the first-row rule (A's MRI row is first). Either page is valid.**
- A: [1] | pages [1] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: [2] | pages [2] | "Radiologist fees (professional fees): Full cover in hospitals & approved diagnostic centres"

### [61] coverage.diagnostics.limits_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [1] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: "stated" | pages [] | 

### [62] coverage.maternity.limits
- **Proposal: human: same pattern as [54] (accommodation nights vs the home-birth amount and a consultation row).**
- A: [{"max_count": 3, "basis": "per_event"}, {"money": 3000.0, "basis": "per_year"}] | pages [1] | "Full cover for 3 nights in a public hospital" / "up to €3,000 per year towards homebirth costs"
- B: [{"money": 250.0, "basis": "per_event"}, {"money": 3000.0, "basis": "per_year"}] | pages [1] | "up to €3,000 per year towards homebirth costs" / "Maternity out-patient consultations (subject to annual out-patient excess): Up to €250 per pregnancy"

### [63] coverage.mental_health.limits
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"max_count": 100, "basis": "per_year"}] | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year"
- B: [{"money": 20.0, "basis": "per_visit"}, {"max_count": 100, "basis": "per_year"}, {"max_count": 8, "basis": "per_year"}] | pages [1, 2] | "Psychiatric treatment: Full cover up to 100 days per calendar year" / "Adult Counselling-Psychologists : Up to €20 per visit - 8 visits per year" / "Adult Counselling-Psychologists : Up to €20 per visit - 8 visits per year"

### [64] coverage.dental.limits
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"money": 25.0, "basis": "per_year"}] | pages [2] | "Routine dental: Up to €25 per year"
- B: [{"money": 510.0, "basis": "per_event"}, {"money": 25.0, "basis": "per_year"}] | pages [2] | "Routine dental: Up to €25 per year" / "Emergency dental: Up to €510 per accident"

### [65] coverage.oncology.limits_status
- **Proposal: human: A cites breast prosthesis (after-cancer benefit), B the lymph-drainage therapy. Is either the area's first treatment row?**
- A: "none" | pages [1] | "Breast prosthesis or hairpiece (following cancer treatment): Full cover for both"
- B: "stated" | pages [] | 

## ie_vhi_company_plan

### [66] network_model
- **Proposal: a: the quotes show both a network and a refund, which §6 calls `mixed`.**
- A: "mixed" | pages [1, 5] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"

### [67] coverage.diagnostics.cost_sharing_status
- **Proposal: a: the first diagnostics row is 'Direct pay MRI scan 100% cover'. B's €125 excess comes from a later row. Check the PDF.**
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 

### [68] coverage.oncology.status.pages
- **Proposal: a: A cites the treatment row (radiotherapy, chemotherapy). B cites a support-benefits section.**
- A: [1] | pages [1] | "Radiotherapy & Chemotherapy"
- B: [5] | pages [5] | "Cancer Support Benefits Section"

## ie_vhi_company_plan_extra_l2

### [69] network_model
- **Proposal: a: the quotes show both a network and a refund, which §6 calls `mixed`.**
- A: "mixed" | pages [1, 6] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"

### [70] coverage.day_case.status.pages
- **Proposal: a: A's quote names the section; either page is valid.**
- A: [3] | pages [3] | "Day Hospitals & Centres Section General Procedures"
- B: [1] | pages [1] | "Day care;"

### [71] coverage.outpatient_gp.limits
- **Proposal: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.**
- A: [{"money": 60.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "General practitioner 75% cover, up to €60 per visit" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 60.0, "basis": "per_visit"}] | pages [7] | "General practitioner 75% cover, up to €60 per visit"

### [72] coverage.diagnostics.cost_sharing_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [6] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 

### [73] coverage.emergency.limits
- **Proposal: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.**
- A: [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "Accident & emergency cover (Public Hospitals only) up to €75 per visit" / "up to €75 per visit; 2 visits per renewal year" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}] | pages [7] | "Accident & emergency cover (Public Hospitals only) up to €75 per visit; 2 visits per renewal year" / "Accident & emergency cover (Public Hospitals only) up to €75 per visit; 2 visits per renewal year"

### [74] coverage.maternity.cost_sharing_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [4] | "100% cover, 3 in-patient days per pregnancy"
- B: "stated" | pages [] | 

### [75] coverage.maternity.limits
- **Proposal: a: the first row is the in-patient maternity stay (A). B's rows are home-birth and post-natal grants, which §5 leaves out.**
- A: [{"max_count": 3, "basis": "per_event"}] | pages [4] | "100% cover, 3 in-patient days per pregnancy"
- B: [{"money": 3500.0, "basis": "per_event"}, {"money": 500.0, "basis": "per_event"}] | pages [4] | "Home birth benefit up to €3,500 per pregnancy" / "Pre- & post-natal care (combined visits) up to €500 per pregnancy"

### [76] coverage.dental.limits
- **Proposal: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.**
- A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "Dental practitioner up to €40 per visit" / "Dental practitioner up to €40 per visit; 12 visits per renewal year" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}] | pages [7] | "Dental practitioner up to €40 per visit; 12 visits per renewal year" / "Dental practitioner up to €40 per visit; 12 visits per renewal year"

### [77] coverage.optical.limits
- **Proposal: a: B's €30 'eye test' is an eye consultation, which §3 puts in `outpatient_specialist`, not optical. The shared cap needs the group decision.**
- A: [{"money": 150.0, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7, 8] | "Glasses & Contact lenses 75% cover, up to €150 per 24 month period" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 150.0, "basis": "per_year"}, {"money": 30.0, "basis": "per_year"}] | pages [8] | "Eye test up to €30 per 24 month period" / "Glasses & Contact lenses 75% cover, up to €150 per 24 month period"

### [78] coverage.optical.cost_sharing
- **Proposal: a: the quote gives 'per 24 month period', which is no per-visit unit. A's `unspecified` plus the excess follows §5.**
- A: [{"kind": "excess", "money": 10.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 25.0, "basis": "unspecified"}] | pages [7, 8] | "Glasses & Contact lenses 75% cover" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [8] | "Glasses & Contact lenses 75% cover, up to €150 per 24 month period"

### [79] coverage.therapies.limits
- **Proposal: human: shared outpatient cap. §5 allows it only where the document ties it to the area, and neither labeller applies it to every outpatient area (A has it on some, B on none). Decide once for all areas of this plan.**
- A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "Physiotherapist / Physical therapist up to €40 per visit" / "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}] | pages [7] | "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year" / "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year"

### [80] coverage.oncology.status.pages
- **Proposal: a: same as [68].**
- A: [1] | pages [1] | "Radiotherapy & Chemotherapy"
- B: [5] | pages [5] | "Cancer Support Benefits Section"

## ie_vhi_enhancedcare_350

### [81] insurer
- **Proposal: check: the printed insurer name. Read the first page.**
- A: "Vhi Healthcare" | pages [] | 
- B: "Vhi" | pages [] | 

### [82] network_model
- **Proposal: a: the quotes show both a network and a refund, which §6 calls `mixed`.**
- A: "mixed" | pages [1, 5] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"

### [83] coverage.inpatient.cost_sharing
- **Proposal: human: A has the semi-private €350, B adds the side-room €175. Which row is first? §5 keeps one.**
- A: [{"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [1] | "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"
- B: [{"kind": "excess", "money": 175.0, "basis": "per_claim"}, {"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [1] | "Side room 100% cover 100% cover, €175 excess per claim" / "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"

### [84] coverage.outpatient_gp.limits_status
- **Proposal: a: A's quote is the first primary-care row and states no limit. B's `stated` comes from a follow-up package, a later row.**
- A: "none" | pages [7] | "Vhi 360 - Primary care practitioners 100% cover, €25 excess per visit"
- B: "stated" | pages [] | 

### [85] coverage.diagnostics.limits_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 

### [86] coverage.diagnostics.cost_sharing_status
- **Proposal: a: A's first row says 'Full cover' = `none` (§4). B's `stated` comes from a later row or a side benefit.**
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 

### [87] coverage.maternity.limits
- **Proposal: a: first row = in-patient stay. B's extras are home-birth and nursing grants, left out by §5.**
- A: [{"max_count": 3, "basis": "per_event"}] | pages [3] | "100% cover, 3 in-patient days per pregnancy"
- B: [{"max_count": 3, "basis": "per_event"}, {"money": 250.0, "basis": "per_event"}, {"money": 2500.0, "basis": "per_event"}, {"money": 300.0, "basis": "per_event"}, {"money": 600.0, "basis": "per_event"}, {"money"… | pages [3] | "In-patient maternity hospital stay (for normal confinement) 100% cover, 3 in-patient days per pregnancy" / "Home birth benefit up to €2,500 per pregnancy" / "Post-natal home nursing following 1 nights stay up to €600 per pregnancy"

### [88] coverage.mental_health.cost_sharing
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"kind": "excess", "money": 175.0, "basis": "per_claim"}] | pages [2] | "Approved day-care programmes2 - 100% cover, €175 excess per claim"
- B: [{"kind": "excess", "money": 175.0, "basis": "per_claim"}, {"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [2] | "Approved day-care programmes 2 - 100% cover, €175 excess per claim" / "In-patient 100% cover 100% cover, €350 excess per claim"

### [89] coverage.therapies.limits
- **Proposal: human: A reads '12 combined visits', B reads '6 combined visits' plus €25 for acupuncture and dietitian. Different rows; check which is the first therapies row.**
- A: [{"max_count": 12, "basis": "per_year"}] | pages [6] | "12 combined visits per renewal year"
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 6, "basis": "per_year"}] | pages [6] | "6 combined visits per renewal year" / "Acupuncturist; Dietitian up to €25 per visit"

### [90] coverage.oncology.status.pages
- **Proposal: a: same as [68].**
- A: [1] | pages [1] | "Radiotherapy & Chemotherapy"
- B: [4] | pages [4] | "Cancer Support Benefits Section"

### [91] coverage.oncology.limits_status
- **Proposal: human: A's quote is accommodation, B's is an initial visit. Check which oncology row is first.**
- A: "none" | pages [1] | "Semi-private accommodation; Private accommodation 100% cover 100% cover"
- B: "stated" | pages [] | 

### [92] coverage.telemedicine.limits
- **Proposal: a: §5 first-row rule. B also records a later row of the same area.**
- A: [{"max_count": 6, "basis": "per_year"}] | pages [6] | "Vhi Online Doctor 100% cover, 6 visits per renewal year"
- B: [{"max_count": 12, "basis": "per_year"}, {"max_count": 6, "basis": "per_year"}] | pages [6] | "Vhi Online Doctor 100% cover, 6 visits per renewal year" / "Vhi Digital Health Services 12 combined visits per renewal year"

## ie_vhi_publicplus_care

### [93] network_model
- **Proposal: a: the quotes show both a network and a refund, which §6 calls `mixed`.**
- A: "mixed" | pages [1, 3] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"

### [94] coverage.diagnostics.cost_sharing
- **Proposal: b: the quote reads '100% cover 66% cover', which looks like two columns. §5 says use the first column, so no coinsurance. Check the PDF.**
- A: [{"kind": "excess", "money": 100.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 34.0, "basis": "unspecified"}] | pages [3] | "Direct pay MRI scan 100% cover 66% cover" / "Consultant & Diagnostic Benefits Section € 100 excess per renewal year"
- B: [{"kind": "excess", "money": 100.0, "basis": "per_year"}] | pages [3] | "€100 excess per renewal year"

## pt_ageas_medis_light_dental_empresas

### [95] tier_count
- **Proposal: human: A says 1 tier, B says 2. Count the tiers in the document.**
- A: 1 | pages [] | 
- B: 2 | pages [] | 

## pt_allianz_saude_empresas

### [96] coverage.outpatient_gp.limits
- **Proposal: a: the €1.000-to-7.500 € list is a set of options ('capitais variam conforme contratado' = `not_stated`, §4). B picked the lowest.**
- A: [{"money": 50.0, "basis": "per_visit"}] | pages [2] | "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"
- B: [{"money": 50.0, "basis": "per_visit"}, {"money": 1000.0, "basis": "per_year"}] | pages [1, 2] | "Assistência Ambulatória: 1.000€, 1.500€, 2.000€, 3.000€, 5.000€ ou 7.500€" / "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"

### [97] coverage.outpatient_specialist.limits
- **Proposal: a: same as [96].**
- A: [{"money": 50.0, "basis": "per_visit"}] | pages [2] | "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"
- B: [{"money": 50.0, "basis": "per_visit"}, {"money": 1000.0, "basis": "per_year"}] | pages [1, 2] | "Assistência Ambulatória: 1.000€, 1.500€, 2.000€, 3.000€, 5.000€ ou 7.500€" / "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"

## pt_mapfre_saude_empresas

### [98] tier_count
- **Proposal: human: A says 5 tiers, B says 4. Count the tiers in the document.**
- A: 5 | pages [] | 
- B: 4 | pages [] | 

## pt_mapfre_saude_individual

### [99] plan_name
- **Proposal: a: §1 labels the first tier with outpatient cover as standard. B's Opção 1 has outpatient only as an optional extra. Check the PDF.**
- A: "MAPFRE Saúde – Individual e Familiar (Opção 2)" | pages [] | 
- B: "MAPFRE Saúde – Individual e Familiar (Opção 1)" | pages [] | 

### [100] coverage.inpatient.limits
- **Proposal: a: follows [99].**
- A: [{"money": 50000.0, "basis": "unspecified"}] | pages [1] | "Base: € 50.000,00"
- B: [{"money": 15000.0, "basis": "per_year"}] | pages [1] | "Hospitalização (Internamento Hospitalar) - € 15.000,00"

### [101] coverage.outpatient_gp.status
- **Proposal: a: follows [99].**
- A: "covered" | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos)"
- B: "optional_addon" | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"

### [102] coverage.outpatient_gp.limits
- **Proposal: a: follows [99].**
- A: [{"money": 2500.0, "basis": "unspecified"}] | pages [1] | "Base: € 2.500,00"
- B: [{"money": 200.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"

### [103] coverage.outpatient_specialist.status
- **Proposal: a: follows [99].**
- A: "covered" | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos)"
- B: "optional_addon" | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"

### [104] coverage.outpatient_specialist.limits
- **Proposal: a: follows [99].**
- A: [{"money": 2500.0, "basis": "unspecified"}] | pages [1] | "Base: € 2.500,00"
- B: [{"money": 200.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"

### [105] coverage.diagnostics.status
- **Proposal: a: follows [99].**
- A: "covered" | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos)"
- B: "optional_addon" | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"

### [106] coverage.diagnostics.limits
- **Proposal: a: follows [99].**
- A: [{"money": 2500.0, "basis": "unspecified"}] | pages [1] | "Base: € 2.500,00"
- B: [{"money": 200.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"

## pt_medis_pme

### [107] coverage.mental_health.limits
- **Proposal: a: first row (psychiatric hospitalisation). B adds the psychology row and wrongly sets `per_day`/`per_visit`. A's `unspecified` fits §5.**
- A: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;"
- B: [{"max_count": 20, "basis": "per_day"}, {"max_count": 20, "basis": "per_visit"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;" / "Psicologia e Psicoterapia – 20 sessões;"

## pt_novobanco_saude_negocios

### [108] network_model
- **Proposal: a: the quotes show both a network and a refund, which §6 calls `mixed`.**
- A: "mixed" | pages [1] | "garantir às Pessoas Seguras as prestações convencionadas e as prestações indemnizatórias"
- B: "network" | pages [1] | "prestações convencionadas e as prestações indemnizatórias"

### [109] coverage.dental.limits
- **Proposal: a: first-row rule (1st year, €50). B lists all three years.**
- A: [{"money": 50.0, "basis": "per_year"}] | pages [1] | "limite 1ª anuidade 50 €"
- B: [{"money": 100.0, "basis": "per_year"}, {"money": 50.0, "basis": "per_year"}, {"money": 75.0, "basis": "per_year"}] | pages [1] | "limite 1ª anuidade 50 €" / "2ª anuidade 75€" / "3ª anuidade e seguintes 100 €"

