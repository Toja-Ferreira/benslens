import { useEffect, useMemo, useState, type ReactNode } from "react";
import {
  AREA_LABEL, brand, COUNTRIES, COUNTRY_LABEL, DOC_LABEL, PUBLIC_NAME, STATUS_LABEL, costText, baselines, covered, daysText, evidenceOf, lastCheck, limitText, planFlags, plans, slotText, unconfirmed, unreadPlans, waitingText,
  type Area, type Baseline, type Plan, type PublicArea, type Slot, type Status,
} from "./data";
import Chat from "./Chat";
import Compare, { Quotes, Settled, SettledKey, Unconfirmed } from "./Compare";
import Need from "./Need";
import { CHARGE_LABEL, LEVEL_LABEL, PUBLIC_LABEL, gap, type Level } from "./gaps";
import { whyUnread, type Shown } from "./flags";
import { labels, lang, setLang, t, type Lang } from "./i18n";
import { questions } from "./questions";
import { reportUrl } from "./report";

// The public site has no server, so `npm run build:static` leaves the chat out and opens on the plans.
const HAS_CHAT = import.meta.env.VITE_STATIC !== "1";

const STATUS_COLOR: Record<Status, string> = {
  covered: "var(--color-covered)",
  optional_addon: "var(--color-optional)",
  excluded: "var(--color-excluded)",
  not_stated: "var(--color-unstated)",
  differs: "var(--color-differs)",
};

function useHash() {
  const [hash, setHash] = useState(location.hash || "#/");
  useEffect(() => {
    const on = () => { setHash(location.hash || "#/"); window.scrollTo(0, 0); };
    addEventListener("hashchange", on);
    return () => removeEventListener("hashchange", on);
  }, []);
  return hash;
}

const isCountry = (c: string | undefined): c is Plan["country"] => COUNTRIES.some((x) => x === c);

export default function App() {
  const hash = useHash();
  const [current, setCurrent] = useState<Lang>(lang); // redraws the page when the language changes
  useEffect(() => {
    document.documentElement.lang = t("pt-PT", "en");
    document.title = t("benslens: o que cobre cada seguro de saúde?", "benslens: what does each health plan cover?");
  }, [current]);
  const [, route, id, tab] = hash.split("/");
  const plan = route === "plan" ? plans.find((p) => p.plan_id === id) : undefined;
  const country = plan?.country ?? (isCountry(id) ? id : "PT");
  const page = route === "compare" || route === "need" || route === "public" || (route === "ask" && HAS_CHAT) ? route : "plans";
  const link = (to: string, name: string, text: string) => <a className="py-2.5" href={to} aria-current={page === name ? "page" : undefined}>{text}</a>;
  return (
    <>
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:bg-card focus:p-2">{t("Saltar para o conteúdo", "Skip to content")}</a>
      <header className="border-b border-rule">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-x-5 px-5 py-3">
          <a href="#/" className="py-2 text-lg font-semibold tracking-tight">benslens</a>
          <nav className="order-last flex w-full gap-5 text-sm sm:order-none sm:ml-auto sm:w-auto" aria-label={t("Principal", "Main")}>
            {link(`#/plans/${country}`, "plans", t("Planos", "Plans"))}
            {link("#/need", "need", t("Por benefício", "By benefit"))}
            {link("#/compare", "compare", t("Comparar", "Compare"))}
            {link(`#/public/${country}`, "public", country === "PT" ? "SNS" : t("Sistema público", "Public healthcare"))}
            {HAS_CHAT && link("#/ask", "ask", t("Perguntar", "Ask"))}
          </nav>
          <div className="flex text-sm" role="group" aria-label={t("Língua", "Language")}>
            {(["pt", "en"] as const).map((l) => (
              <button key={l} lang={l === "pt" ? "pt-PT" : "en"} aria-label={l === "pt" ? "Português" : "English"} aria-pressed={current === l} onClick={() => { setLang(l); setCurrent(l); }}
                className={`min-h-11 min-w-11 rounded ${current === l ? "font-semibold underline underline-offset-4" : "text-muted"}`}>{l.toUpperCase()}</button>
            ))}
          </div>
        </div>
      </header>
      <main id="main" className="mx-auto max-w-6xl px-5 pb-24 pt-8">
        {page === "compare" ? <Compare ids={id} /> : page === "need" ? <Need area={id} /> : page === "public" ? <PublicView country={country} /> : page === "ask" ? <Chat />
          : plan ? <PlanView plan={plan} tab={tab || "benefits"} /> : <PlanList country={id === "all" ? "all" : country} />}
      </main>
      <footer className="border-t border-rule">
        <p className="mx-auto max-w-6xl px-5 py-6 text-sm text-muted">
          <b>{t("Isto não é um conselho.", "This is not advice.")}</b>{" "}
          {t(
            "O benslens é um projeto pessoal, sem ligação a nenhuma seguradora. Os dados foram lidos por software e podem estar errados ou desatualizados. Confirme com a seguradora antes de decidir. Cada valor tem uma ligação para o documento de onde veio.",
            "benslens is a personal project, not linked to any insurer. Its data was read by software and can be wrong or out of date. Confirm with the insurer before you decide. Each value links to the document it came from.",
          )}
          {lastCheck && t(` Última procura de alterações nos documentos: ${lastCheck}.`, ` Documents last checked for changes on ${lastCheck}.`)}
        </p>
      </footer>
    </>
  );
}

