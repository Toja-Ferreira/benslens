# Disagreements: A = Claude, B = Local
After each `decision:` write `a`, `b`, or on one line {"value": <as in the schema>, "page": 1,
"quote": "..."}. A `status` decision on an excluded or not stated area takes that whole area.

## es_asisa_completa_pymes

### coverage.mental_health.limits
- A: [{"max_count": 20, "basis": "per_year"}] | pages [2] | "hasta 20 sesiones/anualidad de seguro, para el conjunto de patologías restantes cubiertas para esta prestación"
- B: [{"max_count": 40, "basis": "per_year"}] | pages [2] | "Psicoterapia: Hasta 40 sesiones/anualidad de seguro para trastornos alimentarios"
decision: a

### coverage.dental.status
- A: "covered" | pages [1] | "preparación al parto, estomatología, segunda opinión y medicina preventiva"
- B: "optional_addon" | pages [1] | "Seguro Dental: Asistencia dental conforme al cuadro de coberturas y franquicias"
decision: b

### coverage.therapies.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "limits": [{"max_count": 12, "basis": "per_year"}]} | pages [1] | "técnicas especiales de tratamiento (Cirugía Da Vinci con franquicia de 7.000 euros), podología"
decision: a

### exclusions.other
- A: true | pages [1] | "La cirugía del cambio de sexo, la cirugía bariátrica" / "asistencia prescrita y/o realizada por profesionales o centros no concertados por la entidad"
- B: false | pages [] | 
decision: a

### exclusions.alcohol_drugs
- A: false | pages [] | 
- B: true | pages [1] | "los ocurridos bajo la influencia de bebidas alcohólicas o estupefacientes"
decision: b

## es_asisa_proxima_pymes

### general_waiting_status
- A: "none" | pages [1] | "ASISA Próxima Pymes: sin carencias y con copagos."
- B: "not_stated" | pages [] | 
decision: a

### coverage.therapies.status
- A: "not_stated" | pages [] | 
- B: "covered" | pages [1] | "Técnicas especiales de tratamiento."
decision: a

### exclusions.other
- A: true | pages [1] | "cualquier asistencia prescrita y/o realizada por profesionales o centros no concertados por la entidad"
- B: false | pages [] | 
decision: a

### exclusions.compulsory_insurance
- A: false | pages [] | 
- B: true | pages [1] | "Accidentes laborales y del seguro obligatorio de vehículos a motor."
decision: b

## es_axa_complet_colectivos

### is_group_product
- A: null | pages [] | 
- B: true | pages [1] | "Documento de información sobre el producto de seguro Empresa: AXA Seguros Generales"
decision: a

### network_model
- A: "mixed" | pages [1] | "*Garantías cubiertas por Cuadro Médico y Reembolso." / "seguro de asistencia sanitaria por cuadro médico concertado"
- B: "network" | pages [1] | "seguro de asistencia sanitaria por cuadro médico concertado"
decision: a

### overall_limit_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: b

### general_waiting_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [2] | "Las siguientes prestaciones precisan del cumplimiento previo del siguiente periodo para disfrutar de la cobertura"
decision: a

### overall_annual_limit
- A: null | pages [] | 
- B: {"money": 30480.5, "basis": "per_year"} | pages [1] | "Sumas aseguradas Total Anual: Reembolso de gastos hasta 30.480,50 €"
decision: b

### general_waiting_period_days
- A: null | pages [] | 
- B: 180 | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Sesión Psicología ( con un límite de 20 sesiones)*"
- B: [{"max_count": 20, "basis": "per_year"}] | pages [1] | "Sesión Psicología ( con un límite de 20 sesiones)*"
decision: a

### coverage.overseas_emergency.limits.pages
- A: [2] | pages [2] | "el capital asegurado máximo es de 15.000€ por asegurado y año."
- B: [1] | pages [1] | "Asistencia en viaje (15.000 €)."
decision: a

## es_axa_premier_colectivos

### coverage.oncology.status
- A: "excluded" | pages [1] | "Los tratamientos de poliquimioterapia y/o radioterapia"
- B: "not_stated" | pages [] | 
decision: a

### exclusions.other
- A: true | pages [1] | "Los tratamientos de diálisis y hemodiálisis,"
- B: false | pages [] | 
decision: a

## es_cigna_salud_plena

### network_model
- A: "mixed" | pages [1, 2] | "Asistencia Sanitaria, con Cuadro Médico concertado" / "Reembolso en pediatría, ginecología, obstetricia y gastos farmacéuticos."
- B: "network" | pages [1] | "Cuadro Médico concertado y siendo todos los servicios prestados solo a través de el mismo"
decision: a

### coverage.telemedicine.status
- A: "not_stated" | pages [] | 
- B: "covered" | pages [2] | "orientación médica telefónica 24 h."
decision: a

## es_imq_azul

### general_waiting_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [1] | "para disfrutar de algunos servicios sanitarios tienen que transcurrir 6, 8, 12 o 18 meses"
decision: a

### general_waiting_period_days
- A: null | pages [] | 
- B: 180 | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 50, "basis": "per_year"}] | pages [2] | "hospitalización psiquiátrica están limitadas a 50 días por anualidad."
- B: [{"max_count": 20, "basis": "per_year"}] | pages [2] | "La psicoterapia, está limitada a 20 sesiones por anualidad."
decision: b

### exclusions.other
- A: true | pages [1] | "Interrupción voluntaria del embarazo." / "Asistencia al neonato si no es asegurado." / "Trasplante de órganos, tejidos, células, etc. (salvo lo expresamente incluido en el contrato)."
- B: false | pages [] | 
decision: a

## es_mgc_as_ideal

### general_waiting_status
- A: "none" | pages [2] | "La cobertura de las prestaciones se otorgará desde la fecha de entrada en vigor del contrato"
- B: "not_stated" | pages [] | 
decision: a

### coverage.mental_health.limits_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 90, "basis": "per_year"}] | pages [2] | "Hospitalización psiquiátrica: 90 días naturales al año."
- B: [] | pages [] | 
decision: a

### coverage.optical.status
- A: "excluded" | pages [2] | "Gafas, lentes de contacto y lentes intraoculares derivadas de la corrección quirúrgica de la presbicia."
- B: "covered" | pages [1] | "Tratamiento de las degeneraciones maculares oculares y la medicación utilizada al efecto."
decision: a

### coverage.pharmacy.status
- A: "excluded" | pages [1] | "Productos farmacéuticos no distribuidos ni administrados en régimen de hospitalización."
- B: "covered" | pages [1] | "gastos por medicación."
decision: a

### exclusions.experimental
- A: false | pages [] | 
- B: true | pages [1] | "Tratamientos que requieran la utilización de la cámara hiperbárica."
decision: a

## es_sanitas_mas_salud_familias_plus

### network_model
- A: "not_stated" | pages [] | 
- B: "network" | pages [2] | "Los servicios se prestan en todo el territorio español."
decision: a

### coverage.maternity.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "waiting_status": "stated", "waiting_period_days": 240} | pages [2] | "8 meses: Parto o cesárea."
decision: b

### coverage.mental_health.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "waiting_status": "stated", "limits": [{"max_count": 4, "basis": "per_visit"}, {"max_count": 20, "basis": "per_year"}], "waiting_period_days": 180} | pages [2] | "Psicología: máx. 4 consultas/mes y límite de 20 sesiones/persona/año."
decision: {"value": "covered", "page": 2, "quote": "Psicología: máx. 4 consultas/mes y límite de 20 sesiones/persona/año.", "area": {"limits": [{"money": null, "max_count": 4, "basis": "unspecified", "evidence": [{"page": 2, "quote": "Psicología: máx. 4 consultas/mes y límite de 20 sesiones/persona/año."}]}, {"money": null, "max_count": 20, "basis": "per_year", "evidence": [{"page": 2, "quote": "Psicología: máx. 4 consultas/mes y límite de 20 sesiones/persona/año."}]}]}}

### coverage.therapies.waiting_period_days
- A: 180 | pages [2] | "6 meses: Servicios de anatomía patológica,arteriografía digital, densitometría ósea, fisioterapia, láser, litotricia, logofoniatría, rehabilitación"
- B: 300 | pages [2] | "10 meses: Métodos terapéuticos."
decision: a

## ie_irishlife_4d_health_5

### network_model
- A: "not_stated" | pages [] | 
- B: "network" | pages [1] | "The hospitals and treatment centres covered on this plan are set out in List A"
decision: b

