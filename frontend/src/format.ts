// Plain-language rendering of label values. No data imports, so node can test it directly.
import type { Basis, CostShare, Limit, Slot, Status } from "./data";
import { labels, t } from "./i18n.ts";

export const STATUS_LABEL = labels<Status>({
  covered: ["Coberto", "Covered"],
  optional_addon: ["Opcional, pago à parte", "Optional add-on"],
  excluded: ["Excluído", "Excluded"],
  not_stated: ["Não indicado", "Not stated"],
  differs: ["Leituras diferentes", "Readings differ"],
});
const BASIS = labels<Basis>({
  per_year: ["por ano", "per year"],
  per_month: ["por mês", "per month"],
  per_24_months: ["por 24 meses", "per 24 months"],
  per_event: ["por ocorrência", "per event"],
  per_visit: ["por consulta ou ato", "per visit"],
  per_day: ["por dia", "per day"],
  per_claim: ["por pedido de reembolso", "per claim"],
  per_prescription: ["por receita", "per prescription"],
  lifetime: ["para toda a vida", "lifetime"],
  other: ["período na citação", "period in the quote"],
  unspecified: ["sem período indicado", "no period stated"],
});
// The periods used in data/caveats.json, which are written in English.
export const PERIOD: Record<string, string> = labels({
  "per 24 months": ["por 24 meses", "per 24 months"],
  "per month": ["por mês", "per month"],
  "per prescription": ["por receita", "per prescription"],
  "no period stated": ["sem período indicado", "no period stated"],
});
const eur = (n: number) => t(`${n.toLocaleString("pt-PT", { maximumFractionDigits: 2 })} €`, `€${n.toLocaleString("en-IE", { maximumFractionDigits: 2 })}`);
const period = (x: Limit | CostShare) => (x.period ? PERIOD[x.period] ?? x.period : BASIS[x.basis]);
export const limitText = (l: Limit) => `${l.money ? eur(l.money.amount) : t(`máx. ${l.max_count}`, `max ${l.max_count}`)} · ${period(l)}`;
export const costText = (c: CostShare) => {
  const money = c.money ? eur(c.money.amount) : "?";
  const what =
    c.kind === "coinsurance" ? t(`${c.member_pct}% do custo`, `${c.member_pct}% you pay`)
    : c.kind === "excess" ? t(`${money} de franquia`, `${money} excess`)
    : t(`${money} de copagamento`, `${money} co-pay`);
  return `${what} · ${period(c)}`;
};
export const daysText = (days: number | null) => t(`${days} dias`, `${days} days`);
// "none" is something the document says; "not_stated" is silence; "differs" is two readings. Never merge them.
export const slotText = (status: Slot, items: string[]) =>
  status === "none" ? t("Nenhum: o documento diz isso", "None: the document says so")
  : status === "differs" ? t("Leituras diferentes: veja a fonte", "Readings differ: check the source")
  : status === "stated" ? items.join("; ")
  : t("Não indicado", "Not stated");
export const waitingText = (status: Slot, days: number | null) => slotText(status, [daysText(days)]);
