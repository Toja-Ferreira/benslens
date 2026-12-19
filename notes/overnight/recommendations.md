# Recommendations: 359 disagreements grouped by pattern
Written overnight. Nothing here is a decision and `disagreements.md` is untouched.
Sources: proposals.md (35 basis), proposals-fill.md (214), proposals-different.md (110), the labels in `data/labels/claude/` and `data/labels/local/`, and the PDF text around the quotes. Rules: LABELLING.md §1 to §8. A = Claude, B = Qwen.

## Totals
- Keep A: **224**. Keep B: **10**. Needs you: **38**. Needs a quote check: **55**. Follow a value entry: **32**.
- **257 entries fall into 17 named patterns**; the other 102 are one-offs with their own proposal in proposals-fill.md or proposals-different.md.
- The 'keep A' count is high partly because the §5 rules fit how Claude labelled. I did not open every PDF page; where a line says 'check' I could not settle it from the quote alone.

## Groups, ordered by how many entries each settles

### G3 'Full cover' = none (57 entries)
- Pattern: A records `none` for a slot where the document says Full cover / 100% cover / Unlimited. B leaves it `not_stated` or picks a later row.
- **Recommendation: ACCEPT A (§4 table), except the 10 listed.**
- Split: keep A (Claude) 47, needs you 10
- Exceptions (not the group default):
  - `ie_laya_companycare_plus` coverage.maternity.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_company_plan` coverage.oncology.limits_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_company_plan` coverage.oncology.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_company_plan` coverage.telemedicine.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_company_plan_extra_l2` coverage.oncology.limits_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_company_plan_extra_l2` coverage.oncology.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_company_plan_extra_l2` coverage.telemedicine.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_enhancedcare_350` coverage.oncology.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_publicplus_care` coverage.oncology.limits_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.
  - `ie_vhi_publicplus_care` coverage.oncology.cost_sharing_status → needs you: A's `none` quote is about accommodation, an excess exception or an online therapy row.

### G1 basis: no period stated (33 entries)
- Pattern: Amount with no period or unit. A says `unspecified`, B guessed `per_year`/`per_event`/`per_day`.
- **Recommendation: ACCEPT A. §5: never guess a basis.**
- Split: keep A (Claude) 33

### G4 first-row rule (33 entries)
- Pattern: B also records a later row, a grant or a hospital-specific column of the same area.
- **Recommendation: ACCEPT A (§5 first-row rule), after one check per plan that A's first row really is the 'Full cover' row.**
- Split: keep A (Claude) 33

### G7 status follows its value entry (32 entries)
- Pattern: A `limits_status` / `cost_sharing_status` that must match the value entry next to it.
- **Recommendation: FOLLOW the value entry. Decide the values first; these 32 then settle themselves.**
- Split: follows its value entry 32

### G5 section-wide excess on every area (22 entries)
- Pattern: A attaches the day-to-day / out-patient excess to every area it covers (§5). B leaves it out, or B attaches it to in-patient style areas.
- **Recommendation: ACCEPT A for out-patient areas; REJECT B's attachment to in-patient, day-case, maternity, mental-health, oncology. Diagnostics: you.**
- Split: keep A (Claude) 20, needs you 2
- Exceptions (not the group default):
  - `ie_laya_companycare_advanced` coverage.diagnostics.cost_sharing → needs you: Out-patient diagnostics may or may not sit under the excess; read the table.
  - `ie_laya_companyhealth` coverage.diagnostics.cost_sharing → needs you: Out-patient diagnostics may or may not sit under the excess; read the table.

### G2 values picked from an option list (11 entries)
- Pattern: The document gives options ('1.000€, 2.000€ ou 5.000€', 'capitais variam conforme contratado') or a derived share. B picked one.
- **Recommendation: ACCEPT A (not stated; §4).**
- Split: keep A (Claude) 11

### G11 Irish outpatient cap recorded as overall limit (10 entries)
- Pattern: B puts the out-patient cap ('Maximum amount of outpatient benefits', 'Out-patient limit €7,650') in `overall_annual_limit`.
- **Recommendation: REJECT B. §6: overall limit is a cap on everything; area caps go on the area. See cap-and-home-birth.md.**
- Split: keep A (Claude) 10

### G11 Irish day-to-day excess recorded as general excess (10 entries)
- Pattern: B records 'Individual Day-to-day excess €10' or 'Annual out-patient excess' as the plan-wide excess.
- **Recommendation: REJECT B. §6: a general excess applies to the whole plan; this one is section-wide (§5 puts it on each area).**
- Split: keep A (Claude) 10

### G17 exclusions found by one labeller (9 entries)
- Pattern: One labeller lists a general exclusion the other does not.
- **Recommendation: NEEDS A QUOTE CHECK. I did not review these one by one.**
- Split: needs a quote check 9

### G12 plan-level fields (8 entries)
- Pattern: network_model, general waiting, overall limit for individual plans.
- **Recommendation: Per entry: see the table.**
- Split: keep B (Qwen) 5, keep A (Claude) 3
- Exceptions (not the group default):
  - `es_asisa_proxima_pymes` general_waiting_status → keep A (Claude): Quote says 'sin carencias': no waiting period (§4).
  - `es_mgc_as_ideal` general_waiting_status → keep A (Claude): Cover starts on the policy start date: no general waiting period.
  - `es_sanitas_mas_salud_familias_plus` network_model → keep A (Claude): B's quote is about the territory, not about a network.