### overall_limit_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### general_excess_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### overall_annual_limit
- A: null | pages [] | 
- B: {"money": 4000.0, "basis": "per_year"} | pages [3] | "Maximum amount of outpatient benefits per member per policy year €4,000"
decision: a

### general_excess
- A: null | pages [] | 
- B: {"kind": "excess", "money": 10.0, "basis": "unspecified"} | pages [4] | "Individual Day-to-day excess €10"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "Consultants fees Covered"
- B: "stated" | pages [] | 
decision: {"value": "not_stated"}

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 100000.0, "basis": "per_event"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
decision: a

### coverage.inpatient.cost_sharing
- A: [{"kind": "copay_fixed", "money": 1500.0, "basis": "per_event"}] | pages [1] | "Covered subject to €1,500 co-payment on certain orthopaedic procedures"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}] | pages [1] | "Private room Covered subject to €50 excess per claim"
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [1] | "Day case Covered"
- B: "not_stated" | pages [] | 
decision: b

### coverage.day_case.cost_sharing_status
- A: "none" | pages [1] | "Day case Covered"
- B: "not_stated" | pages [] | 
decision: b

### coverage.outpatient_specialist.limits
- A: [{"money": 190.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [3] | "Consultant fees 75% up to €190 per visit" / "Maximum amount of outpatient benefits per member per policy year €4,000"
- B: [{"money": 190.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 75% up to €190 per visit"
decision: b

### coverage.diagnostics.limits_status
- A: "none" | pages [1] | "Inpatient scans Covered"
- B: "not_stated" | pages [] | 
decision: b

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [1] | "Inpatient scans Covered"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 1.0, "basis": "unspecified"}] | pages [3, 4] | "Pathology-cost of test 50% Covered" / "Individual excess €1"
decision: a

### coverage.emergency.limits
- A: [{"money": 50.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [3] | "Public A & E cover 50% up to €50 per visit" / "Maximum amount of outpatient benefits per member per policy year €4,000"
- B: [{"money": 50.0, "basis": "per_visit"}] | pages [3] | "Public A & E cover 50% up to €50 per visit"
decision: b

### coverage.maternity.limits
- A: [{"max_count": 3, "basis": "per_event"}] | pages [1] | "Public hospital cover for maternity 3 nights accommodation"
- B: [{"money": 4000.0, "basis": "per_event"}] | pages [1] | "Home birth Covered up to €4,000"
decision: a

### coverage.mental_health.status.pages
- A: [2] | pages [2] | "Not related to substance abuse 120 days"
- B: [4] | pages [4] | "Psychologist €25 x 10 visits"
decision: a

### coverage.mental_health.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 120, "basis": "unspecified"}] | pages [2] | "Not related to substance abuse 120 days"
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 10, "basis": "per_year"}] | pages [4] | "Psychologist €25 x 10 visits" / "Psychologist €25 x 10 visits"
decision: a

### coverage.mental_health.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4] | "Individual Day-to-day excess €10"
decision: a

### coverage.dental.limits
- A: [{"money": 4000.0, "basis": "per_year"}, {"money": 250.0, "basis": "unspecified"}] | pages [3] | "Emergency dental care Up to €250" / "Maximum amount of outpatient benefits per member per policy year €4,000"
- B: [{"money": 50.0, "basis": "per_year"}] | pages [4] | "Dentist Visits (Routine Treatment) 50% up to €50 per policy year"
decision: {"value": [{"money": {"amount": 250.0, "currency": "EUR"}, "max_count": null, "basis": "unspecified"}], "page": 3, "quote": "Emergency dental care Up to €250"}

### coverage.dental.cost_sharing
- A: [{"kind": "excess", "money": 1.0, "basis": "unspecified"}] | pages [3] | "Individual excess €1"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4] | "Dentist Visits (Routine Treatment) 50% up to €50 per policy year" / "Individual Day-to-day excess €10"
decision: a

### coverage.optical.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4] | "Optical (eye test and/or glasses/lenses combined) 50% up to €150 per policy year" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_year"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [4] | "Optical (eye test and/or glasses/lenses combined) 50% up to €150 per policy year" / "Individual Day-to-day excess €10"
decision: a

### coverage.therapies.limits
- A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 15, "basis": "unspecified"}] | pages [4] | "Physiotherapist or Physical therapist €40 x 15 visits" / "Physiotherapist or Physical therapist €40 x 15 visits"
- B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 15, "basis": "per_year"}] | pages [4] | "Physiotherapist or Physical therapist €40 x 15 visits" / "Physiotherapist or Physical therapist €40 x 15 visits"
decision: a

### coverage.pharmacy.limits
- A: [{"money": 20.0, "basis": "per_visit"}, {"max_count": 5, "basis": "unspecified"}] | pages [4] | "Prescriptions €20 x 5 prescriptions" / "Prescriptions €20 x 5 prescriptions"
- B: [{"money": 20.0, "basis": "per_visit"}, {"max_count": 5, "basis": "per_year"}] | pages [4] | "Prescriptions €20 x 5 prescriptions" / "Prescriptions €20 x 5 prescriptions"
decision: a

### coverage.oncology.status.pages
- A: [2] | pages [2] | "Oncotype DX Covered" / "Genetic Testing for Cancer Treatment Options - Foundation One CDx Covered"
- B: [3] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits"
decision: a

### coverage.oncology.limits_status
- A: "none" | pages [2] | "Oncotype DX Covered"
- B: "stated" | pages [] | 
decision: {"value": "not_stated"}

### coverage.oncology.cost_sharing_status
- A: "none" | pages [2] | "Oncotype DX Covered"
- B: "stated" | pages [] | 
decision: {"value": "not_stated"}

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 8, "basis": "per_year"}] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits" / "Psycho-oncology counselling 50% up to €25 x 8 visits"
decision: a

### coverage.oncology.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 1.0, "basis": "unspecified"}] | pages [3] | "Psycho-oncology counselling 50% up to €25 x 8 visits" / "Individual excess €1"
decision: a

