// Plain-language rendering of label values. No data imports, so node can test it directly.
import type { Basis, CostShare, Limit, Slot, Status } from "./data";

export const STATUS_LABEL: Record<Status, string> = {
  covered: "Covered",
  optional_addon: "Optional add-on",
  excluded: "Excluded",
  not_stated: "Not stated",
  differs: "Readings differ",
};
const BASIS: Record<Basis, string> = {
  per_year: "per year",
  per_month: "per month",
  per_24_months: "per 24 months",
  per_event: "per event",
  per_visit: "per visit",
  per_day: "per day",
  per_claim: "per claim",
  per_prescription: "per prescription",
  lifetime: "lifetime",
  other: "period in the quote",
  unspecified: "no period stated",
};
const eur = (n: number) => `€${n.toLocaleString("en-IE", { maximumFractionDigits: 2 })}`;
const period = (x: Limit | CostShare) => x.period ?? BASIS[x.basis];
export const limitText = (l: Limit) => `${l.money ? eur(l.money.amount) : `max ${l.max_count}`} · ${period(l)}`;
export const costText = (c: CostShare) => {
  const what =
    c.kind === "coinsurance" ? `${c.member_pct}% you pay` : `${c.money ? eur(c.money.amount) : "?"} ${c.kind === "excess" ? "excess" : "co-pay"}`;
  return `${what} · ${period(c)}`;
};
// "none" is something the document says; "not_stated" is silence; "differs" is two readings. Never merge them.
export const slotText = (status: Slot, items: string[]) =>
  status === "none" ? "None: the document says so" : status === "differs" ? "Readings differ: check the source" : status === "stated" ? items.join("; ") : "Not stated";
export const waitingText = (status: Slot, days: number | null) => slotText(status, [`${days} days`]);