### G8 Mapfre individual: tier choice (7 entries)
- Pattern: A labelled Opção 2, B labelled Opção 1 (outpatient only as an optional extra).
- **Recommendation: ACCEPT A. §1: first tier whose outpatient cover is standard.**
- Split: keep A (Claude) 7
  - `pt_mapfre_saude_individual` coverage.inpatient.limits → keep A (Claude)
  - `pt_mapfre_saude_individual` coverage.outpatient_gp.status → keep A (Claude)
  - `pt_mapfre_saude_individual` coverage.outpatient_gp.limits → keep A (Claude)
  - `pt_mapfre_saude_individual` coverage.outpatient_specialist.status → keep A (Claude)
  - `pt_mapfre_saude_individual` coverage.outpatient_specialist.limits → keep A (Claude)
  - `pt_mapfre_saude_individual` coverage.diagnostics.status → keep A (Claude)
  - `pt_mapfre_saude_individual` coverage.diagnostics.limits → keep A (Claude)

### G10 network model: mixed (6 entries)
- Pattern: A says `mixed` (network plus a refund benefit), B says `network`.
- **Recommendation: ACCEPT A where the quote shows a refund; weak for appliance refunds (Laya) and MRI pay-and-claim (VHI).**
- Split: keep A (Claude) 6
  - `es_axa_complet_colectivos` network_model → keep A (Claude)
  - `ie_vhi_company_plan` network_model → keep A (Claude)
  - `ie_vhi_company_plan_extra_l2` network_model → keep A (Claude)
  - `ie_vhi_enhancedcare_350` network_model → keep A (Claude)
  - `ie_vhi_publicplus_care` network_model → keep A (Claude)
  - `pt_novobanco_saude_negocios` network_model → keep A (Claude)

### G6 shared outpatient cap (6 entries)
- Pattern: A records a section cap on some outpatient areas, B on none.
- **Recommendation: NEEDS YOU. See cap-and-home-birth.md (recommend: never as an area limit).**
- Split: needs you 6
  - `ie_irishlife_4d_health_5` coverage.outpatient_specialist.limits → needs you
  - `ie_irishlife_4d_health_5` coverage.emergency.limits → needs you
  - `ie_vhi_company_plan_extra_l2` coverage.outpatient_gp.limits → needs you
  - `ie_vhi_company_plan_extra_l2` coverage.emergency.limits → needs you
  - `ie_vhi_company_plan_extra_l2` coverage.dental.limits → needs you
  - `ie_vhi_company_plan_extra_l2` coverage.therapies.limits → needs you

### G15 territorial scope from an 'outside Ireland' heading (5 entries)
- Pattern: B reads `national` from the heading of the cover-abroad section.
- **Recommendation: NEEDS YOU: one rule for all 5.**
- Split: needs you 5
  - `ie_irishlife_business_plan_extra` territorial_scope → needs you
  - `ie_vhi_company_plan` territorial_scope → needs you
  - `ie_vhi_company_plan_extra_l2` territorial_scope → needs you
  - `ie_vhi_enhancedcare_350` territorial_scope → needs you
  - `ie_vhi_publicplus_care` territorial_scope → needs you

### G13 general waiting taken from area-specific lists (4 entries)
- Pattern: B's 'general' waiting period comes from a list of services with their own periods.
- **Recommendation: REJECT B. §6: area-specific periods go on the area.**
- Split: keep A (Claude) 4
  - `es_axa_complet_colectivos` general_waiting_status → keep A (Claude)
  - `es_axa_complet_colectivos` general_waiting_period_days → keep A (Claude)
  - `es_imq_azul` general_waiting_status → keep A (Claude)
  - `es_imq_azul` general_waiting_period_days → keep A (Claude)

### G9 basis: rule gap or period in the row (2 entries)
- Pattern: A period word is in the row, or the period has no matching basis ('per month').
- **Recommendation: NEEDS YOU.**
- Split: needs you 2
  - `ie_irishlife_4d_health_5` coverage.optical.cost_sharing → needs you
  - `ie_laya_companycare_advanced` coverage.pharmacy.limits → needs you

### G16 inpatient 'Hospital bill covered up to €100,000' (2 entries)
- Pattern: B records a real in-patient limit; A has none.
- **Recommendation: ACCEPT B.**
- Split: keep B (Qwen) 2
  - `ie_irishlife_4d_health_5` coverage.inpatient.limits → keep B (Qwen)
  - `ie_irishlife_business_plan_extra` coverage.inpatient.limits → keep B (Qwen)

## Not groupable
102 entries (`G14`). Each has a one-line proposal in proposals-different.md (65 entries) or proposals-fill.md (37 entries, mostly 'check'). Counts by proposal: needs a quote check 46, keep A (Claude) 40, needs you 13, keep B (Qwen) 3.

## What I could not verify
- G17 and the 37 fill one-offs were not reviewed one by one.
- The 'keep A' proposals in G4 assume A's first row is the 'Full cover' row. I checked this for the Irish plans only through the quotes.
- Page evidence disagreements (`status.pages`, `limits.pages`) are kept as 'either page is valid' when both quotes are on the PDF; I did not prefer one.
- `tier_count`, `plan_name` and `insurer` entries (ungraded or header-only) need only a look at page 1; they are in the one-offs.
- Entry-level table: see entry-table.md.