### coverage.overseas_emergency.limits
- A: [{"money": 100000.0, "basis": "unspecified"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
- B: [{"money": 100000.0, "basis": "per_event"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
decision: a

### coverage.telemedicine.limits_status
- A: "none" | pages [3] | "Digital Doctor Unlimited."
- B: "not_stated" | pages [] | 
decision: a

## ie_irishlife_business_plan_extra

### network_model
- A: "not_stated" | pages [] | 
- B: "network" | pages [1] | "The hospitals and treatment centres covered on this plan are set out in List 1"
decision: b

### territorial_scope
- A: "not_stated" | pages [] | 
- B: "national" | pages [2] | "Elective Procedure abroad - for procedures that are not available in Ireland"
decision: a

### overall_limit_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### general_excess_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### overall_annual_limit
- A: null | pages [] | 
- B: {"money": 4000.0, "basis": "per_year"} | pages [3] | "Maximum limits per policy €4000"
decision: a

### general_excess
- A: null | pages [] | 
- B: {"kind": "excess", "money": 10.0, "basis": "unspecified"} | pages [3] | "Individual Day-to-day excess €10"
decision: a

### coverage.inpatient.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: b

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 100000.0, "basis": "per_event"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
decision: b

### coverage.inpatient.cost_sharing
- A: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}, {"kind": "copay_fixed", "money": 500.0, "basis": "per_event"}] | pages [1] | "Covered subject to €75 excess per claim" / "€500 co-payment on certain orthopaedic procedures"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}, {"kind": "excess", "money": 500.0, "basis": "per_claim"}, {"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Covered subject to €75 excess per claim" / "Mater Private and Blackrock Clinic 45% cover subject to €500 excess per claim." / "Covered subject to €50 excess per claim"
decision: a

### coverage.day_case.cost_sharing
- A: [{"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Covered subject to €75 excess per claim"
- B: [{"kind": "excess", "money": 50.0, "basis": "per_claim"}, {"kind": "excess", "money": 75.0, "basis": "per_claim"}] | pages [1] | "Day Case Covered Covered subject to €75 excess per claim" / "Covered subject to €50 excess per claim"
decision: a

### coverage.outpatient_gp.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "GP Visits 50% up to €30 x 25 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "per_year"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "GP Visits 50% up to €30 x 25 visits"
decision: a

### coverage.outpatient_gp.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "GP Visits 50% up to €30 x 25 visits"
decision: a

### coverage.outpatient_specialist.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Consultant fees 50% up to €70 per visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Consultant fees 50% up to €70 per visit"
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [2] | "Out-patient Benefits not subject to excess"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [4] | "Pathology: Cost of test 50% Cover"
decision: a

### coverage.emergency.cost_sharing_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.emergency.limits
- A: [{"money": 66.0, "basis": "per_visit"}, {"max_count": 2, "basis": "unspecified"}] | pages [3] | "Public A&E Cover €66 x 2 visits" / "Public A&E Cover €66 x 2 visits"
- B: [{"money": 66.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}] | pages [3] | "Public A&E Cover €66 x 2 visits" / "Public A&E Cover €66 x 2 visits"
decision: a

### coverage.emergency.cost_sharing
- A: [{"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Individual Day-to-day excess €10"
- B: [] | pages [] | 
decision: a

### coverage.maternity.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: b

### coverage.maternity.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [] | pages [] | 
- B: [{"money": 250.0, "basis": "per_event"}, {"money": 3450.0, "basis": "per_event"}] | pages [1, 3] | "Grant-in-aid amount Covered up to €3,450" / "Pre/Post natal medical expenses 50% up to €250"
decision: {"value": [{"money": null, "max_count": 3, "basis": "per_event"}], "page": 1, "quote": "maternity 3 nights accommodation"}

### coverage.maternity.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [3] | "Pre/Post natal medical expenses 50% up to €250"
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 150, "basis": "unspecified"}] | pages [2] | "Not related to substance abuse 150 days"
- B: [{"max_count": 150, "basis": "per_year"}] | pages [2] | "Psychiatric Treatment Not related to substance abuse 150 days"
decision: a

### coverage.dental.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Dentist Visits 50% up to €30 x 25 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 25, "basis": "per_year"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Dentist Visits 50% up to €30 x 25 visits"
decision: a

### coverage.dental.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Dentist Visits 50% up to €30 x 25 visits"
decision: a

### coverage.optical.limits
- A: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 1, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 1, "basis": "per_year"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"
decision: a

### coverage.optical.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Optical (eye test and/or glasses/lenses combined) 50% up to €25 x 1 visit"
decision: a

### coverage.therapies.limits
- A: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 29, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"
- B: [{"money": 30.0, "basis": "per_visit"}, {"max_count": 29, "basis": "per_year"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"
decision: a

### coverage.therapies.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [3] | "Physiotherapist or Physical therapist 50% up to €30 x 29 visits"
decision: a

### coverage.pharmacy.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}, {"kind": "excess", "money": 10.0, "basis": "unspecified"}] | pages [3] | "Prescriptions 50% up to €25 per annum" / "Individual Day-to-day excess €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_year"}] | pages [3] | "Prescriptions 50% up to €25 per annum"
decision: a

### coverage.overseas_emergency.limits
- A: [{"money": 100000.0, "basis": "unspecified"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
- B: [{"money": 100000.0, "basis": "per_event"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €100,000"
decision: a

### coverage.telemedicine.limits_status
- A: "none" | pages [2] | "Digital Doctor Unlimited"
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.cost_sharing_status
- A: "none" | pages [2] | "Out-patient Benefits not subject to excess"
- B: "not_stated" | pages [] | 
decision: a

## ie_irishlife_first_cover

### network_model
- A: "not_stated" | pages [] | 
- B: "network" | pages [1] | "The hospitals and treatment centres covered on this plan are set out in List 1"
decision: b

### coverage.outpatient_gp.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "cost_sharing_status": "stated", "limits": [{"money": 1000.0, "basis": "per_year"}], "cost_sharing": [{"kind": "excess", "money": 200.0, "basis": "per_claim"}]} | pages [2] | "Nurse on call Covered"
decision: a

### coverage.outpatient_specialist.limits
- A: [{"money": 50.0, "basis": "per_visit"}] | pages [2] | "Consultant fees €50 per visit"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [2] | "Maximum amount of outpatient benefits per member per policy year €1000"
decision: a

### coverage.outpatient_specialist.cost_sharing
- A: [{"kind": "excess", "money": 200.0, "basis": "unspecified"}] | pages [2] | "Outpatient excess per person €200"
- B: [{"kind": "excess", "money": 200.0, "basis": "per_claim"}, {"kind": "copay_fixed", "money": 50.0, "basis": "per_visit"}] | pages [2] | "Outpatient excess per person €200" / "Consultant fees €50 per visit"
decision: a

### coverage.diagnostics.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.limits
- A: [] | pages [] | 
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [2] | "Maximum amount of outpatient benefits per member per policy year €1000"
decision: a

### coverage.diagnostics.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [2] | "Pathology: Cost of test 50% Cover"
- B: [{"kind": "excess", "money": 200.0, "basis": "per_claim"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Outpatient excess per person €200" / "Pathology: Cost of test 50% Cover"
decision: a

### coverage.emergency.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "cost_sharing_status": "stated", "limits": [{"money": 1000.0, "basis": "per_year"}], "cost_sharing": [{"kind": "excess", "money": 200.0, "basis": "per_claim"}]} | pages [2] | "Nurse on call Covered"
decision: a

### coverage.maternity.limits
- A: [{"money": 400.0, "basis": "unspecified"}] | pages [1] | "Public hospital cover for maternity €400 public hospital only"
- B: [{"money": 400.0, "basis": "per_event"}] | pages [1] | "Public hospital cover for maternity €400 public hospital only"
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 100, "basis": "unspecified"}] | pages [1] | "Not related to substance abuse 100 days"
- B: [{"max_count": 100, "basis": "per_event"}] | pages [1] | "Not related to substance abuse 100 days"
decision: a

### coverage.dental.limits
- A: [{"money": 250.0, "basis": "unspecified"}] | pages [2] | "Emergency Dental Care €250"
- B: [{"money": 250.0, "basis": "per_event"}] | pages [2] | "Emergency Dental Care €250"
decision: a

### coverage.dental.cost_sharing
- A: [{"kind": "excess", "money": 200.0, "basis": "unspecified"}] | pages [2] | "Outpatient excess per person €200"
- B: [{"kind": "excess", "money": 200.0, "basis": "per_claim"}] | pages [2] | "Outpatient excess per person €200"
decision: a

### coverage.therapies.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "cost_sharing_status": "stated", "limits": [{"money": 50.0, "basis": "per_visit"}, {"max_count": 5, "basis": "per_year"}], "cost_sharing": [{"kind": "excess", "money": 200.0, "basis": "per_claim"}]} | pages [2] | "Manual Lymph Drainage €50 x 5 visits"
decision: a

### coverage.overseas_emergency.limits
- A: [{"money": 55000.0, "basis": "unspecified"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €55,000"
- B: [{"money": 55000.0, "basis": "per_event"}] | pages [1] | "Hospital bill for inpatient treatment Covered up to €55,000"
decision: a

### coverage.telemedicine.limits_status
- A: "none" | pages [2] | "Digital Doctor Unlimited."
- B: "not_stated" | pages [] | 
decision: a

## ie_laya_companycare_advanced

### insurer
- A: "AXA Insurance dac (laya healthcare)" | pages [] | 
- B: "AXA Insurance dac" | pages [] | 
decision: b

### network_model
- A: "mixed" | pages [2, 3] | "You are covered in laya healthcare participating hospitals" / "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres" / "Refund for the amount shown for approved appliances on laya healthcare appliance list"
- B: "network" | pages [3] | "covered in laya healthcare participating hospitals, on the island of Ireland"
decision: a

### overall_limit_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### general_excess_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### overall_annual_limit
- A: null | pages [] | 
- B: {"money": 7650.0, "basis": "per_year"} | pages [2] | "Out-patient limit: €7,650"
decision: a

### general_excess
- A: null | pages [] | 
- B: {"kind": "excess", "money": 1.0, "basis": "per_year"} | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.cost_sharing_status
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 3750.0, "basis": "per_year"}] | pages [1] | "up to €3,750 per year towards homebirth costs"
decision: a

### coverage.inpatient.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [1] | "Day-case/Out-patient surgical: Full cover, including Beacon Hospital"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.cost_sharing_status
- A: "none" | pages [1] | "Day-case/Out-patient surgical: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 
decision: a

### coverage.day_case.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.diagnostics.limits_status
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.limits
- A: [] | pages [] | 
- B: [{"money": 150.0, "basis": "per_visit"}, {"money": 1000.0, "basis": "per_year"}] | pages [2] | "Radiologist fees (professional fees): Up to €150 per scan in hospitals & approved diagnostic centres" / "Pathologist fees (professional fees): Up to €150 per test in hospitals & approved diagnostic centres" / "Radiology diagnostic test (technical fees): 100% of costs up to €1,000 combined per year"
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.maternity.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [{"money": 3750.0, "basis": "per_year"}] | pages [1] | "up to €3,750 per year towards homebirth costs"
- B: [{"money": 2500.0, "basis": "per_event"}, {"money": 3750.0, "basis": "per_year"}] | pages [1] | "up to €3,750 per year towards homebirth costs" / "Maternity out-patient consultations (subject to annual out-patient excess): Up to €2,500 per pregnancy"
decision: {"value": [{"money": {"amount": 3750}, "basis": "per_year"}, {"max_count": 3, "basis": "unspecified"}], "page": 1, "quote": "cover for 3 nights in a public hospital or up to €3,750 per year"}

### coverage.maternity.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.mental_health.cost_sharing_status
- A: "none" | pages [1] | "Psychiatric treatment: Full cover"
- B: "stated" | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 100, "basis": "per_year"}] | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year"
- B: [{"max_count": 100, "basis": "per_year"}, {"max_count": 91, "basis": "per_year"}] | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year" / "Drug, Alcohol, Gambling & substance abuse: Full cover up to 91 days every 5 years"
decision: a

### coverage.mental_health.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.optical.cost_sharing_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.optical.limits
- A: [{"money": 500.0, "basis": "per_year"}] | pages [2] | "Optical: Up to €500 per year"
- B: [{"money": 200.0, "basis": "lifetime"}, {"money": 500.0, "basis": "per_year"}] | pages [2] | "Optical: Up to €500 per year" / "Laser Eye Surgery: Up to €200 per eye - payable once per lifetime"
decision: a

### coverage.optical.cost_sharing
- A: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
- B: [] | pages [] | 
decision: a

### coverage.pharmacy.limits
- A: [{"money": 80.0, "basis": "per_year"}] | pages [2] | "Prescription costs: Up to €80 per month"
- B: [{"money": 80.0, "basis": "per_day"}] | pages [2] | "Prescription costs: Up to €80 per month"
decision: {"value": [{"money": {"amount": 80.0, "currency": "EUR"}, "max_count": null, "basis": "unspecified"}], "page": 2, "quote": "Prescription costs: Up to €80 per month"}

### coverage.pharmacy.cost_sharing
- A: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "Pharmacist visits: 75% of costs up to €30 per visit"
decision: a

### coverage.oncology.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 450.0, "basis": "per_year"}, {"money": 500.0, "basis": "per_year"}] | pages [1] | "Manual lymph drainage: Up to €500 per year" / "Medical tattooing : Up to €450 per year"
decision: a

### coverage.oncology.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 1.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €1"
decision: a

### coverage.telemedicine.cost_sharing_status
- A: "none" | pages [1] | "GPlive (online GP consultation): Full cover"
- B: "not_stated" | pages [] | 
decision: a

## ie_laya_companycare_plus

### network_model
- A: "mixed" | pages [1, 3] | "You are covered in laya healthcare participating hospitals" / "Sleeping caps: Full refund for 1 sleeping cap per membership year"
- B: "network" | pages [3] | "covered in laya healthcare participating hospitals, on the island of Ireland"
decision: a

### overall_limit_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### general_excess_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### overall_annual_limit
- A: null | pages [] | 
- B: {"money": 7650.0, "basis": "per_year"} | pages [2] | "Out-patient limit: €7,650"
decision: a

### general_excess
- A: null | pages [] | 
- B: {"kind": "excess", "money": 10.0, "basis": "per_year"} | pages [2] | "Annual out-patient excess: €10"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.cost_sharing_status
- A: "none" | pages [1] | "Semi-private: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 3500.0, "basis": "per_year"}] | pages [1] | "up to €3,500 per year"
decision: a

### coverage.inpatient.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 250.0, "basis": "per_day"}] | pages [1] | "€250 shortfall per night in Blackrock Clinic & Mater Private Dublin"
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [1] | "Day-case/Out-patient surgical: Full cover, including Beacon Hospital"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.cost_sharing_status
- A: "none" | pages [1] | "Day-case/Out-patient surgical: Full cover, including Beacon Hospital"
- B: "stated" | pages [] | 
decision: a

### coverage.day_case.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 250.0, "basis": "per_day"}] | pages [1] | "€250 shortfall per night in Blackrock Clinic & Mater Private Dublin"
decision: a

### coverage.outpatient_gp.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "GP/Nurse visits: 75% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "GP/Nurse visits: 75% of costs"
decision: a

### coverage.outpatient_specialist.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "Consultant visits: 75% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "Consultant visits: 75% of costs"
decision: a

### coverage.diagnostics.limits_status
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: "not_stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [2] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Radiology diagnostic test (technical fees): 50% of costs"
decision: a

### coverage.emergency.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "Hospital casualty charge: 50% of costs up to €50 per visit" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Hospital casualty charge: 50% of costs up to €50 per visit"
decision: a

### coverage.maternity.cost_sharing_status
- A: "none" | pages [1] | "Full cover for 3 nights in a public hospital"
- B: "not_stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [{"money": 3500.0, "basis": "per_year"}, {"max_count": 3, "basis": "unspecified"}] | pages [1] | "Full cover for 3 nights in a public hospital" / "Full cover for 3 nights in a public hospital or up to €3,500 per year"
- B: [{"money": 600.0, "basis": "per_event"}, {"money": 3500.0, "basis": "per_year"}] | pages [1] | "up to €3,500 per year" / "Maternity out-patient consultations (subject to annual out-patient excess): Up to €600 per pregnancy"
decision: a

### coverage.mental_health.cost_sharing_status
- A: "none" | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year"
- B: "not_stated" | pages [] | 
decision: a

### coverage.dental.cost_sharing
- A: [{"kind": "excess", "money": 10.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [2] | "Routine dental: 50% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Routine dental: 50% of costs up to €300 per year"
decision: a

### coverage.optical.cost_sharing
- A: [{"kind": "excess", "money": 10.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "unspecified"}] | pages [2] | "Optical: 50% of costs" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [2] | "Optical: 50% of costs up to €150 per year"
decision: a

### coverage.therapies.cost_sharing
- A: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [2] | "Physiotherapy: 75% of costs - 25 visits per year" / "Annual out-patient excess: €10"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [2] | "Physiotherapy: 75% of costs - 25 visits per year"
decision: a

### coverage.pharmacy.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "cost_sharing_status": "stated", "limits": [{"money": 30.0, "basis": "per_visit"}], "cost_sharing": [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}]} | pages [2] | "Pharmacist visits: 75% of costs up to €30 per visit"
decision: a

### coverage.oncology.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 500.0, "basis": "per_year"}] | pages [1] | "Manual lymph drainage: Up to €500 per year"
decision: a

### coverage.telemedicine.limits_status
- A: "none" | pages [1] | "Full cover - unlimited consultations"
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.cost_sharing_status
- A: "none" | pages [1] | "GPlive (online GP consultation): Full cover"
- B: "not_stated" | pages [] | 
decision: a

## ie_laya_companyhealth

### overall_limit_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### general_excess_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### overall_annual_limit
- A: null | pages [] | 
- B: {"money": 6400.0, "basis": "per_year"} | pages [2] | "Out-patient limit: €6,400"
decision: a

### general_excess
- A: null | pages [] | 
- B: {"kind": "excess", "money": 150.0, "basis": "per_year"} | pages [2] | "Annual out-patient excess: €150"
decision: a

### coverage.inpatient.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 255.0, "basis": "per_day"}, {"money": 55.0, "basis": "per_day"}, {"money": 600.0, "basis": "per_day"}] | pages [1] | "Private: €55 shortfall per night" / "Private: €255 shortfall per night" / "Private: €600 shortfall per night"
decision: a

### coverage.inpatient.cost_sharing
- A: [{"kind": "copay_fixed", "money": 255.0, "basis": "per_day"}] | pages [1] | "Semi-private: €255 shortfall per night"
- B: [{"kind": "excess", "money": 255.0, "basis": "per_day"}, {"kind": "excess", "money": 55.0, "basis": "per_day"}, {"kind": "excess", "money": 600.0, "basis": "per_day"}] | pages [1] | "Private: €55 shortfall per night" / "Private: €255 shortfall per night" / "Private: €600 shortfall per night"
decision: a

### coverage.day_case.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.day_case.limits
- A: [] | pages [] | 
- B: [{"money": 255.0, "basis": "per_day"}, {"money": 600.0, "basis": "per_day"}] | pages [1] | "Day-case/Out-patient surgical: €255 shortfall per day" / "Day-case/Out-patient surgical: €600 shortfall per day"
decision: a

### coverage.day_case.cost_sharing
- A: [{"kind": "copay_fixed", "money": 255.0, "basis": "per_day"}] | pages [1] | "Day-case/Out-patient surgical: €255 shortfall per day"
- B: [{"kind": "excess", "money": 255.0, "basis": "per_day"}, {"kind": "excess", "money": 600.0, "basis": "per_day"}] | pages [1] | "Day-case/Out-patient surgical: €255 shortfall per day" / "Day-case/Out-patient surgical: €600 shortfall per day"
decision: a

### coverage.diagnostics.status.pages
- A: [1] | pages [1] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: [2] | pages [2] | "Radiologist fees (professional fees): Full cover in hospitals & approved diagnostic centres"
decision: a

### coverage.diagnostics.limits_status
- A: "none" | pages [1] | "Direct payment MRI, CT & PET scans: Full cover in approved direct payment centres"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: {"value": "none", "page": 1, "quote": "Direct payment MRI, CT & PET scans: Full cover"}

### coverage.diagnostics.limits
- A: [] | pages [] | 
- B: [{"money": 20.0, "basis": "per_visit"}] | pages [2] | "Pathologist fees (professional fees): Up to €20 per test in hospitals & approved diagnostic centres"
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €150"
decision: a

### coverage.maternity.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [{"max_count": 3, "basis": "per_event"}, {"money": 3000.0, "basis": "per_year"}] | pages [1] | "Full cover for 3 nights in a public hospital" / "up to €3,000 per year towards homebirth costs"
- B: [{"money": 250.0, "basis": "per_event"}, {"money": 3000.0, "basis": "per_year"}] | pages [1] | "up to €3,000 per year towards homebirth costs" / "Maternity out-patient consultations (subject to annual out-patient excess): Up to €250 per pregnancy"
decision: a

### coverage.maternity.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €150"
decision: a

### coverage.mental_health.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 100, "basis": "per_year"}] | pages [1] | "Psychiatric treatment: Full cover up to 100 days per calendar year"
- B: [{"money": 20.0, "basis": "per_visit"}, {"max_count": 100, "basis": "per_year"}, {"max_count": 8, "basis": "per_year"}] | pages [1, 2] | "Psychiatric treatment: Full cover up to 100 days per calendar year" / "Adult Counselling-Psychologists : Up to €20 per visit - 8 visits per year" / "Adult Counselling-Psychologists : Up to €20 per visit - 8 visits per year"
decision: a

### coverage.mental_health.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €150"
decision: a

### coverage.dental.limits
- A: [{"money": 25.0, "basis": "per_year"}] | pages [2] | "Routine dental: Up to €25 per year"
- B: [{"money": 510.0, "basis": "per_event"}, {"money": 25.0, "basis": "per_year"}] | pages [2] | "Routine dental: Up to €25 per year" / "Emergency dental: Up to €510 per accident"
decision: a

### coverage.pharmacy.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "cost_sharing_status": "stated", "limits": [{"money": 20.0, "basis": "per_visit"}], "cost_sharing": [{"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}]} | pages [2] | "Pharmacist visits: 50% of costs up to €20 per visit"
decision: a

### coverage.oncology.limits_status
- A: "none" | pages [1] | "Breast prosthesis or hairpiece (following cancer treatment): Full cover for both"
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.cost_sharing_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 500.0, "basis": "per_year"}, {"money": 60.0, "basis": "per_year"}] | pages [1] | "Manual lymph drainage: Up to €500 per year" / "Medical tattooing : Up to €60 per year"
decision: a

### coverage.oncology.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 150.0, "basis": "per_year"}] | pages [2] | "Annual out-patient excess: €150"
decision: a

### coverage.telemedicine.limits_status
- A: "none" | pages [1] | "GPlive (online GP consultation): Full cover - unlimited consultations"
- B: "not_stated" | pages [] | 
decision: a

## ie_vhi_company_plan

### network_model
- A: "mixed" | pages [1, 5] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"
decision: a

### territorial_scope
- A: "not_stated" | pages [] | 
- B: "national" | pages [5] | "Cover Outside Ireland Section"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "100% cover, €75 excess per claim"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [1] | "100% cover, €75 excess per claim"
- B: "not_stated" | pages [] | 
decision: a

### coverage.outpatient_gp.limits_status
- A: "none" | pages [7] | "Vhi 360 - Primary care practitioners 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.diagnostics.limits_status
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 125.0, "basis": "per_claim"}, {"kind": "coinsurance", "member_pct": 50.0, "basis": "per_visit"}] | pages [5, 6] | "Pay & claim back MRI scan 100% cover, €125 excess per scan" / "Pathology / Blood tests - Consultant Pathologist fees 50% cover"
decision: a

### coverage.emergency.status
- A: "not_stated" | pages [] | 
- B: "covered" | pages [5] | "Emergency treatment abroad up to €100,000 per calendar year"
decision: a

### coverage.maternity.cost_sharing_status
- A: "none" | pages [4] | "100% cover, 3 in-patient days per pregnancy"
- B: "not_stated" | pages [] | 
decision: a

### coverage.therapies.limits_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.therapies.cost_sharing_status
- A: "none" | pages [7] | "Vhi Online Speech & Language Therapy 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.therapies.limits
- A: [{"max_count": 12, "basis": "per_year"}] | pages [7] | "12 combined visits per renewal year"
- B: [] | pages [] | 
decision: a

### coverage.oncology.status.pages
- A: [1] | pages [1] | "Radiotherapy & Chemotherapy"
- B: [5] | pages [5] | "Cancer Support Benefits Section"
decision: a

### coverage.oncology.limits_status
- A: "none" | pages [1] | "Private accommodation 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.oncology.cost_sharing_status
- A: "none" | pages [1] | "Hospital excesses are payable by the member except for certain cancer treatments"
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.limits_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.cost_sharing_status
- A: "none" | pages [7] | "Vhi Online Speech & Language Therapy 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.limits
- A: [{"max_count": 12, "basis": "per_year"}] | pages [7] | "12 combined visits per renewal year"
- B: [] | pages [] | 
decision: a

## ie_vhi_company_plan_extra_l2

### network_model
- A: "mixed" | pages [1, 6] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"
decision: a

### territorial_scope
- A: "not_stated" | pages [] | 
- B: "national" | pages [6] | "Cover Outside Ireland Section"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "Day care; Side room 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.inpatient.cost_sharing_status
- A: "none" | pages [1] | "Day care; Side room 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.status.pages
- A: [3] | pages [3] | "Day Hospitals & Centres Section General Procedures"
- B: [1] | pages [1] | "Day care;"
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [3] | "Side room 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.cost_sharing_status
- A: "none" | pages [3] | "Side room 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.outpatient_gp.limits
- A: [{"money": 60.0, "basis": "per_visit"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "General practitioner 75% cover, up to €60 per visit" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 60.0, "basis": "per_visit"}] | pages [7] | "General practitioner 75% cover, up to €60 per visit"
decision: b

### coverage.diagnostics.limits_status
- A: "none" | pages [6] | "Direct pay MRI scan 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [6] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}, {"kind": "excess", "money": 10.0, "basis": "per_year"}] | pages [7] | "Pathology / Blood tests - Consultant Pathologist fees 2 75% cover" / "€4,000 per renewal year; €10 excess per renewal year"
decision: a

### coverage.emergency.limits
- A: [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "Accident & emergency cover (Public Hospitals only) up to €75 per visit" / "up to €75 per visit; 2 visits per renewal year" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 75.0, "basis": "per_visit"}, {"max_count": 2, "basis": "per_year"}] | pages [7] | "Accident & emergency cover (Public Hospitals only) up to €75 per visit; 2 visits per renewal year" / "Accident & emergency cover (Public Hospitals only) up to €75 per visit; 2 visits per renewal year"
decision: b

### coverage.maternity.cost_sharing_status
- A: "none" | pages [4] | "100% cover, 3 in-patient days per pregnancy"
- B: "stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [{"max_count": 3, "basis": "per_event"}] | pages [4] | "100% cover, 3 in-patient days per pregnancy"
- B: [{"money": 3500.0, "basis": "per_event"}, {"money": 500.0, "basis": "per_event"}] | pages [4] | "Home birth benefit up to €3,500 per pregnancy" / "Pre- & post-natal care (combined visits) up to €500 per pregnancy"
decision: a

### coverage.maternity.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [4] | "75% cover"
decision: a

### coverage.mental_health.cost_sharing_status
- A: "none" | pages [3] | "Approved day-care programmes2- 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.dental.limits
- A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "Dental practitioner up to €40 per visit" / "Dental practitioner up to €40 per visit; 12 visits per renewal year" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}] | pages [7] | "Dental practitioner up to €40 per visit; 12 visits per renewal year" / "Dental practitioner up to €40 per visit; 12 visits per renewal year"
decision: b

### coverage.optical.limits
- A: [{"money": 150.0, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7, 8] | "Glasses & Contact lenses 75% cover, up to €150 per 24 month period" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 150.0, "basis": "per_year"}, {"money": 30.0, "basis": "per_year"}] | pages [8] | "Eye test up to €30 per 24 month period" / "Glasses & Contact lenses 75% cover, up to €150 per 24 month period"
decision: {"value": [{"money": {"amount": 30.0, "currency": "EUR"}, "max_count": null, "basis": "per_year"}], "page": 8, "quote": "Eye test up to €30 per 24 month period"}

### coverage.optical.cost_sharing
- A: [{"kind": "excess", "money": 10.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 25.0, "basis": "unspecified"}] | pages [7, 8] | "Glasses & Contact lenses 75% cover" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"kind": "coinsurance", "member_pct": 25.0, "basis": "per_visit"}] | pages [8] | "Glasses & Contact lenses 75% cover, up to €150 per 24 month period"
decision: a

