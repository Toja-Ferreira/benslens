# Proposal: cover stated as a share of a state tariff

Status: proposal, 2026-12-25. Nothing here is built. It would be rules v4 and a new schema field, so it needs the
owner's decision.

## The problem
French plans often say "125 % BR": the plan and the state together pay up to 125% of the *base de remboursement*,
the tariff the state sets for that act. `CostShare` holds a share the **member** pays, and `Limit` holds euros or a
count. Neither can hold this:
- "100 % BR" does not mean the member pays nothing. A doctor may charge more than the tariff.
- "125 % BR" does not mean the plan pays 125% of the bill.
- The euro amount depends on a tariff that is not in the document.

Turning it into a coinsurance or a euro limit would invent a number.

## Affected
`fr_harmonie_idf` (Harmonie Mutuelle): counted by script, 76 mentions of the tariff and 95 percentages in 3 pages. It is
shown with its limits and charges as "not confirmed" and a link to the PDF (`docs/decisions.md`, row 36). The three French documents in the app (Matmut, MMJ, Le Refuge Mutualiste) mention the tariff
once each.

## Suggested change
One more kind of limit, next to money and count:

```
class TariffShare(BaseModel):
    percent: JsonDecimal        # 125 for "125 % BR"
    includes_state_part: bool | None   # None when the document does not say
```

- `Limit` would hold exactly one of `money`, `max_count` and `tariff_share`.
- The app would show "até 125% da tarifa do Estado, incluindo a parte que o Estado paga", never a euro amount.
- It would not be compared with euro limits.

## Cost
- The labelling prompt changes, so all plans at the automatic level need a new reading: about $0.03 each.
- Reference answers in `data/gold` stay as they are: none of them is French.
- The change must be tested on documents nobody has read, following `docs/holdout-v3.md`.