const Flags = ({ items }: { items: Shown[] }) => items.length > 0 && (
  <span className="mt-0.5 block text-xs text-check">{items.map((f) => f.short).join(" · ")}</span>
);

function Strip({ plan }: { plan: Plan }) {
  return (
    <span className="flex gap-[3px]" role="img" aria-label={t(`${covered(plan)} de 15 áreas cobertas`, `${covered(plan)} of 15 areas covered`)}>
      {plan.coverage.map((a) => (
        <span key={a.area} title={`${AREA_LABEL[a.area]}: ${STATUS_LABEL[a.status]}`} className="h-4 w-2 rounded-[1px]" style={{ background: STATUS_COLOR[a.status] }} />
      ))}
    </span>
  );
}

const chip = (on: boolean) => `inline-flex min-h-11 items-center rounded-full border px-4 text-sm ${on ? "border-accent bg-accent text-white" : "border-rule bg-card"}`;
const plain = (s: string) => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase(); // "saude" finds "Saúde"

// One value beside the insurer's own words. A reference answer whose quote holds the figure.
// "For companies" comes from the name of the insurer's file (ipid-medis-pme): the text does not say it.
function Example() {
  const plan = plans.find((p) => p.plan_id === "pt_medis_pme");
  const area = plan?.coverage.find((a) => a.area === "inpatient");
  const limit = area?.limits[0];
  if (!plan || !area || !limit) return null;
  const [amount, period] = limitText(limit).split(" · ");
  const { page, quote } = limit.evidence[0];
  return (
    <aside aria-label={t("Exemplo", "Example")} className="rounded border border-rule bg-card p-5">
      <p className="text-sm text-muted">{t("Exemplo", "Example")}: {plan.plan_name ?? plan.product_name}{t(", para empresas", ", for companies")}<Flags items={planFlags(plan)} /></p>
      <p className="mt-3 text-sm font-medium">{AREA_LABEL[area.area]}: {t("paga até", "pays up to")}</p>
      <p><span className="text-4xl font-semibold tracking-tight">{amount}</span> <span className="text-sm text-muted">{period}</span></p>
      <blockquote className="mt-4 border-l-4 border-accent pl-3">
        <q lang={plan.language} className="italic">{quote}</q>
        <a href={`${plan.source_url}#page=${page}`} target="_blank" rel="noreferrer" className="mt-1 block w-fit text-sm text-accent underline underline-offset-4">{t(`Documento da ${brand(plan.insurer)}, página ${page} ↗`, `${brand(plan.insurer)}'s document, page ${page} ↗`)}</a>
      </blockquote>
      <a href={`#/plan/${plan.plan_id}/benefits`} className="mt-3 inline-block py-2 text-sm text-accent underline underline-offset-4">{t("Ver o plano completo →", "See the whole plan →")}</a>
    </aside>
  );
}