### coverage.therapies.limits
- A: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}, {"money": 4000.0, "basis": "per_year"}] | pages [7] | "Physiotherapist / Physical therapist up to €40 per visit" / "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year" / "€4,000 per renewal year; €10 excess per renewal year"
- B: [{"money": 40.0, "basis": "per_visit"}, {"max_count": 12, "basis": "per_year"}] | pages [7] | "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year" / "Physiotherapist / Physical therapist up to €40 per visit; 12 visits per renewal year"
decision: b

### coverage.oncology.status.pages
- A: [1] | pages [1] | "Radiotherapy & Chemotherapy"
- B: [5] | pages [5] | "Cancer Support Benefits Section"
decision: a

### coverage.oncology.limits_status
- A: "none" | pages [1] | "Private accommodation 100% cover 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.oncology.cost_sharing_status
- A: "none" | pages [1] | "Private accommodation 100% cover 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.cost_sharing_status
- A: "none" | pages [8] | "Vhi Online Physiotherapy; Vhi Online Dietitian; Vhi Online Speech & Language Therapy 100% cover"
- B: "not_stated" | pages [] | 
decision: a

## ie_vhi_enhancedcare_350

### insurer
- A: "Vhi Healthcare" | pages [] | 
- B: "Vhi" | pages [] | 
decision: a

