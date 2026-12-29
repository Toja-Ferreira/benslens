import { AREA_LABEL, STATUS_LABEL, brand, evidenceOf, planFlags, plans, unreadPlans, type Area, type Status } from "./data";
import { Quotes, Settled, SettledKey, Unconfirmed, lines } from "./Compare";
import { labels, t } from "./i18n";

const PT = plans.filter((p) => p.country === "PT"); // already in alphabetical order: never ranked
const ORDER: Status[] = ["covered", "optional_addon", "differs", "excluded", "not_stated"];
const NOTE = labels<Status>({
  covered: ["", ""],
  optional_addon: ["Só se contratar esta cobertura à parte.", "Only if you add this cover."],
  differs: ["Não conseguimos confirmar o que o documento diz.", "We could not confirm what the document says."],
  excluded: ["O documento diz que o plano não cobre isto.", "The document says the plan does not cover this."],
  not_stated: ["O documento não fala disto. Não quer dizer que esteja excluído: pergunte à seguradora.", "The document does not mention this. That does not mean it is excluded: ask the insurer."],
});
const says = (rows: { a: Area }[]) => rows.filter((r) => r.a.cost_sharing_status === "stated" || r.a.cost_sharing_status === "none").length;
const COLUMNS = "md:grid-cols-[1.4fr_1.3fr_1.2fr_0.9fr]";

/** One benefit across every Portuguese plan we have read. Facts only: no order of merit. */
export default function Need({ area: wanted }: { area?: string }) {
  const area = wanted && wanted in AREA_LABEL ? wanted : "dental";
  const rows = PT.map((plan) => ({ plan, a: plan.coverage.find((c) => c.area === area)! }));
  const unread = unreadPlans.filter((p) => p.country === "PT").length;
  return (
    <>
      <h1 className="text-3xl font-semibold tracking-tight">{t("Que planos cobrem", "Which plans cover")}: {AREA_LABEL[area]}</h1>
      <p className="mt-2 max-w-2xl text-muted">{t(
        `O que dizem os documentos de ${PT.length} planos portugueses, por ordem alfabética. Não é uma recomendação e não inclui preços.`,
        `What the documents of ${PT.length} Portuguese plans say, in alphabetical order. This is not a recommendation, and prices are not included.`,
      )}</p>
      <label className="mt-6 flex w-fit max-w-full flex-col gap-1 text-sm">
        {t("Quero saber de", "I want to know about")}
        <select value={area} onChange={(e) => { location.hash = `#/need/${e.target.value}`; }} className="min-h-11 w-72 max-w-full rounded border border-rule bg-card px-2 text-base">
          {Object.entries(AREA_LABEL).map(([key, text]) => <option key={key} value={key}>{text}</option>)}
        </select>
      </label>
      <p className="mt-4 max-w-2xl text-sm text-muted">{t("Os dados foram lidos por software e a maior parte não foi revista por uma pessoa. Abra a fonte para ver a frase do documento.", "The data was read by software and most of it was not reviewed by a person. Open the source to see the document's words.")}</p>
      <SettledKey plans={PT} />
      {ORDER.map((status) => {
        const group = rows.filter((r) => r.a.status === status);
        return group.length > 0 && (
          <section key={status} className="mt-8">
            <h2 className="text-lg font-semibold">{STATUS_LABEL[status]} ({group.length})</h2>
            {status === "covered" && <p className="max-w-2xl text-sm text-muted">{t(
              `Dizem quanto paga: ${says(group)} de ${group.length}. Nos outros, a página do plano tem as perguntas a fazer à seguradora.`,
              `Say what you pay: ${says(group)} of ${group.length}. For the others, the plan's page lists what to ask the insurer.`,
            )}</p>}
            {NOTE[status] && <p className="text-sm text-muted">{NOTE[status]}</p>}
            <ul className="mt-2 border-t border-rule">
              {group.map(({ plan, a }) => (
                <li key={plan.plan_id} className="border-b border-rule py-3 text-sm">
                  <div className={`grid gap-x-5 gap-y-1 ${COLUMNS}`}>
                    <a href={`#/plan/${plan.plan_id}/benefits`} className="group">
                      <span className="block text-base font-medium underline-offset-4 group-hover:underline">{brand(plan.insurer)}</span>
                      <span className="text-muted">{plan.plan_name ?? plan.product_name}{plan.is_group_product ? t(" · Empresas", " · Group") : ""}</span>
                    </a>
                    {status === "differs" ? <span className="md:col-span-3"><Unconfirmed plan={plan} name={area} /></span> : lines(a).map(([label, value, slot]) => (
                      <span key={label} className={value === STATUS_LABEL.not_stated ? "text-muted" : "font-medium"}><span className="text-xs font-normal text-muted md:block">{label}<span className="md:hidden">: </span></span>{value ?? <Unconfirmed plan={plan} name={`${area}.${slot}`} />}<Settled plan={plan} name={`${area}.${slot}`} /></span>
                    ))}
                  </div>
                  {evidenceOf(a).length > 0 && (
                    <details>
                      <summary className="min-h-11 w-fit cursor-pointer py-3 text-accent md:min-h-0 md:py-1">{t("Ver fonte", "Show source")}<Settled plan={plan} name={area} /><span className="sr-only">: {brand(plan.insurer)}, {plan.plan_name ?? plan.product_name}</span></summary>
                      <div className="mb-2 bg-card px-4 py-3">
                        <Quotes items={evidenceOf(a)} url={plan.source_url} language={plan.language} />
                        {planFlags(plan).length > 0 && <p className="mt-3 text-xs text-check">{t("Avisos", "Flags")}: {planFlags(plan).map((f) => f.short).join(" · ")}</p>}
                      </div>
                    </details>
                  )}
                </li>
              ))}
            </ul>
          </section>
        );
      })}
      {unread > 0 && <p className="mt-8 text-sm text-muted">{t(`Outros ${unread} planos portugueses não estão aqui, porque não conseguimos ler o documento. `, `Another ${unread} Portuguese plans are not here, because we could not read their document. `)}<a href="#/plans/PT" className="text-accent underline underline-offset-4">{t("Ver a lista completa", "See the full list")}</a></p>}
    </>
  );
}
