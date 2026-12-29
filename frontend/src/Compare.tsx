import { useState } from "react";
import { AREA_LABEL, brand, COUNTRIES, COUNTRY_LABEL, STATUS_LABEL, costText, limitText, planFlags, plans, slotText, waitingText, type Area, type Evidence, type Plan } from "./data";
import { t } from "./i18n";
import { verdict } from "./same";

const name = (p: Plan) => `${brand(p.insurer)}: ${p.plan_name ?? p.product_name}`;

// Everything a reader would act on. null where the value is not confirmed: shown as a link, never compared.
export function lines(a: Area): [string, string | null, string?][] {
  if (a.status === "not_stated" || a.status === "excluded" || a.status === "differs") return [];
  return [
    [t("Limites", "Limits"), a.limits_status === "differs" ? null : slotText(a.limits_status, a.limits.map(limitText)) + (a.other_rows?.length ? t(" (só o primeiro; os outros na página do plano)", " (first item only; others on the plan's page)") : ""), "limits"],
    [t("Paga", "You pay"), a.cost_sharing_status === "differs" ? null : slotText(a.cost_sharing_status, a.cost_sharing.map(costText)), "cost_sharing"],
    [t("Carência", "Waiting"), a.waiting_status === "differs" ? null : waitingText(a.waiting_status, a.waiting_period_days), "waiting"],
  ];
}
const facts = (a: Area) => {
  if (a.status === "differs") return [null, null, null, null];
  const figures = lines(a).map(([, v]) => v);
  return [a.status, ...(figures.length ? figures : ["", "", ""])];
};
/** `name` is the value's name in the plan's `reasons` and `settled`: "area", "area.limits" or a fact about the plan. */
export const Unconfirmed = ({ plan, name }: { plan: Plan; name?: string }) => {
  const why = name && plan.reasons?.[name];
  return (
    <>
      <a className="text-check underline underline-offset-4" href={plan.source_url} target="_blank" rel="noreferrer">{t("Não confirmado: ver PDF", "Not confirmed: see the PDF")}</a>
      {why && <span className="block text-xs text-muted">{t(...why)}</span>}
    </>
  );
};
/** Marks a value that rests on Claude's judgement instead of two models agreeing. `name` as in Unconfirmed. */
export const Settled = ({ plan, name }: { plan: Plan; name: string }) => plan.settled?.includes(name) && (
  <> <span className="rounded-sm border border-rule px-1 text-[0.7rem] font-normal text-muted" title={t("Decidido pelo Claude a partir do PDF", "Settled by Claude from the PDF")}><span aria-hidden="true">C</span><span className="sr-only">{t("(decidido pelo Claude)", "(settled by Claude)")}</span></span></>
);
export const SettledKey = ({ plans }: { plans: Plan[] }) => plans.some((p) => p.settled?.length) && (
  <p className="py-2 text-xs text-muted"><span className="rounded-sm border border-rule px-1">C</span> {t("Decidido pelo Claude a partir do PDF. Num teste com respostas conhecidas, acertou em 52 de 63 valores destes (83%). Confirme a citação.", "Settled by Claude from the PDF. In a test with known answers, it got 52 of 63 such values right (83%). Check the quote.")}</p>
);

export function Quotes({ items, url, language }: { items: Evidence[]; url: string; language: string }) {
  if (!items.length) return <p className="text-sm text-muted">{t("Sem citação: o documento não o indica.", "No quote: not stated in this document.")}</p>;
  return (
    <ul className="space-y-2">
      {items.map((e, i) => (
        <li key={i} className="text-sm"><a href={`${url}#page=${e.page}`} target="_blank" rel="noreferrer" aria-label={t(`Abrir o documento na página ${e.page}`, `Open the source document at page ${e.page}`)} className="mr-2 inline-block rounded bg-accent-soft px-1.5 font-mono text-xs underline">p.{e.page}</a><q lang={language} className="italic">{e.quote}</q></li>
      ))}
    </ul>
  );
}

