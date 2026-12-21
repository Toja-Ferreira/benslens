# Blind check of the "keep Claude" calls

40 of the 224 "keep A" entries, picked at random (seed 20261221). A reviewer agent got the two answers shuffled as X and Y, the rules and the document text, and judged each without seeing my recommendation.

**Result: 37 agree with Claude's value, 2 pick Qwen's, 1 says both are wrong.**

Limit of this test: the reviewer is a Claude model too. It removes my knowledge of who said what, not a shared reading habit. Treat 37/40 as "no obvious bias", not as accuracy.

## The disagreements
- `ie_irishlife_4d_health_5` `diagnostics.limits_status` and `day_case.cost_sharing_status`: the document says only "Covered". Claude read that as "none"; §4 gives "Full cover" as the example. The same applies to `day_case.limits_status`. **Treat these 3 entries as "needs you"**, so the totals become keep A 221, needs you 41. Rule needed: does a bare "Covered" mean `none` or `not_stated`?
- `pt_tranquilidade_saude_empresas` `optical.limits`: the reviewer says 250 € is a stated limit with basis `unspecified`. The line reads "250 € ou 500 €", which §4 treats as an option list unless the tier settles it. Your call.

## Places the reviewer found LABELLING.md unclear
1. Which words mean "explicitly nothing": "Full cover", "100% cover", "Covered", "Unlimited"?
2. A money cap for one section (not the plan): does it go on every area in the section, as a section-wide excess does? (Same question as `cap-and-home-birth.md`.)
3. "First row of the area": does a section-wide excess still apply if it covers only a later row? Do appliance rows (prosthesis, hairpiece) count as a first treatment row? Which section is "first" when an area appears twice?
4. Does a header such as "capitais anuais" set the basis for sublimits listed elsewhere?
5. Rows that fit two areas (online physiotherapy: telemedicine or therapies?).