function PlanList({ country }: { country: Plan["country"] | "all" }) {
  const [q, setQ] = useState("");
  const shown = useMemo(
    () => plans.filter((p) => (country === "all" || p.country === country) && plain(`${brand(p.insurer)} ${p.insurer} ${p.product_name} ${p.plan_name ?? ""}`).includes(plain(q))),
    [country, q],
  );
  const here = plans.filter((p) => country === "all" || p.country === country);
  const unread = unreadPlans.filter((p) => (country === "all" || p.country === country) && plain(`${brand(p.insurer)} ${p.insurer} ${p.plan}`).includes(plain(q)));
  const auto = here.filter((p) => p.automatic).length;
  return (
    <>
      <div className={country === "PT" ? "grid items-start gap-x-12 gap-y-6 lg:grid-cols-[1fr_24rem]" : ""}>
      <div>
      <h1 className="max-w-3xl text-3xl font-semibold tracking-tight sm:text-4xl">{t("O que cobre cada seguro de saúde, e onde é que o diz?", "What does each health plan cover, and where does it say so?")}</h1>
      <p className="mt-3 max-w-2xl text-muted">{t("Abra um plano para ver o que cobre, com a página e as palavras do documento da seguradora. Não inclui preços.", "Open a plan to see what it covers, with the page and words of the insurer's document. Prices are not included.")}</p>
      {country !== "all" && (
        <a href={`#/public/${country}`} className="mt-5 inline-flex min-h-11 items-center rounded border border-accent bg-accent-soft px-4 py-2 font-medium text-accent">
          {country === "PT" ? t("Veja primeiro o que o SNS já cobre →", "See first what the SNS already covers →") : t("Veja primeiro o que o sistema público já cobre →", "See first what public healthcare already covers →")}
        </a>
      )}
      {country === "PT" && (
        <nav className="mt-6" aria-label={t("Procurar por benefício", "Find by benefit")}>
          <p className="text-sm font-medium">{t("Quero saber de", "I want to know about")}</p>
          <div className="mt-2 flex flex-wrap gap-2">
            {["dental", "maternity", "inpatient", "outpatient_specialist", "mental_health", "optical"].map((a) => <a key={a} href={`#/need/${a}`} className={chip(false)}>{AREA_LABEL[a]}</a>)}
            <a href="#/need" className="inline-flex min-h-11 items-center px-2 text-sm text-accent underline underline-offset-4">{t("Outros", "Others")}</a>
          </div>
        </nav>
      )}
      </div>
      {country === "PT" && <Example />}
      </div>
      <div className="mt-6 flex flex-wrap items-center gap-3">
        <nav className="flex flex-wrap gap-2" aria-label={t("País", "Country")}>
          {[...COUNTRIES, "all" as const].map((c) => (
            <a key={c} href={`#/plans/${c}`} aria-current={country === c ? "true" : undefined} className={chip(country === c)}>{c === "all" ? t("Todos", "All") : COUNTRY_LABEL[c]}</a>
          ))}
        </nav>
        <input value={q} onChange={(e) => setQ(e.target.value)} aria-label={t("Procurar seguradora ou plano", "Search insurer or plan")} placeholder={t("Procurar seguradora ou plano", "Search insurer or plan")} className="min-h-11 w-full rounded border border-rule bg-card px-3 sm:ml-auto sm:w-64" />
      </div>
      <details className="mt-4 max-w-2xl text-sm text-muted">
        <summary className="min-h-11 w-fit cursor-pointer py-3 text-accent underline underline-offset-4">{t("Posso confiar nestes dados?", "Can I trust this data?")}</summary>
        <p>{t(
          `Só em parte. Dos ${here.length} planos desta lista, ${here.length - auto} são respostas de referência: dois modelos leram cada documento, as diferenças foram resolvidas e só uma parte foi verificada à mão. Os outros ${auto} foram lidos por dois modelos em separado e ninguém os reviu. Mostramos todos os planos que encontrámos, e os avisos de cada um estão na sua página. Quando os modelos não coincidem, sabemos que o valor está errado ou não o conseguimos verificar, aparece «Não confirmado» e uma ligação para o PDF. Exceto nos planos irlandeses, o Claude voltou ao PDF e decidiu muitos desses valores: estão marcados, porque são a leitura de um só modelo. Confirme sempre a citação.`,
          `Only in part. Of the ${here.length} plans in this list, ${here.length - auto} are reference answers: two models read each document, differences were settled, and only part was checked by hand. The other ${auto} were read by two models apart and nobody has reviewed them. We show every plan we found, and the flags of each one are on its page. Where the models differ, or a value is known to be wrong or cannot be checked, you see "Not confirmed" and a link to the PDF. Except in the Irish plans, Claude went back to the PDF and settled many of those values: they are marked, because they are one model's reading. Always check the quote.`,
        )}</p>
      </details>
      <p className="mt-3 flex flex-wrap gap-x-5 gap-y-1 text-sm text-muted" aria-label={t("Legenda", "Legend")}>
        {(Object.keys(STATUS_LABEL) as Status[]).map((s) => (
          <span key={s} className="flex items-center gap-2"><span className="h-3 w-3 rounded-[1px]" style={{ background: STATUS_COLOR[s] }} />{STATUS_LABEL[s]}</span>
        ))}
        <span>{t("Uma barra por área, sempre pela mesma ordem.", "One bar per area, always in the same order.")}</span>
      </p>
      <ul className="mt-3 border-t border-rule">
        {shown.map((p) => (
          <li key={p.plan_id} className="border-b border-rule">
            <a href={`#/plan/${p.plan_id}/benefits`} className="row-hover grid grid-cols-1 items-center gap-x-6 gap-y-2 px-2 py-4 sm:grid-cols-[2fr_1fr_auto]">
              <span>
                <span className="block font-medium">{brand(p.insurer)}</span>
                <span className="block text-sm text-muted">{p.plan_name ?? p.product_name}</span>
              </span>
              <span className="text-sm text-muted">{COUNTRY_LABEL[p.country]} · {DOC_LABEL[p.doc_type]}{p.is_group_product ? t(" · Empresas", " · Group") : ""}</span>
              <span className="flex items-center gap-3"><Strip plan={p} /><span className="w-24 text-sm"><b>{covered(p)}</b> {t("de 15 áreas", "of 15 covered")}{unconfirmed(p) > 0 && <span className="block text-xs text-check">{t(`${unconfirmed(p)} por confirmar`, `${unconfirmed(p)} not confirmed`)}</span>}</span></span>
            </a>
          </li>
        ))}
        {unread.map((p) => (
          <li key={p.id} className="border-b border-rule">
            <a href={p.url} target="_blank" rel="noreferrer" className="row-hover grid grid-cols-1 items-center gap-x-6 gap-y-2 px-2 py-4 sm:grid-cols-[2fr_1fr_auto]">
              <span>
                <span className="block font-medium">{brand(p.insurer)}</span>
                <span className="block text-sm text-muted">{p.plan}</span>
                <Flags items={[whyUnread(p.why)]} />
              </span>
              <span className="text-sm text-muted">{COUNTRY_LABEL[p.country]}</span>
              <span className="text-sm text-accent underline underline-offset-4">{p.why === "dead" ? t("Site da seguradora ↗", "Insurer's site ↗") : t("Documento original ↗", "Original document ↗")}</span>
            </a>
          </li>
        ))}
        {shown.length + unread.length === 0 && <li className="py-8 text-muted">{t("Nenhum plano corresponde. Limpe a pesquisa ou escolha outro país.", "No plan matches. Clear the search or pick another country.")}</li>}
      </ul>
    </>
  );
}