export default function Compare({ ids }: { ids?: string }) {
  const [onlyDiff, setOnlyDiff] = useState(false);
  const wanted = ids ? ids.split(",") : plans.filter((p) => p.country === "PT").slice(0, 2).map((p) => p.plan_id);
  const chosen = wanted.map((id) => plans.find((p) => p.plan_id === id)).filter((p) => p !== undefined);
  const set = (slot: number, id: string) => {
    const next: string[] = chosen.map((p) => p.plan_id);
    if (id) next[slot] = id;
    else next.splice(slot, 1);
    location.hash = `#/compare/${next.join(",")}`;
  };
  const filtering = onlyDiff && chosen.length > 1; // one plan has nothing to differ from
  const all = Object.keys(AREA_LABEL).map((area) => {
    const cells = chosen.map((p) => p.coverage.find((c) => c.area === area)!);
    return { area, cells, verdict: cells.length ? verdict(cells.map(facts)) : "same" };
  });
  const rows = all.filter((r) => !filtering || r.verdict === "different");
  const unknown = all.filter((r) => r.verdict === "unknown").length;

  return (
    <>
      <h1 className="text-3xl font-semibold tracking-tight">{t("Comparar planos", "Compare plans")}</h1>
      <p className="mt-2 max-w-2xl text-muted">{t("Até três planos, área a área. Só mostra o que cada documento diz; não inclui preços.", "Up to three plans, area by area. Only what each document states; prices are not included.")}</p>
      <div className="mt-6 flex flex-wrap items-end gap-3">
        {[0, 1, 2].slice(0, Math.min(chosen.length + 1, 3)).map((slot) => (
          <label key={slot} className="flex flex-col gap-1 text-sm">
            {t("Plano", "Plan")} {slot + 1}
            <select value={chosen[slot]?.plan_id ?? ""} onChange={(e) => set(slot, e.target.value)} className="min-h-11 w-72 max-w-full rounded border border-rule bg-card px-2">
              <option value="">{chosen[slot] ? t("Retirar este plano", "Remove this plan") : t("Juntar um plano…", "Add a plan…")}</option>
              {COUNTRIES.map((c) => (
                <optgroup key={c} label={COUNTRY_LABEL[c]}>
                  {plans.filter((p) => p.country === c).map((p) => (
                    <option key={p.plan_id} value={p.plan_id} disabled={chosen.some((x) => x.plan_id === p.plan_id)}>{name(p)}{p.automatic ? t(" (automático)", " (automatic)") : ""}</option>
                  ))}
                </optgroup>
              ))}
            </select>
          </label>
        ))}
        <label className="flex min-h-11 items-center gap-2 text-sm">
          <input type="checkbox" className="h-5 w-5" checked={filtering} disabled={chosen.length < 2} onChange={(e) => setOnlyDiff(e.target.checked)} /> {t("Mostrar só as diferenças", "Only show differences")}
        </label>
      </div>
      {filtering && (
        <p role="status" className="mt-3 text-sm text-muted">{t(`Áreas iguais escondidas: ${all.length - rows.length - unknown}.`, `Areas that read the same, hidden: ${all.length - rows.length - unknown}.`)}{unknown > 0 && t(` Áreas que não podemos comparar, por terem valores não confirmados: ${unknown}.`, ` Areas we cannot compare, because a value is not confirmed: ${unknown}.`)}</p>
      )}
      {new Set(chosen.map((p) => p.country)).size > 1 && (
        <p role="note" className="mt-4 border-l-4 border-check bg-card px-4 py-3 text-sm">{t("Estes planos são de países diferentes, com sistemas públicos diferentes. As mesmas palavras podem não significar a mesma cobertura.", "These plans are from different countries, with different public systems. The same words may not mean the same cover.")}</p>
      )}
      {chosen.length === 0 ? (
        <p className="mt-8 text-muted">{t("Escolha um plano para começar.", "Choose a plan to start.")}</p>
      ) : (
        <>
        <div className="mt-4"><SettledKey plans={chosen} /></div>
        <div className="mt-2 overflow-x-auto" tabIndex={0} role="region" aria-label={t("Tabela de comparação", "Comparison table")}>
          <table className="w-full min-w-[40rem] table-fixed border-collapse text-left text-sm">
            <thead>
              <tr className="border-b border-rule align-bottom">
                <th scope="col" className="w-40 py-2 pr-3 font-medium text-muted">{t("Área", "Area")}</th>
                {chosen.map((p) => (
                  <th key={p.plan_id} scope="col" className="py-2 pr-3 font-semibold">
                    <a className="underline underline-offset-4" href={`#/plan/${p.plan_id}/benefits`}>{name(p)}</a>
                    {planFlags(p).map((f) => <span key={f.key} className="block text-xs font-medium text-check">{f.short}</span>)}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.area} className="border-b border-rule align-top">
                  <th scope="row" className="py-3 pr-3 font-medium">{AREA_LABEL[r.area]}</th>
                  {r.cells.map((c, i) => (
                    <td key={chosen[i].plan_id} className="py-3 pr-3">
                      {c.status === "differs" ? <Unconfirmed plan={chosen[i]} name={c.area} /> : <span className={c.status === "covered" ? "font-medium text-covered" : c.status === "excluded" ? "font-medium text-excluded" : "text-muted"}>{STATUS_LABEL[c.status]}</span>}<Settled plan={chosen[i]} name={c.area} />
                      {lines(c).map(([k, v, slot]) => (
                        <span key={k} className={`block ${v === t("Não indicado", "Not stated") ? "text-muted" : ""}`}><span className="text-muted">{k}: </span>{v ?? <Unconfirmed plan={chosen[i]} name={`${c.area}.${slot}`} />}<Settled plan={chosen[i]} name={`${c.area}.${slot}`} /></span>
                      ))}
                    </td>
                  ))}
                </tr>
              ))}
              {rows.length === 0 && <tr><td colSpan={chosen.length + 1} className="py-6 text-muted">{unknown ? t("Não há diferenças confirmadas entre estes planos.", "No confirmed differences between these plans.") : t("Não há diferenças entre estes planos.", "No differences between these plans.")}</td></tr>}
            </tbody>
          </table>
        </div>
        </>
      )}
    </>
  );
}