### network_model
- A: "mixed" | pages [1, 5] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"
decision: a

### territorial_scope
- A: "not_stated" | pages [] | 
- B: "national" | pages [5] | "Cover Outside Ireland Section"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"
- B: "not_stated" | pages [] | 
decision: a

### coverage.inpatient.cost_sharing
- A: [{"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [1] | "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"
- B: [{"kind": "excess", "money": 175.0, "basis": "per_claim"}, {"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [1] | "Side room 100% cover 100% cover, €175 excess per claim" / "Semi-private accommodation 100% cover 100% cover, €350 excess per claim"
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [1] | "Day care; Side room 100% cover 100% cover, €175 excess per claim"
- B: "not_stated" | pages [] | 
decision: a

### coverage.outpatient_gp.limits_status
- A: "none" | pages [7] | "Vhi 360 - Primary care practitioners 100% cover, €25 excess per visit"
- B: "stated" | pages [] | 
decision: a

### coverage.outpatient_gp.limits
- A: [] | pages [] | 
- B: [{"max_count": 4, "basis": "per_event"}] | pages [7] | "Vhi 360 - Personalised follow-up package 100% cover, 4 visits per referral"
decision: a

### coverage.diagnostics.limits_status
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.cost_sharing_status
- A: "none" | pages [5] | "Direct pay MRI scan 100% cover 100% cover"
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.limits
- A: [] | pages [] | 
- B: [{"money": 40.0, "basis": "per_event"}, {"money": 60.0, "basis": "per_event"}] | pages [6] | "Pathology / Blood tests - Consultant Pathologist fees up to €60 per referral" / "Pathology / Blood tests - technical charges up to €40 per referral" / "Radiology / X-rays & scans - Consultant Radiologist fees up to €60 per procedure"
decision: a

### coverage.diagnostics.cost_sharing
- A: [] | pages [] | 
- B: [{"kind": "excess", "money": 125.0, "basis": "per_event"}, {"kind": "excess", "money": 100.0, "basis": "per_year"}] | pages [5, 6] | "Consultant & Diagnostic Benefits Section €100 excess per renewal year" / "Pay & claim back MRI scan 100% cover, €125 excess per scan"
decision: a

### coverage.maternity.cost_sharing_status
- A: "none" | pages [3] | "100% cover, 3 in-patient days per pregnancy"
- B: "not_stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [{"max_count": 3, "basis": "per_event"}] | pages [3] | "100% cover, 3 in-patient days per pregnancy"
- B: [{"max_count": 3, "basis": "per_event"}, {"money": 250.0, "basis": "per_event"}, {"money": 2500.0, "basis": "per_event"}, {"money": 300.0, "basis": "per_event"}, {"money": 600.0, "basis": "per_event"}, {"money": 100.0, "basis": "per_year"}, {"money": 500.0, "basis": "per_year"}] | pages [3] | "In-patient maternity hospital stay (for normal confinement) 100% cover, 3 in-patient days per pregnancy" / "Home birth benefit up to €2,500 per pregnancy" / "Post-natal home nursing following 1 nights stay up to €600 per pregnancy"
decision: a

### coverage.mental_health.cost_sharing
- A: [{"kind": "excess", "money": 175.0, "basis": "per_claim"}] | pages [2] | "Approved day-care programmes2 - 100% cover, €175 excess per claim"
- B: [{"kind": "excess", "money": 175.0, "basis": "per_claim"}, {"kind": "excess", "money": 350.0, "basis": "per_claim"}] | pages [2] | "Approved day-care programmes 2 - 100% cover, €175 excess per claim" / "In-patient 100% cover 100% cover, €350 excess per claim"
decision: a

### coverage.therapies.cost_sharing_status
- A: "none" | pages [6] | "Vhi Online Speech & Language Therapy 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.therapies.limits
- A: [{"max_count": 12, "basis": "per_year"}] | pages [6] | "12 combined visits per renewal year"
- B: [{"money": 25.0, "basis": "per_visit"}, {"max_count": 6, "basis": "per_year"}] | pages [6] | "6 combined visits per renewal year" / "Acupuncturist; Dietitian up to €25 per visit"
decision: a

### coverage.oncology.status.pages
- A: [1] | pages [1] | "Radiotherapy & Chemotherapy"
- B: [4] | pages [4] | "Cancer Support Benefits Section"
decision: a

### coverage.oncology.limits_status
- A: "none" | pages [1] | "Semi-private accommodation; Private accommodation 100% cover 100% cover"
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.cost_sharing_status
- A: "none" | pages [1] | "Semi-private accommodation; Private accommodation 100% cover 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 100.0, "basis": "per_event"}, {"money": 125.0, "basis": "per_visit"}, {"money": 60.0, "basis": "per_year"}] | pages [4] | "Initial visit for genetic testing for cancer up to €125 per visit" / "Cancer care support - accommodation, travel & parking costs up to €100 per treatment" / "Medical tattooing (eyebrow & areola) for cancer patients up to €60 per renewal year"
decision: a

### coverage.telemedicine.cost_sharing_status
- A: "none" | pages [6] | "Vhi Online Doctor 100% cover, 6 visits per renewal year"
- B: "not_stated" | pages [] | 
decision: a

### coverage.telemedicine.limits
- A: [{"max_count": 6, "basis": "per_year"}] | pages [6] | "Vhi Online Doctor 100% cover, 6 visits per renewal year"
- B: [{"max_count": 12, "basis": "per_year"}, {"max_count": 6, "basis": "per_year"}] | pages [6] | "Vhi Online Doctor 100% cover, 6 visits per renewal year" / "Vhi Digital Health Services 12 combined visits per renewal year"
decision: a

## ie_vhi_publicplus_care

### network_model
- A: "mixed" | pages [1, 3] | "Directory of Approved Medical Facilities" / "Pay & claim back MRI scan"
- B: "network" | pages [1] | "Directory of Approved Medical Facilities"
decision: a

### territorial_scope
- A: "not_stated" | pages [] | 
- B: "national" | pages [2] | "Cover Outside Ireland Section"
decision: a

### coverage.inpatient.limits_status
- A: "none" | pages [1] | "Semi-private accommodation; Private accommodation 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.inpatient.cost_sharing_status
- A: "none" | pages [1] | "Semi-private accommodation; Private accommodation 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.limits_status
- A: "none" | pages [1] | "100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.day_case.cost_sharing_status
- A: "none" | pages [1] | "100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.diagnostics.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.diagnostics.limits
- A: [] | pages [] | 
- B: [{"money": 40.0, "basis": "per_visit"}, {"money": 60.0, "basis": "per_visit"}] | pages [3] | "Pathology / Blood tests - Consultant Pathologist fees up to €60 per referral" / "Pathology / Blood tests - technical charges up to €40 per referral" / "Radiology / X-rays & scans - Consultant Radiologist fees up to €60 per procedure"
decision: a

### coverage.diagnostics.cost_sharing
- A: [{"kind": "excess", "money": 100.0, "basis": "per_year"}, {"kind": "coinsurance", "member_pct": 34.0, "basis": "unspecified"}] | pages [3] | "Direct pay MRI scan 100% cover 66% cover" / "Consultant & Diagnostic Benefits Section € 100 excess per renewal year"
- B: [{"kind": "excess", "money": 100.0, "basis": "per_year"}] | pages [3] | "€100 excess per renewal year"
decision: b

### coverage.mental_health.cost_sharing_status
- A: "none" | pages [2] | "In-patient 100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.oncology.limits_status
- A: "none" | pages [1] | "100% cover"
- B: "not_stated" | pages [] | 
decision: a

### coverage.oncology.cost_sharing_status
- A: "none" | pages [1] | "100% cover"
- B: "not_stated" | pages [] | 
decision: a

## pt_ageas_medis_light_dental_empresas

### plan_name
- A: null | pages [] | 
- B: "Médis Light" | pages [] | 
decision: a

### tier_count
- A: 1 | pages [] | 
- B: 2 | pages [] | 
decision: a

### coverage.inpatient.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "limits": [{"max_count": 60, "basis": "per_year"}]} | pages [1] | "Subsídio diário de hospitalização: 60 dias por anuidade"
decision: a

### exclusions.other
- A: true | pages [1] | "Tratamentos, cirurgia e outros atos destinados á correção de doenças ou malformações congénitas" / "Despesas realizadas com médicos que sejam cônjuges, pais, filhos ou irmãos da pessoa segura"
- B: false | pages [] | 
decision: a

### exclusions.cosmetic
- A: false | pages [] | 
- B: true | pages [1] | "Tratamentos, cirurgia e outros atos destinados á correção de doenças ou malformações congénitas"
decision: a

## pt_allianz_saude_empresas

### coverage.inpatient.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 5000.0, "basis": "per_year"}] | pages [1] | "Hospitalização e Cirurgia: 5.000€, 15.000€, 20.000€, 30.000€, 50.000€, 75.000€, 100.000€ ou 150.000€"
decision: a

### coverage.outpatient_gp.limits
- A: [{"money": 50.0, "basis": "per_visit"}] | pages [2] | "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"
- B: [{"money": 50.0, "basis": "per_visit"}, {"money": 1000.0, "basis": "per_year"}] | pages [1, 2] | "Assistência Ambulatória: 1.000€, 1.500€, 2.000€, 3.000€, 5.000€ ou 7.500€" / "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"
decision: a

### coverage.outpatient_specialist.limits
- A: [{"money": 50.0, "basis": "per_visit"}] | pages [2] | "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"
- B: [{"money": 50.0, "basis": "per_visit"}, {"money": 1000.0, "basis": "per_year"}] | pages [1, 2] | "Assistência Ambulatória: 1.000€, 1.500€, 2.000€, 3.000€, 5.000€ ou 7.500€" / "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato"
decision: a

### coverage.maternity.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [] | pages [] | 
- B: [{"money": 500.0, "basis": "per_event"}] | pages [1] | "Parto (Normal, IIG ou Cesariana): 10% do capital de Hospitalização e Cirurgia"
decision: a

### coverage.dental.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.dental.limits
- A: [] | pages [] | 
- B: [{"money": 250.0, "basis": "per_year"}] | pages [1] | "Estomatologia (Opcional): 250€, 350€, 500€ ou 1.000€"
decision: a

### coverage.optical.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.optical.limits
- A: [] | pages [] | 
- B: [{"money": 100.0, "basis": "per_year"}, {"money": 150.0, "basis": "per_year"}, {"money": 250.0, "basis": "per_year"}] | pages [1] | "Ortóteses Oculares: 250€, 350€, 500€ ou 750€" / "Aros: 100€, 150€, 200€ ou 300€" / "Lentes: 150€, 200€, 350€ ou 500€"
decision: a

### coverage.therapies.limits
- A: [{"money": 350.0, "basis": "unspecified"}] | pages [2] | "Fisioterapia 350€"
- B: [{"money": 350.0, "basis": "per_year"}] | pages [2] | "Sublimites na cobertura de Assistência Ambulatória: consulta 50€/ato, Fisioterapia 350€"
decision: b

### coverage.pharmacy.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.pharmacy.limits
- A: [] | pages [] | 
- B: [{"money": 150.0, "basis": "per_year"}] | pages [1] | "Medicamentos: 150€, 200€, 250€ ou 350€"
decision: a

### coverage.oncology.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.waiting_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.oncology.limits
- A: [] | pages [] | 
- B: [{"money": 5000.0, "basis": "per_year"}] | pages [1] | "Quimioterapia/Radioterapia: 100% do capital"
decision: a

### coverage.oncology.waiting_period_days
- A: null | pages [] | 
- B: 90 | pages [2] | "90 dias para Ambulatório, Subsídios Diários"
decision: a

## pt_caravela_medis_pme

### coverage.mental_health.limits
- A: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;"
- B: [{"max_count": 20, "basis": "per_day"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;"
decision: a

## pt_mapfre_saude_empresas

### tier_count
- A: 5 | pages [] | 
- B: 4 | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [{"money": 15000.0, "basis": "unspecified"}] | pages [1] | "Hospitalização (Internamento Hospitalar) - € 15.000,00"
- B: [{"money": 15000.0, "basis": "per_year"}] | pages [1] | "Hospitalização (Internamento Hospitalar) - € 15.000,00"
decision: a

### coverage.outpatient_gp.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "limits": [{"money": 1000.0, "basis": "per_year"}]} | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos) - € 1.000,00"
decision: b

### coverage.outpatient_specialist.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos) - € 1.000,00"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos) - € 1.000,00"
decision: a

### coverage.diagnostics.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos) - € 1.000,00"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos) - € 1.000,00"
decision: a

### coverage.maternity.limits
- A: [{"money": 1500.0, "basis": "unspecified"}] | pages [1] | "Parto - € 1.500,00"
- B: [{"money": 1500.0, "basis": "per_year"}] | pages [1] | "Parto - € 1.500,00"
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Internamento Psiquiátrico – 20 dias"
- B: [{"max_count": 20, "basis": "per_year"}] | pages [1] | "Psicologia e Psicoterapia – 20 sessões"
decision: a

### coverage.dental.status
- A: "not_stated" | pages [] | 
- B: {"status": "optional_addon", "limits_status": "stated", "limits": [{"money": 250.0, "basis": "per_year"}]} | pages [1] | "Coberturas Opcionais: - Estomatologia - € 250,00"
decision: a

## pt_mapfre_saude_individual

### plan_name
- A: "MAPFRE Saúde – Individual e Familiar (Opção 2)" | pages [] | 
- B: "MAPFRE Saúde – Individual e Familiar (Opção 1)" | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [{"money": 50000.0, "basis": "unspecified"}] | pages [1] | "Base: € 50.000,00"
- B: [{"money": 15000.0, "basis": "per_year"}] | pages [1] | "Hospitalização (Internamento Hospitalar) - € 15.000,00"
decision: a

### coverage.outpatient_gp.status
- A: "covered" | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos)"
- B: "optional_addon" | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"
decision: a

### coverage.outpatient_gp.limits
- A: [{"money": 2500.0, "basis": "unspecified"}] | pages [1] | "Base: € 2.500,00"
- B: [{"money": 200.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"
decision: a

### coverage.outpatient_specialist.status
- A: "covered" | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos)"
- B: "optional_addon" | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"
decision: a

### coverage.outpatient_specialist.limits
- A: [{"money": 2500.0, "basis": "unspecified"}] | pages [1] | "Base: € 2.500,00"
- B: [{"money": 200.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"
decision: a

### coverage.diagnostics.status
- A: "covered" | pages [1] | "Ambulatório (Consultas, Exames e Tratamentos)"
- B: "optional_addon" | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"
decision: a

### coverage.diagnostics.limits
- A: [{"money": 2500.0, "basis": "unspecified"}] | pages [1] | "Base: € 2.500,00"
- B: [{"money": 200.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Ambulatório (Consultas, Exames e Tratamentos) - € 200 ou €1.000,00"
decision: a

### coverage.maternity.status
- A: {"status": "covered", "limits_status": "stated", "limits": [{"money": 50000.0, "basis": "unspecified"}]} | pages [1] | "Parto (incluído no capital base)"
- B: "not_stated" | pages [] | 
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Internamento Psiquiátrico – 20 dias"
- B: [{"max_count": 20, "basis": "per_day"}] | pages [1] | "Internamento Psiquiátrico – 20 dias"
decision: a

### coverage.dental.limits
- A: [{"money": 250.0, "basis": "unspecified"}] | pages [1] | "Estomatologia - € 250,00"
- B: [{"money": 250.0, "basis": "per_year"}] | pages [1] | "Coberturas Opcionais: - Estomatologia - € 250,00"
decision: a

### coverage.oncology.status
- A: {"status": "covered", "limits_status": "stated", "limits": [{"money": 50000.0, "basis": "unspecified"}]} | pages [1] | "Oncologia - Próteses e Ortóteses: limite por garantia acionada"
- B: "not_stated" | pages [] | 
decision: a

## pt_medis_pme

### coverage.inpatient.limits
- A: [{"money": 20000.0, "basis": "unspecified"}] | pages [1] | "Hospitalização (internamento hospitalar) - € 20.000,00;"
- B: [{"money": 20000.0, "basis": "per_year"}] | pages [1] | "Hospitalização (internamento hospitalar) - € 20.000,00;"
decision: a

### coverage.outpatient_gp.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
decision: a

### coverage.outpatient_specialist.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
decision: a

### coverage.diagnostics.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [1] | "Ambulatório (consultas, exames e tratamentos) - € 1.000,00;"
decision: a

### coverage.maternity.limits
- A: [{"money": 20000.0, "basis": "unspecified"}] | pages [1] | "Parto (incluído no capital de hospitalização);"
- B: [{"money": 20000.0, "basis": "per_year"}] | pages [1] | "Parto (incluído no capital de hospitalização);"
decision: a

### coverage.mental_health.limits
- A: [{"max_count": 20, "basis": "unspecified"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;"
- B: [{"max_count": 20, "basis": "per_day"}, {"max_count": 20, "basis": "per_visit"}] | pages [1] | "Internamento Psiquiátrico - 20 dias;" / "Psicologia e Psicoterapia – 20 sessões;"
decision: a

### coverage.dental.status
- A: "not_stated" | pages [] | 
- B: {"status": "optional_addon", "limits_status": "stated", "limits": [{"money": 250.0, "basis": "per_year"}]} | pages [1] | "Estomatologia - € 250,00;"
decision: a

## pt_novobanco_saude_negocios

### network_model
- A: "mixed" | pages [1] | "garantir às Pessoas Seguras as prestações convencionadas e as prestações indemnizatórias"
- B: "network" | pages [1] | "prestações convencionadas e as prestações indemnizatórias"
decision: a

### coverage.inpatient.limits
- A: [{"money": 20000.0, "basis": "unspecified"}] | pages [1] | "Internamento (Limite 20.000 €)"
- B: [{"money": 20000.0, "basis": "per_year"}] | pages [1] | "Internamento (Limite 20.000 €)"
decision: a

### coverage.outpatient_gp.limits_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.outpatient_gp.waiting_status
- A: "stated" | pages [] | 
- B: "not_stated" | pages [] | 
decision: a

### coverage.outpatient_gp.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Ambulatório (Limite 1.000 €)"
- B: [] | pages [] | 
decision: a

### coverage.outpatient_gp.waiting_period_days
- A: 60 | pages [2] | "Dois meses para a garantia de: Ambulatório"
- B: null | pages [] | 
decision: a

### coverage.outpatient_specialist.status
- A: {"status": "covered", "limits_status": "stated", "waiting_status": "stated", "limits": [{"money": 1000.0, "basis": "unspecified"}], "waiting_period_days": 60} | pages [1] | "Ambulatório (Limite 1.000 €)"
- B: "not_stated" | pages [] | 
decision: a

### coverage.diagnostics.status
- A: {"status": "covered", "limits_status": "stated", "waiting_status": "stated", "limits": [{"money": 1000.0, "basis": "unspecified"}], "waiting_period_days": 60} | pages [1] | "Ambulatório (Limite 1.000 €)"
- B: "not_stated" | pages [] | 
decision: a

### coverage.maternity.status
- A: {"status": "covered", "limits_status": "stated", "limits": [{"money": 1500.0, "basis": "unspecified"}]} | pages [1] | "Sublimite Parto (1.500 €)"
- B: "not_stated" | pages [] | 
decision: a

### coverage.mental_health.status
- A: "not_stated" | pages [] | 
- B: "excluded" | pages [1] | "Doenças crónicas do foro psíquico"
decision: a

### coverage.dental.limits
- A: [{"money": 50.0, "basis": "per_year"}] | pages [1] | "limite 1ª anuidade 50 €"
- B: [{"money": 100.0, "basis": "per_year"}, {"money": 50.0, "basis": "per_year"}, {"money": 75.0, "basis": "per_year"}] | pages [1] | "limite 1ª anuidade 50 €" / "2ª anuidade 75€" / "3ª anuidade e seguintes 100 €"
decision: a

## pt_tranquilidade_saude_empresas

### coverage.inpatient.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.inpatient.limits
- A: [] | pages [] | 
- B: [{"money": 15000.0, "basis": "per_year"}] | pages [1] | "Hospitalização: 15.000 € ou 165.000 €"
decision: a

### coverage.outpatient_specialist.status
- A: "not_stated" | pages [] | 
- B: {"status": "covered", "limits_status": "stated", "waiting_status": "stated", "limits": [{"money": 1000.0, "basis": "per_year"}], "waiting_period_days": 60} | pages [1] | "Ambulatório: 1.000 €, 2.000 € ou 5.000 €"
decision: a

### coverage.maternity.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.maternity.limits
- A: [] | pages [] | 
- B: [{"money": 50000.0, "basis": "per_year"}] | pages [1] | "Hospitalização e Parto: 50.000 € ou 500.000 €"
decision: a

### coverage.dental.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.dental.limits
- A: [] | pages [] | 
- B: [{"money": 250.0, "basis": "per_year"}] | pages [1] | "Estomatologia: 250 €, 500 € ou 1.000 € (reembolso)"
decision: a

### coverage.optical.limits_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: a

### coverage.optical.waiting_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: b

### coverage.optical.limits
- A: [] | pages [] | 
- B: [{"money": 250.0, "basis": "per_year"}] | pages [1] | "Ortóteses Oculares: 250 € ou 500 € (reembolso)"
decision: a

### coverage.optical.waiting_period_days
- A: null | pages [] | 
- B: 60 | pages [2] | "período de carência de 60 dias para Ambulatório, Estomatologia, Próteses e Ortóteses"
decision: b

### coverage.pharmacy.limits
- A: [{"money": 1000.0, "basis": "unspecified"}] | pages [1] | "Medicamentos: 1.000 € (reembolso);"
- B: [{"money": 1000.0, "basis": "per_year"}] | pages [1] | "Medicamentos: 1.000 € (reembolso)"
decision: a

### coverage.oncology.waiting_status
- A: "not_stated" | pages [] | 
- B: "stated" | pages [] | 
decision: b

### coverage.oncology.limits
- A: [{"money": 150000.0, "basis": "unspecified"}] | pages [1] | "Hospitalização e Tratamentos Oncológicos na Fundação Champalimaud: 150.000€;"
- B: [{"money": 150000.0, "basis": "per_year"}] | pages [1] | "Hospitalização e Tratamentos Oncológicos na Fundação Champalimaud: 150.000€"
decision: a

### coverage.oncology.waiting_period_days
- A: null | pages [] | 
- B: 90 | pages [2] | "90 dias para Hospitalização e Onco-Risco"
decision: b