const TABS = labels({ benefits: ["Coberturas", "Benefits by area"], baseline: ["Comparar com o", "Against"], gaps: ["Alertas", "Gap flags"] });

function PlanView({ plan, tab }: { plan: Plan; tab: string }) {
  return (
    <>
      <a href={`#/plans/${plan.country}`} className="text-sm text-accent underline underline-offset-4">{t("← Todos os planos", "← All plans")}</a>
      <h1 className="mt-3 text-3xl font-semibold tracking-tight">{brand(plan.insurer)}</h1>
      <p className="text-muted">{plan.plan_name ?? plan.product_name} · {COUNTRY_LABEL[plan.country]} · <a className="text-accent underline underline-offset-4" href={plan.source_url} target="_blank" rel="noreferrer">{t("documento original (PDF)", "original document (PDF)")}</a></p>
      {brand(plan.insurer) !== plan.insurer && <p className="text-xs text-muted">{t("Seguradora", "Insurer")}: {plan.insurer}</p>}
      {planFlags(plan).length > 0 && (
        <details className="mt-3 max-w-2xl text-sm">
          <summary className="min-h-11 cursor-pointer py-3 text-check">{t("Avisos", "Flags")}: {planFlags(plan).map((f) => f.short).join(" · ")}</summary>
          <ul className="space-y-2 border-l-4 border-check bg-card px-4 py-3">
            {planFlags(plan).map((f) => <li key={f.key}><b className="inline-block first-letter:uppercase">{f.short}.</b> {f.long}</li>)}
          </ul>
        </details>
      )}
      {plan.tier_count > 1 && <p className="mt-2 max-w-2xl text-sm text-muted">{t(`O documento descreve ${plan.tier_count} opções. Só mostramos a que está indicada no nome.`, `The document describes ${plan.tier_count} tiers. Only the one in the name is shown.`)}</p>}
      <nav className="mt-6 flex gap-1 border-b border-rule" aria-label={t("Vistas do plano", "Plan views")}>
        {(Object.keys(TABS) as (keyof typeof TABS)[]).map((key) => (
          <a key={key} href={`#/plan/${plan.plan_id}/${key}`} aria-current={tab === key ? "page" : undefined}
            className={`min-h-11 border-b-2 px-4 py-2.5 text-sm ${tab === key ? "border-accent font-medium" : "border-transparent text-muted"}`}>{TABS[key]}{key === "baseline" && ` ${PUBLIC_NAME[plan.country]}`}</a>
        ))}
      </nav>
      <div className="mt-6">
        {tab === "benefits" && <Benefits plan={plan} />}
        {tab === "baseline" && <AgainstPublic plan={plan} />}
        {tab === "gaps" && <Gaps plan={plan} />}
      </div>
    </>
  );
}

const noFigures = (a: Area) => a.status === "not_stated" || a.status === "excluded" || a.status === "differs";
const factText = (status: Slot, value: string | null) => value ?? (status === "none" ? t("Nenhum", "None") : STATUS_LABEL.not_stated);

