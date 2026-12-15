# Labelling notes

<!-- tiers:start -->
## Documents with several tiers (one labelled: LABELLING.md §1)
- pt_medis_pme: 5 tiers (A), 5 (B); labelled: Seguro Saúde Médis (Opção A)

## Ambiguities logged by the labellers
- ie_irishlife_business_plan_extra (A): is_group_product: only cue is the product name 'Business Plan Extra'; read as a company product
- ie_irishlife_business_plan_extra (A): network_model: hospital list (List 1) and 'Pay & Claim' items both appear; no explicit network/refund statement, left not_stated
- ie_irishlife_business_plan_extra (A): overall_limit_status: 'Maximum limits per policy €4000' applies to the Day to Day Benefits section only, not the whole plan; not recorded on areas
- ie_irishlife_business_plan_extra (A): general_excess_status: 'Individual Day-to-day excess €10' applies only to Day to Day Benefits; recorded as excess on the day-to-day areas (GP, dental, therapies, optical, pharmacy, specialist, emergency, maternity) instead
- ie_irishlife_business_plan_extra (A): coverage.inpatient.cost_sharing: public hospital 'Covered' with no excess; high-tech hospital €75 excess (Beacon) or 45%/35% cover with €500 excess (Mater Private, Blackrock Clinic); first private column used
- ie_irishlife_business_plan_extra (A): coverage.inpatient.cost_sharing: €500 co-payment applies only to certain orthopaedic procedures; basis unspecified
- ie_irishlife_business_plan_extra (A): coverage.diagnostics.cost_sharing: MRI/CT/PET-CT at approved centre 'Covered' while radiology/pathology cost of test is 50% cover; less-cover reading (50%) used
- ie_irishlife_business_plan_extra (A): coverage.mental_health.limits: 150 days for non-substance psychiatric treatment; substance abuse 91 days per 5 years not recorded (no basis fits)
- ie_irishlife_business_plan_extra (A): coverage.oncology.status: only cancer-specific items are Oncotype DX, Foundation One CDx, psycho-oncology counselling; marked covered
- ie_irishlife_business_plan_extra (A): coverage.*.limits: visit counts ('x 25 visits') give no period except combined visits per policy year (footnote 3); basis unspecified for non-combined counts
- ie_irishlife_business_plan_extra (B): is_group_product: Title is 'Business Plan Extra', but document does not explicitly state whether it is an employer/group scheme or individual.
- ie_irishlife_business_plan_extra (B): territorial_scope: Table of cover lists Ireland-based hospital cover plus Elective overseas referral and Emergency Inpatient Treatment Abroad without an explicit territorial scope statement.
- ie_irishlife_business_plan_extra (B): overall_annual_limit: Page 3 states 'Maximum limits per policy €4000' under Day to Day Benefits only, not an overall plan limit.
- ie_irishlife_business_plan_extra (B): general_excess: Page 3 states 'Individual Day-to-day excess €10' for Day to Day Benefits only, not a plan-wide general excess.
- ie_irishlife_business_plan_extra (B): coverage[inpatient].limits_status: Header states 'Inpatient Consultant fees and Inpatient Scans are fully covered', while room rows state 'Covered' (Public) or 'Semi-Private Rate' (Private Room); set limits_status to not_stated.
- ie_irishlife_business_plan_extra (B): coverage[inpatient].cost_sharing: Public Hospital is 'Covered' (no excess); High-tech Hospital is Beacon only €75 excess, Mater Private/Blackrock Clinic 45% (Semi-Private) or 35% (Private) subject to €500 excess per claim, Listed Cardiac/Special Procedures €50 excess per claim plus €500 co-payment on certain orthopaedic procedures.
- ie_irishlife_business_plan_extra (B): coverage[inpatient].cost_sharing[1].basis: '€500 co-payment on certain orthopaedic procedures' has no explicit period/unit; recorded as unspecified (could be per_event).
- ie_irishlife_business_plan_extra (B): coverage[day_case]: Public Hospital is 'Covered'; Private Hospital and High-tech Hospital are both 'Covered subject to €75 excess per claim'.
- ie_irishlife_business_plan_extra (B): coverage[outpatient_gp]: Day to Day Benefits section also has shared 'Individual Day-to-day excess €10' and 'Maximum limits per policy €4000' (not copied onto individual areas).
- ie_irishlife_business_plan_extra (B): coverage[outpatient_specialist]: Page 2 also lists Female Health Consultation (50% cover x 4 consultations per year) and Genetic Testing initial consultation (50% cover); Page 4 lists Pathology and Radiology consultant fees (50% as per schedule of benefits).
- ie_irishlife_business_plan_extra (B): coverage[diagnostics]: Page 1 states 'Inpatient Scans are fully covered' (inpatient); Page 3 MRI/CT/PET-CT scans at approved centres state 'Covered' without cost sharing, whereas Page 4 Pathology/Radiology tests state '50% Cover'.
- ie_irishlife_business_plan_extra (B): coverage[emergency]: Page 2 also lists ExpressCare Clinic Cover and Minor Injury Clinic Cover (Pay & Claim) at 75% up to €400 per visit, and Medicall ambulance costs Covered.
- ie_irishlife_business_plan_extra (B): coverage[maternity]: 'Home birth Covered up to €3,450' and 'Pre/Post natal medical expenses 50% up to €250' have no explicit period/unit (recorded as unspecified); also includes Grant-in-aid €3,450, 3 nights public hospital accommodation, Home Early Midwife Support, Breastfeeding Consultancy, Postnatal Doula Benefit, and Maternity Mental Health Support.
- ie_irishlife_business_plan_extra (B): coverage[mental_health].limits[1].basis: '91 days per 5 years' has no matching 5-year basis in schema; used closest recurring period per_year.
- ie_irishlife_business_plan_extra (B): coverage[mental_health]: Psychiatric Treatment also states 'up to the level of Hospital Cover provided under your plan'; Maternity Mental Health Support (€40 x 10 sessions) and Psycho-oncology counselling (50% up to €25 x 8 visits) are condition-specific.
- ie_irishlife_business_plan_extra (B): coverage[therapies]: Allied Health Professionals (11 disciplines including Occupational therapist) share '50% up to €30 x 24 combined visits' per policy year; Manual lymph drainage is 50% up to €25 x 8 visits.
- ie_irishlife_business_plan_extra (B): coverage[pharmacy].cost_sharing[0].basis: '50% up to €25 per annum' states 'per annum' on the row; basis set to per_year (could be unspecified per prescription).
- ie_irishlife_business_plan_extra (B): coverage[oncology]: General cancer treatment falls under Inpatient/Day Case/Diagnostics; Cancer Support Benefit (accommodation expenses) excluded as a side benefit; Psycho-oncology counselling recorded here.
- ie_irishlife_business_plan_extra (B): coverage[overseas_emergency].limits[0].basis: 'Covered up to €100,000' states no period/unit; recorded as unspecified (Elective overseas referral up to €125,000 excluded as non-emergency).
- ie_irishlife_business_plan_extra (B): coverage[telemedicine].cost_sharing_status: Section header states 'Out-patient Benefits not subject to excess', which excludes excess only; kept cost_sharing_status as not_stated.
- pt_medis_pme (A): tier_count: options Hospitalização, A, B, C, D; Opção Hospitalização has no outpatient cover, so Opção A is labelled
- pt_medis_pme (A): coverage.outpatient_gp: 'Ambulatório (consultas, exames e tratamentos)' does not separate GP from specialist consultations; both labelled covered with the shared €1,000 capital
- pt_medis_pme (A): coverage.maternity.limits: 'Parto (incluído no capital de hospitalização)' explicitly ties maternity to the €20,000 hospitalisation capital, recorded on maternity
- pt_medis_pme (A): coverage.inpatient.limits: capital of €20,000 has no stated period, basis unspecified
- pt_medis_pme (A): coverage.mental_health.limits: '20 dias' of psychiatric admission recorded as max_count 20 with basis unspecified
- pt_medis_pme (A): is_group_product: document id suggests PME but the PDF does not say collective or individual
- pt_medis_pme (A): general_waiting_status: document says 'Existem períodos de carência em algumas coberturas' without values
- pt_medis_pme (A): exclusions: benign tumours exclusion applies only to Proteção Oncológica Reforçada (tiers B-D), not labelled
- pt_medis_pme (B): coverage.day_case: 'Ambulatório (consultas, exames e tratamentos)' does not explicitly mention cirurgia de ambulatório or day-case surgery.
- pt_medis_pme (B): coverage.therapies: 'Ambulatório (consultas, exames e tratamentos)' does not explicitly mention fisioterapia or specific therapies.
- pt_medis_pme (B): coverage.mental_health.limits: no time period is stated for '20 dias' and '20 sessões', so basis is set to unspecified.
- pt_medis_pme (B): exclusions: 'Na Proteção Oncológica Reforçada excluem-se tumores benignos' omitted because Proteção Oncológica Reforçada is not included in Opção A.
<!-- tiers:end -->
