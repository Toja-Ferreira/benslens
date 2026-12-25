// Gap flags, computed from a plan and its country's public baseline, never stored. No data imports, so node can test it.
import type { Status } from "./data";

// "unsettled" is not in the schema: the two readings differ, or the check found the agreed answer wrong.
export type PublicStatus = "covered" | "partial" | "not_covered" | "not_stated" | "unsettled";
export type Charge = "free" | "charged" | "not_stated" | "unsettled";
export type Level = "gap" | "check" | "ok";

export const PUBLIC_LABEL: Record<PublicStatus, string> = {
  covered: "Covered",
  partial: "Partly covered",
  not_covered: "Not covered",
  not_stated: "Not stated in our sources",
  unsettled: "Not settled",
};
export const CHARGE_LABEL: Record<Charge, string> = {
  free: "free",
  charged: "you pay part",
  not_stated: "cost not stated",
  unsettled: "cost not settled",
};
export const LEVEL_LABEL: Record<Level, string> = { gap: "Gap", check: "Check", ok: "No flag" };

const PLAN: Record<Exclude<Status, "covered">, string> = {
  excluded: "The plan excludes this",
  optional_addon: "The plan has this only as an optional add-on",
  not_stated: "The plan's document does not mention this",
  differs: "Our two readings of the plan differ on this",
};
const PUBLIC: Record<PublicStatus, string> = {
  covered: "the public system covers it",
  partial: "the public system covers only part of it",
  not_covered: "the public system does not cover it",
  not_stated: "our sources do not say if the public system covers it",
  unsettled: "we could not settle if the public system covers it",
};

export function gap(plan: Status, system: PublicStatus): { level: Level; text: string } {
  if (plan === "covered") return { level: "ok", text: "The plan covers this." };
  const text = `${PLAN[plan]}; ${PUBLIC[system]}.`;
  if (system === "covered") return { level: "ok", text };
  const known = system === "partial" || system === "not_covered";
  return { level: plan === "excluded" && known ? "gap" : "check", text };
}