function Ask({ plan }: { plan: Plan }) {
  const [copied, setCopied] = useState(false);
  const list = questions(plan, (area) => AREA_LABEL[area].toLowerCase());
  if (!list.length || plan.country === "IE") return null;
  const text = `${plan.plan_name ?? plan.product_name}\n\n${list.map((q) => `- ${q}`).join("\n")}`;
  return (
    <details className="border-b border-rule text-sm">
      <summary className="min-h-11 cursor-pointer py-3 font-medium text-accent">{t("O que perguntar à seguradora", "What to ask the insurer")} ({list.length})</summary>
      <p className="max-w-2xl text-muted">{t("O que o documento não diz, ou não conseguimos confirmar.", "What the document leaves out, or we could not confirm.")}</p>
      <ul className="mt-2 max-w-3xl list-disc space-y-1.5 pl-5">{list.map((q) => <li key={q}>{q}</li>)}</ul>
      <button onClick={() => navigator.clipboard.writeText(text).then(() => setCopied(true), () => setCopied(false))} className="my-3 min-h-11 rounded border border-accent px-4 text-accent">
        <span role="status">{copied ? t("Copiado", "Copied") : t("Copiar perguntas", "Copy the questions")}</span>
      </button>
    </details>
  );
}

function Benefits({ plan }: { plan: Plan }) {
  const [open, setOpen] = useState<string | null>(null);
  const pdf = (name?: string) => <Unconfirmed plan={plan} name={name} />;
  const exclusions = plan.exclusions.filter((x) => !x.differs);
  return (
    <>
      <dl className="grid grid-cols-2 gap-x-6 gap-y-3 border-b border-rule pb-6 text-sm sm:grid-cols-5">
        <Fact k={t("Como se acede aos cuidados", "How care is accessed")} v={plan.network_model === "differs" ? pdf("network_model") : <>{NETWORK[plan.network_model] ?? STATUS_LABEL.not_stated}<Settled plan={plan} name="network_model" /></>} />
        <Fact k={t("Onde é válido", "Where covered")} v={plan.territorial_scope === "differs" ? pdf("territorial_scope") : <>{SCOPE[plan.territorial_scope] ?? STATUS_LABEL.not_stated}<Settled plan={plan} name="territorial_scope" /></>} />
        <Fact k={t("Limite anual global", "Overall annual limit")} v={plan.overall_limit_status === "differs" ? pdf("overall_annual_limit") : <>{factText(plan.overall_limit_status, plan.overall_annual_limit && limitText(plan.overall_annual_limit))}<Settled plan={plan} name="overall_annual_limit" /></>} />
        <Fact k={t("Franquia geral", "Plan-wide excess")} v={plan.general_excess_status === "differs" ? pdf("general_excess") : <>{factText(plan.general_excess_status, plan.general_excess && costText(plan.general_excess))}<Settled plan={plan} name="general_excess" /></>} />
        <Fact k={t("Carência geral", "General waiting")} v={plan.general_waiting_status === "differs" ? pdf("general_waiting_period_days") : <>{factText(plan.general_waiting_status, plan.general_waiting_period_days ? daysText(plan.general_waiting_period_days) : null)}<Settled plan={plan} name="general_waiting_period_days" /></>} />
      </dl>
      <Ask plan={plan} />
      <div className="hidden grid-cols-[1.1fr_1fr_1.5fr_1.3fr_0.8fr_6.5rem] gap-4 border-b border-rule py-2 text-xs uppercase tracking-wide text-muted md:grid">
        <span>{t("Área", "Area")}</span><span>{t("Estado", "Status")}</span><span>{t("Limites", "Limits")}</span><span>{t("Paga", "You pay")}</span><span>{t("Carência", "Waiting")}</span><span aria-hidden="true">{t("Fonte", "Source")}</span>
      </div>
      <p className="py-2 text-xs text-muted">{t("«Comunicar um erro» abre um pedido público no GitHub, já preenchido. Precisa de uma conta GitHub.", '"Report a mistake" opens a public GitHub issue, already filled in. You need a GitHub account.')}</p>
      <SettledKey plans={[plan]} />
      <ul>
        {plan.coverage.map((a) => (
          <li key={a.area} className="border-b border-rule">
            <div className="grid grid-cols-1 items-start gap-x-4 gap-y-1 py-3 md:grid-cols-[1.1fr_1fr_1.5fr_1.3fr_0.8fr_6.5rem]">
              <span className="font-medium">{AREA_LABEL[a.area]}</span>
              <span className="flex items-baseline gap-2 text-sm"><span className="h-2.5 w-2.5 shrink-0 rounded-full" style={{ background: STATUS_COLOR[a.status] }} /><span>{a.status === "differs" ? pdf(a.area) : STATUS_LABEL[a.status]}<Settled plan={plan} name={a.area} /></span></span>
              <span className="text-sm">{noFigures(a) ? <span className="hidden text-muted md:inline">–</span> : <><span className="text-muted md:hidden">{t("Limites: ", "Limits: ")}</span>{a.limits_status === "differs" ? pdf(`${a.area}.limits`) : slotText(a.limits_status, a.limits.map(limitText))}<Settled plan={plan} name={`${a.area}.limits`} />{a.limits_status !== "differs" && !!a.other_rows?.length && <span className="block text-muted">{t("Só o primeiro; os outros na fonte", "First item only; others in the source")}</span>}</>}</span>
              <span className="text-sm">{noFigures(a) ? <span className="hidden text-muted md:inline">–</span> : <><span className="text-muted md:hidden">{t("Paga: ", "You pay: ")}</span>{a.cost_sharing_status === "differs" ? pdf(`${a.area}.cost_sharing`) : slotText(a.cost_sharing_status, a.cost_sharing.map(costText))}<Settled plan={plan} name={`${a.area}.cost_sharing`} /></>}</span>
              <span className="text-sm">{noFigures(a) ? <span className="hidden text-muted md:inline">–</span> : <><span className="text-muted md:hidden">{t("Carência: ", "Waiting: ")}</span>{a.waiting_status === "differs" ? pdf(`${a.area}.waiting`) : waitingText(a.waiting_status, a.waiting_period_days)}<Settled plan={plan} name={`${a.area}.waiting`} /></>}</span>
              <button className="min-h-11 self-start text-left align-top text-sm text-accent md:-mt-2.5 underline underline-offset-4 disabled:text-muted disabled:no-underline" disabled={!evidenceOf(a).length}
                aria-expanded={open === a.area} onClick={() => setOpen(open === a.area ? null : a.area)}>
                {evidenceOf(a).length ? (open === a.area ? t("Esconder fonte", "Hide source") : t("Ver fonte", "Show source")) : t("Sem fonte", "No source")}
              </button>
              <a className="col-span-full w-fit py-1 text-xs text-muted underline underline-offset-4" target="_blank" rel="noreferrer"
                href={reportUrl(plan.plan_id, `${plan.insurer}: ${plan.plan_name ?? plan.product_name}`, AREA_LABEL[a.area], plan.source_url)}>{t("Comunicar um erro", "Report a mistake")}<span className="sr-only">: {AREA_LABEL[a.area]}</span></a>
            </div>
            {open === a.area && <div className="mb-3 bg-card px-4 py-3"><Quotes items={evidenceOf(a)} url={plan.source_url} language={plan.language} />{!!a.other_rows?.length && <><p className="mb-1 mt-4 text-sm font-medium">{t("Outros valores que o documento indica para este benefício", "Other items the document lists for this benefit")}</p><Quotes items={a.other_rows} url={plan.source_url} language={plan.language} /></>}</div>}
          </li>
        ))}
      </ul>
      {plan.exclusions.length > 0 && (
        <section className="mt-10">
          <h2 className="text-lg font-semibold">{t("Exclusões gerais", "General exclusions")}</h2>
          <ul className="mt-3 space-y-4">
            {exclusions.map((x) => (
              <li key={x.category}><span className="font-medium">{EXCLUSION[x.category] ?? x.category}</span><Settled plan={plan} name={`exclusions.${x.category}`} /><div className="mt-1"><Quotes items={x.evidence} url={plan.source_url} language={plan.language} /></div></li>
            ))}
          </ul>
          {exclusions.length < plan.exclusions.length && (
            <p className="mt-4 text-sm">{t("Outras exclusões", "Other exclusions")} ({plan.exclusions.length - exclusions.length}): {pdf()}</p>
          )}
        </section>
      )}
    </>
  );
}
const NETWORK: Record<string, string> = labels({
  network: ["Rede de prestadores", "Insurer's provider network"],
  reimbursement: ["Reembolso", "Reimbursement"],
  mixed: ["Rede e reembolso", "Network and reimbursement"],
});
const SCOPE: Record<string, string> = labels({
  national: ["No país do plano", "In the home country"],
  europe: ["Europa", "Europe"],
  worldwide: ["Todo o mundo", "Worldwide"],
});
const EXCLUSION: Record<string, string> = labels({
  pre_existing: ["Doenças anteriores ao seguro", "Pre-existing conditions"],
  cosmetic: ["Tratamentos estéticos", "Cosmetic treatment"],
  fertility: ["Fertilidade", "Fertility"],
  self_inflicted: ["Lesões provocadas pelo próprio", "Self-inflicted injury"],
  alcohol_drugs: ["Álcool e drogas", "Alcohol and drugs"],
  hazardous_sports: ["Desportos perigosos", "Hazardous sports"],
  compulsory_insurance: ["O que outro seguro obrigatório cobre", "What another compulsory insurance covers"],
  epidemics: ["Epidemias", "Epidemics"],
  war_terrorism: ["Guerra e terrorismo", "War and terrorism"],
  experimental: ["Tratamentos experimentais", "Experimental treatment"],
  other: ["Outras", "Other"],
});
const Fact = ({ k, v }: { k: string; v: ReactNode }) => (<div><dt className="text-muted">{k}</dt><dd className="font-medium">{v}</dd></div>);

