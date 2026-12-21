// Plain-language rendering of label values. No data imports, so node can test it directly.
import type { Basis, CostShare, Limit, Slot, Status } from "./data";

export const STATUS_LABEL: Record<Status, string> = {
  covered: "Covered",
  optional_addon: "Optional add-on",
  excluded: "Excluded",
  not_stated: "Not stated",
};
const BASIS: Record<Basis, string> = {
  per_year: "per year",
  per_event: "per event",
  per_visit: "per visit",
  per_day: "per day",
  per_claim: "per claim",
  lifetime: "lifetime",
  unspecified: "no period stated",
};
const eur = (n: number) => `€${n.toLocaleString("en-IE", { maximumFractionDigits: 2 })}`;
export const limitText = (l: Limit) =>
  `${l.money ? eur(l.money.amount) : `max ${l.max_count}`} · ${BASIS[l.basis]}`;
export const costText = (c: CostShare) => {
  const what =
    c.kind === "coinsurance" ? `${c.member_pct}% you pay` : `${c.money ? eur(c.money.amount) : "?"} ${c.kind === "excess" ? "excess" : "co-pay"}`;
  return `${what} · ${BASIS[c.basis]}`;
};
// "none" is something the document says; "not_stated" is silence. Never merge the two.
export const slotText = (status: Slot, items: string[]) =>
  status === "none" ? "None: the document says so" : status === "stated" ? items.join("; ") : "Not stated";
export const waitingText = (status: Slot, days: number | null) => slotText(status, [`${days} days`]);
