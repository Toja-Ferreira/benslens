// Gap flags, computed from a plan and its country's public baseline, never stored. No data imports, so node can test it.
import type { Status } from "./data";
import { labels, t } from "./i18n.ts";

// "unsettled" is not in the schema: the two readings differ, or the check found the agreed answer wrong.
export type PublicStatus = "covered" | "partial" | "not_covered" | "not_stated" | "unsettled";
export type Charge = "free" | "charged" | "not_stated" | "unsettled";
export type Level = "gap" | "check" | "ok" | "unconfirmed"; // the last is no flag at all: nothing may rest on it

export const PUBLIC_LABEL = labels<PublicStatus>({
  covered: ["Coberto", "Covered"],
  partial: ["Coberto em parte", "Partly covered"],
  not_covered: ["Não coberto", "Not covered"],
  not_stated: ["Não indicado nas nossas fontes", "Not stated in our sources"],
  unsettled: ["Não confirmado", "Not confirmed"],
});
export const CHARGE_LABEL = labels<Charge>({
  free: ["gratuito", "free"],
  charged: ["paga uma parte", "you pay part"],
  not_stated: ["custo não indicado", "cost not stated"],
  unsettled: ["custo não confirmado", "cost not confirmed"],
});
export const LEVEL_LABEL = labels<Level>({ gap: ["Lacuna", "Gap"], check: ["Verificar", "Check"], ok: ["Sem alerta", "No flag"], unconfirmed: ["Não confirmado", "Not confirmed"] });

const PLAN = labels<Exclude<Status, "covered">>({
  excluded: ["O plano exclui isto", "The plan excludes this"],
  optional_addon: ["O plano só tem isto como opção paga à parte", "The plan has this only as an optional add-on"],
  not_stated: ["O documento do plano não fala disto", "The plan's document does not mention this"],
  differs: ["Não confirmámos o que o plano diz", "We have not confirmed what the plan says"],
});
const PUBLIC = labels<PublicStatus>({
  covered: ["o sistema público cobre", "the public system covers it"],
  partial: ["o sistema público cobre só uma parte", "the public system covers only part of it"],
  not_covered: ["o sistema público não cobre", "the public system does not cover it"],
  not_stated: ["as nossas fontes não dizem se o sistema público cobre", "our sources do not say if the public system covers it"],
  unsettled: ["não conseguimos esclarecer se o sistema público cobre", "we could not settle if the public system covers it"],
});

export function gap(plan: Status, system: PublicStatus): { level: Level; text: string } {
  if (plan === "covered") return { level: "ok", text: t("O plano cobre isto.", "The plan covers this.") };
  const text = `${PLAN[plan]}; ${PUBLIC[system]}.`;
  if (plan === "differs" || system === "unsettled") return { level: "unconfirmed", text };
  if (system === "covered") return { level: "ok", text };
  const known = system === "partial" || system === "not_covered";
  return { level: plan === "excluded" && known ? "gap" : "check", text };
}
