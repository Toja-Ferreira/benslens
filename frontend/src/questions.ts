// What to ask the insurer: the things a plan's document leaves out. No data imports, so node can test it.
import type { Plan } from "./data";
import { t } from "./i18n.ts";

/** Questions for one plan, most useful first. `label` names a benefit. */
export function questions(plan: Pick<Plan, "coverage" | "general_waiting_status" | "network_model">, label: (area: string) => string): string[] {
  const has = plan.coverage.filter((a) => a.status === "covered" || a.status === "optional_addon");
  const open = (slot: "limits_status" | "cost_sharing_status" | "waiting_status") => has.filter((a) => a[slot] === "not_stated" || a[slot] === "differs");
  const list = (areas: { area: string }[]) => areas.map((a) => label(a.area)).join(", ");
  const names = (areas: { area: string }[]) => areas.length === has.length && has.length > 3 ? t(" todos os benefícios que o plano cobre", " every benefit the plan covers") : `: ${list(areas)}`;
  const pay = open("cost_sharing_status"), limit = open("limits_status");
  const wait = plan.general_waiting_status === "stated" || plan.general_waiting_status === "none" ? [] : open("waiting_status");
  const period = has.filter((a) => a.limits.some((l) => l.basis === "unspecified"));
  // A dental-only plan is silent on hospital care for a reason, so ask only of plans that cover a hospital stay.
  const silent = has.some((a) => a.area === "inpatient") ? plan.coverage.filter((a) => a.status === "not_stated" || a.status === "differs") : [];
  return [
    pay.length > 0 && t(`Quanto pago do meu bolso em${names(pay)}?`, `What do I pay myself for${names(pay)}?`),
    plan.network_model === "mixed" && t("Se for a um médico fora da rede, que parte me devolvem e até que valor?", "If I see a doctor outside the network, what share do I get back, and up to what amount?"),
    wait.length > 0 && t(`Quanto tempo tenho de esperar até poder usar${names(wait)}?`, `How long must I wait before I can use${names(wait)}?`),
    limit.length > 0 && t(`Há um limite de valor ou de número de vezes em${names(limit)}?`, `Is there a limit on the amount or the number of times for${names(limit)}?`),
    period.length > 0 && t(`O limite é por ano, e é partilhado com outros benefícios, em${names(period)}?`, `Is the limit per year, and is it shared with other benefits, for${names(period)}?`),
    silent.length > 0 && t(`O plano cobre: ${list(silent)}?`, `Does the plan cover: ${list(silent)}?`),
  ].filter((q) => q !== false);
}