type Row = { plan: Area; system: PublicArea; level: Level; text: string };
const rowsFor = (plan: Plan, baseline: Baseline): Row[] =>
  plan.coverage.map((a) => {
    const system = baseline.areas.find((b) => b.area === a.area)!;
    return { plan: a, system, ...gap(a.status, system.status) };
  });

const NoBaseline = () => <p className="text-muted">{t("Ainda não temos dados do sistema público deste país, por isso não há alertas.", "There is no public healthcare baseline for this country yet, so nothing is flagged.")}</p>;

const BaselineNote = ({ baseline }: { baseline: Baseline }) => (
  <p role="note" className="mb-5 max-w-3xl border-l-4 border-check bg-card px-4 py-3 text-sm">
    <b>{t("Para um adulto padrão em", "For a standard adult in")} {COUNTRY_LABEL[baseline.country]}:</b>{" "}
    {t(
      `trabalha, tem segurança social e não tem isenções, deficiência nem doença prolongada. Outras pessoas podem ter mais direitos ou pagar menos. Dois modelos leram fontes oficiais em separado em ${baseline.checked} e só mostramos as respostas em que coincidem. Ninguém as verificou. Os tempos de espera não estão incluídos.`,
      `working and insured, with no medical card, exemption, disability or long-term illness. Others may get more or pay less. Two models read official sources apart on ${baseline.checked}, and only answers they agree on are shown. No person has checked them, and waiting times are not included.`,
    )}
    {!baseline.scored && t(" Neste país não medimos quantas vezes as leituras estão certas.", " For this country we have not measured how often the readings are right.")}
  </p>
);

