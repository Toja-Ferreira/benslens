# Labelling notes

<!-- tiers:start -->
## Documents with several tiers (one labelled: LABELLING.md §1)
- pt_medis_pme: 5 tiers (A), 5 (B); labelled: Seguro Saúde Médis (Opção A)

## Ambiguities logged by the labellers
- ie_irishlife_business_plan_extra (A): is_group_product: name 'Business Plan Extra' implies a company product but the document never says group/employer explicitly; set true
- ie_irishlife_business_plan_extra (A): network_model: hospital List 1, approved centres and a Pay & Claim item suggest network and refund, but no explicit network/reimbursement statement; left not_stated
- ie_irishlife_business_plan_extra (A): overall_limit_status: 'Maximum limits per policy €4000' applies only to Day to Day Benefits, not the whole plan; left not_stated and not added to areas
- ie_irishlife_business_plan_extra (A): general_excess_status: €75 per claim excess (private hospitals) and €10 day-to-day excess are section-specific; recorded on areas, not plan level
- ie_irishlife_business_plan_extra (A): coverage.inpatient.cost_sharing: public hospital column is 'Covered' without excess, private/high-tech columns carry €75 excess per claim; labelled the excess (less cover)
- ie_irishlife_business_plan_extra (A): coverage.day_case.cost_sharing: same as inpatient; €75 excess per claim in private/high-tech hospitals only
- ie_irishlife_business_plan_extra (A): coverage.diagnostics.cost_sharing: MRI/CT/PET at approved centres 'Covered' but day-to-day pathology/radiology tests '50% Cover'; labelled 50% coinsurance (less cover)
- ie_irishlife_business_plan_extra (A): coverage.*.limits max_count: day-to-day visit counts ('x 25 visits') have no period stated except combined visits (footnote 3, per policy year); basis unspecified
- ie_irishlife_business_plan_extra (B): is_group_product: Product is named 'Business Plan Extra' but text does not explicitly state whether it is a group/company scheme or open to individuals; left null.
- ie_irishlife_business_plan_extra (B): territorial_scope: Document is a Table of Cover with no 'Where am I covered?' section; covers Irish hospital lists plus emergency and elective procedures abroad; set to not_stated.
- ie_irishlife_business_plan_extra (B): coverage.inpatient.cost_sharing: '€500 co-payment on certain orthopaedic procedures' and '45% cover' / '35% cover' do not state an explicit period/unit; used basis 'unspecified'.
- ie_irishlife_business_plan_extra (B): coverage.outpatient_gp.limits: 'x 25 visits' does not state an explicit period (e.g. per year); used basis 'unspecified'. Also shares Day to Day Benefits €4,000 policy cap.
- ie_irishlife_business_plan_extra (B): coverage.outpatient_specialist.limits: Female Health Consultation (4 consultations/year), ExpressCare (€400/visit), and Pathology/Radiology consultant fees (50%) also exist; labelled primary 'Consultant fees' (€70 per visit, 50% coinsurance, €10 Day-to-day excess).
- ie_irishlife_business_plan_extra (B): coverage.diagnostics.limits_status: MRI/CT/PET-CT scans ('Covered', not subject to excess) and Pathology/Radiology ('50% Cover', €10 excess) have no monetary/count caps stated; minor items like Hearing Test (€25 x 1 visit) and Health screen (€100/annum) exist.
- ie_irishlife_business_plan_extra (B): coverage.emergency.limits: Labelled 'Public A&E Cover €66 x 2 visits' (less cover); Minor Injury Clinic and ExpressCare Clinic (75% up to €400 per visit, not subject to excess) also exist.
- ie_irishlife_business_plan_extra (B): coverage.maternity.limits: '3 nights accommodation', '€3,450' grant-in-aid/home birth, and '€250' pre/post natal expenses have no explicit period stated; used 'unspecified'. Additional ancillary maternity benefits (antenatal class, doula, breastfeeding, cleaning, midwife sessions) also exist.
- ie_irishlife_business_plan_extra (B): coverage.mental_health.limits: '91 days per 5 years' has no exact basis enum; used closest recurring basis 'per_year'. '150 days' has no stated period; used 'unspecified'. Inpatient psychiatric cover depends on Hospital Cover room level; Child psychology (50% up to €30 x 8 visits) and Psycho-oncology (50% up to €25 x 8 visits) also exist.
- ie_irishlife_business_plan_extra (B): coverage.therapies.limits: Primary Physiotherapy ('x 29 visits') has no explicit period stated ('unspecified'); Allied Health combined visits ('x 24 combined visits') states 'per policy year' in footnote 3 ('per_year'). Child speech and language therapy (8 visits) and Manual lymph drainage (8 visits) also exist.
- ie_irishlife_business_plan_extra (B): coverage.oncology: Oncotype DX and Foundation One CDx are 'Covered' with no limits or cost sharing stated; Cancer Support Benefit (€100/day, €1,500/year) and Psycho-oncology counselling (€25/visit, 8 visits, 50% coinsurance, €10 excess) have stated limits.
- ie_irishlife_business_plan_extra (B): coverage.telemedicine.cost_sharing_status: 'Out-patient Benefits not subject to excess' explicitly negates excess and 'Digital Doctor Unlimited.' states no copayment or coinsurance; set to 'none'.
- pt_medis_pme (A): coverage.outpatient_gp: 'Ambulatório (consultas, exames e tratamentos)' does not distinguish GP from specialist consultations; labelled covered for both
- pt_medis_pme (A): coverage.outpatient_specialist: generic 'consultas' under Ambulatório, labelled covered as grouped row
- pt_medis_pme (A): coverage.therapies: 'tratamentos' under Ambulatório too vague to map to therapies; left not_stated
- pt_medis_pme (A): coverage.maternity.limits: 'incluído no capital de hospitalização' shares the inpatient €20,000 cap without restating it; left not_stated
- pt_medis_pme (A): coverage.inpatient.limits: €20,000 capital has no stated period; basis unspecified
- pt_medis_pme (A): is_group_product: document does not say collective/company or individual; null
- pt_medis_pme (A): exclusions: 'Na Proteção Oncológica Reforçada excluem-se tumores benignos' applies to tiers B+ only; not labelled
- pt_medis_pme (B): coverage.outpatient_gp: grouped under 'Ambulatório (consultas, exames e tratamentos)' without distinguishing GP vs specialist consultations
- pt_medis_pme (B): coverage.outpatient_specialist: grouped under 'Ambulatório (consultas, exames e tratamentos)' without distinguishing GP vs specialist consultations
- pt_medis_pme (B): coverage.therapies: 'tratamentos' in 'Ambulatório (consultas, exames e tratamentos)' is generic and does not explicitly name physiotherapy or rehabilitation
- pt_medis_pme (B): coverage.maternity.limits: 'Parto (incluído no capital de hospitalização)' shares the € 20.000,00 inpatient limit rather than stating a separate sublimit
- pt_medis_pme (B): exclusions: 'Na Proteção Oncológica Reforçada excluem-se tumores benignos' applies to a benefit not included in Opção A and was omitted
<!-- tiers:end -->
