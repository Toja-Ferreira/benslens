# What would a user want from this platform?

This is reasoning from the documents and the data, **not research**: nobody was interviewed. Treat the users and their questions as hypotheses to check with two or three real people.

## Who
Most documents are group products (PME, Empresas, Pymes, Company), which points to these, in this order:
1. **Whoever buys or advises on a company plan** (HR, benefits manager, broker). "Which of these plans is better for our people, and where are the holes?"
2. **An employee with a plan.** "Am I covered for this, what will I pay, when can I use it?"
3. **A portfolio reviewer.** "Is the data real, traceable and honest about what it does not know?"

The first version served only the third: a list of plans and one plan at a time.

## Their questions, and where the prototype stands
| Question | Before | Now |
|---|---|---|
| How do these plans differ? | open two tabs | **Compare view**, up to 3 plans, "only differences" |
| How long do I wait? | in the data, not shown | **Waiting column** and compare rows |
| What do I pay before anything is covered? | not shown | **Plan-wide excess** fact |
| Where does it say that? | quote and page number | **page link** that opens the PDF at that page |
| What doesn't the document tell me? | "Not stated" | shown in every cell, never left blank |
| Which plans cover maternity with a wait under a year? | no | **not built** (filter by need) |
| What should I ask the insurer? | no | **not built** (list the `not_stated` items as questions) |
| What does it cost? | no | cannot: premiums are not in these documents. The page now says so |
| Is it better than the public system? | mock | needs the Baseline |
| Can I put this in my report? | no | **not built** (CSV or print view) |

## What I would build next, in order
1. **Filter by need** on the plan list (area covered, waiting at most N, has a limit of at least X). It turns 26 documents into a shortlist, which is the buyer's first job.
2. **"Ask your insurer"** list per plan. Cheap, and it makes the honesty about `not_stated` useful instead of just grey.
3. **Print or CSV** of a comparison.
4. **A plain-language note per area** ("excess: what you pay yourself before the plan pays"). Terms like excess and co-pay are not obvious to employees.
5. Real Baseline, then real gap flags.

## Risks a user would care about
- Only **one tier** per document is labelled. A buyer may be looking at another tier. The plan page says so; the compare view does not yet.
- Values are unverified labels until gold exists. The list page now says so.
- Comparing across countries can mislead. The compare view warns, but still allows it.
- "Covered" says nothing about how much. A €1 excess and a 50% co-pay look the same in the status strip.

## Decide
- Is buyer/broker the primary user? It changes what goes on the first screen (a shortlist and comparison, not a list).
- Should compare be restricted to one country?