function PublicQuotes({ area, baseline }: { area: PublicArea; baseline: Baseline }) {
  const unique = new Map([...area.evidence, ...area.charge_evidence].map((e) => [`${e.source}|${e.page}|${e.quote}`, e]));
  if (!unique.size) return <p className="text-sm text-muted">{t("Sem citação: as nossas fontes não falam desta área.", "No quote: our sources do not name this area.")}</p>;
  return (
    <ul className="space-y-2">
      {[...unique].map(([key, e]) => {
        const s = baseline.sources[e.source];
        return (
          <li key={key} className="text-sm"><q lang={s.lang} className="italic">{e.quote}</q>{" "}
            <a href={s.pdf ? `${s.url}#page=${e.page}` : s.url} target="_blank" rel="noreferrer" className="text-accent underline underline-offset-4">{s.title}{s.pdf && `, p.${e.page}`}</a>
          </li>
        );
      })}
    </ul>
  );
}

const publicText = (a: PublicArea) => PUBLIC_LABEL[a.status] + (a.status === "covered" || a.status === "partial" ? `, ${CHARGE_LABEL[a.charge]}` : "");

const PublicSources = ({ area, baseline }: { area: PublicArea; baseline: Baseline }) => (
  <details className="text-sm"><summary className="min-h-11 w-fit cursor-pointer py-3 text-accent">{t("Fontes oficiais", "Public sources")}<span className="sr-only">: {AREA_LABEL[area.area]}</span></summary><div className="mb-2 bg-card px-4 py-3"><PublicQuotes area={area} baseline={baseline} /></div></details>
);

function PublicView({ country }: { country: Plan["country"] }) {
  const baseline = baselines[country];
  return (
    <>
      <h1 className="text-3xl font-semibold tracking-tight">{country === "PT" ? t("O que o SNS já cobre", "What the SNS already covers") : `${t("O que o sistema público já cobre", "What public healthcare already covers")}: ${COUNTRY_LABEL[country]}`}</h1>
      <p className="mb-5 mt-2 max-w-2xl text-muted">{t("Para comparar com um seguro, abra um plano e escolha «Comparar».", "To compare it with an insurance plan, open a plan and choose the second tab.")} <a className="text-accent underline underline-offset-4" href={`#/plans/${country}`}>{t("Ver os planos", "See the plans")}</a></p>
      {!baseline ? <NoBaseline /> : <>
        <BaselineNote baseline={baseline} />
        <ul>
          {baseline.areas.map((a) => (
            <li key={a.area} className="border-b border-rule py-3">
              <div className="grid grid-cols-1 gap-x-4 gap-y-1 md:grid-cols-[1fr_2fr]"><span className="font-medium">{AREA_LABEL[a.area]}</span><span className="text-sm">{publicText(a)}</span></div>
              <PublicSources area={a} baseline={baseline} />
            </li>
          ))}
        </ul>
      </>}
    </>
  );
}

function AgainstPublic({ plan }: { plan: Plan }) {
  const baseline = baselines[plan.country];
  if (!baseline) return <NoBaseline />;
  return (
    <>
      <BaselineNote baseline={baseline} />
      <ul>
        {rowsFor(plan, baseline).map((r) => (
          <li key={r.plan.area} className="border-b border-rule py-3">
            <div className="grid grid-cols-1 gap-x-4 gap-y-1 md:grid-cols-[1fr_1fr_1.6fr_5rem] md:items-center">
              <span className="font-medium">{AREA_LABEL[r.plan.area]}<Settled plan={plan} name={r.plan.area} /></span>
              <span className="text-sm"><span className="text-muted">{t("Plano: ", "Plan: ")}</span>{r.plan.status === "differs" ? <Unconfirmed plan={plan} name={r.plan.area} /> : STATUS_LABEL[r.plan.status]}</span>
              <span className="text-sm"><span className="text-muted">{plan.country === "PT" ? "SNS: " : t("Público: ", "Public: ")}</span>{publicText(r.system)}</span>
              <FlagChip level={r.level} />
            </div>
            <PublicSources area={r.system} baseline={baseline} />
          </li>
        ))}
      </ul>
    </>
  );
}
const FlagChip = ({ level }: { level: Level }) => (
  <span className="inline-flex w-fit items-center rounded px-2 py-0.5 text-xs font-medium" style={{
    background: level === "gap" ? "#f4dedb" : level === "check" ? "#f3e6cc" : level === "ok" ? "#dcebe1" : "transparent",
    color: level === "gap" ? "var(--color-gap)" : level === "check" ? "var(--color-check)" : level === "ok" ? "var(--color-covered)" : "var(--color-muted)",
  }}>{LEVEL_LABEL[level]}</span>
);

function Gaps({ plan }: { plan: Plan }) {
  const baseline = baselines[plan.country];
  if (!baseline) return <NoBaseline />;
  const all = rowsFor(plan, baseline);
  const left = all.filter((r) => r.level === "unconfirmed");
  const flags = all.filter((r) => r.level === "gap" || r.level === "check").sort((a, b) => (a.level === b.level ? 0 : a.level === "gap" ? -1 : 1));
  return (
    <>
      <BaselineNote baseline={baseline} />
      <p className="mb-5 max-w-3xl text-sm text-muted">{t("«Lacuna» é uma área que o plano exclui e o sistema público não cobre por inteiro. «Verificar» quer dizer que um dos dois não é claro ou é opcional.", 'A gap is an area the plan excludes and the public system does not fully cover. "Check" means one of the two is unclear or optional.')}</p>
      {left.length > 0 && <p className="mb-5 max-w-3xl text-sm">{t("Sem conclusão, porque há valores não confirmados: ", "No conclusion, because a value is not confirmed: ")}{left.map((r) => AREA_LABEL[r.plan.area]).join(", ")}. <a className="text-accent underline underline-offset-4" href={plan.source_url} target="_blank" rel="noreferrer">{t("Ver o PDF do plano", "See the plan's PDF")}</a></p>}
      {flags.length === 0 && <p className="text-muted">{left.length ? t("Não há alertas nas restantes áreas.", "No flags in the other areas.") : t("Este plano não tem alertas.", "No flags for this plan.")}</p>}
      <ul className="space-y-5">
        {flags.map((r) => (
          <li key={r.plan.area} className="border-b border-rule pb-5">
            <div className="flex items-center gap-3"><FlagChip level={r.level} /><h2 className="font-semibold">{AREA_LABEL[r.plan.area]}</h2></div>
            <p className="mt-1 text-sm">{r.text}</p>
            <Settled plan={plan} name={r.plan.area} />
            <h3 className="mb-1 mt-3 text-sm font-medium">{t("O plano", "The plan")}</h3>
            <Quotes items={evidenceOf(r.plan).slice(0, 2)} url={plan.source_url} language={plan.language} />
            <h3 className="mb-1 mt-3 text-sm font-medium">{plan.country === "PT" ? t("O SNS", "The SNS") : t("O sistema público", "The public system")}</h3>
            <PublicQuotes area={r.system} baseline={baseline} />
          </li>
        ))}
      </ul>
    </>
  );
}
