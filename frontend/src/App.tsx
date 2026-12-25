import { useEffect, useMemo, useState } from "react";
import {
  AREA_LABEL, COUNTRY_LABEL, STATUS_LABEL, costText, covered, evidenceOf, limitText, plans, slotText, waitingText,
  type Area, type Evidence, type Plan, type Slot, type Status,
} from "./data";
import Chat from "./Chat";
import Compare from "./Compare";
import { EXPECT_LABEL, MOCK_BASELINE, mockFlag, type Flag } from "./baseline.mock";

const STATUS_COLOR: Record<Status, string> = {
  covered: "var(--color-covered)",
  optional_addon: "var(--color-optional)",
  excluded: "var(--color-excluded)",
  not_stated: "var(--color-unstated)",
  differs: "var(--color-check)",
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

export default function App() {
  const hash = useHash();
  const [, route, id, tab] = hash.split("/");
  const plan = route === "plan" ? plans.find((p) => p.plan_id === id) : undefined;
  return (
    <>
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:bg-card focus:p-2">Skip to content</a>
      <header className="border-b border-rule">
        <div className="mx-auto flex max-w-6xl items-baseline justify-between px-5 py-4">
          <a href="#/" className="text-lg font-semibold tracking-tight">benslens</a>
          <nav className="flex gap-5 text-sm" aria-label="Main">
            <a className="py-2.5" href="#/" aria-current={route === "" ? "page" : undefined}>Ask</a>
            <a className="py-2.5" href="#/plans" aria-current={route === "plans" || route === "plan" ? "page" : undefined}>All plans</a>
            <a className="py-2.5" href="#/compare" aria-current={route === "compare" ? "page" : undefined}>Compare plans</a>
          </nav>
        </div>
      </header>
      <main id="main" className="mx-auto max-w-6xl px-5 pb-24 pt-8">
        {route === "compare" ? <Compare ids={id} /> : plan ? <PlanView plan={plan} tab={tab || "benefits"} /> : route === "plans" ? <PlanList /> : <Chat />}
      </main>
    </>
  );
}

const AutomaticChip = () => (
  <span className="ml-2 inline-block rounded bg-[#f3e6cc] px-2 py-0.5 align-middle text-xs font-medium text-check">Automatic</span>
);

function Strip({ plan }: { plan: Plan }) {
  return (
    <span className="flex gap-[3px]" role="img" aria-label={`${covered(plan)} of 15 areas covered`}>
      {plan.coverage.map((a) => (
        <span key={a.area} title={`${AREA_LABEL[a.area]}: ${STATUS_LABEL[a.status]}`} className="h-4 w-2 rounded-[1px]" style={{ background: STATUS_COLOR[a.status] }} />
      ))}
    </span>
  );
}

function PlanList() {
  const [country, setCountry] = useState<string>("all");
  const [q, setQ] = useState("");
  const shown = useMemo(
    () => plans.filter((p) => (country === "all" || p.country === country) && `${p.insurer} ${p.product_name}`.toLowerCase().includes(q.toLowerCase())),
    [country, q],
  );
  return (
    <>
      <h1 className="max-w-3xl text-3xl font-semibold tracking-tight sm:text-4xl">What does each plan say it covers, and where does it say so?</h1>
      <p className="mt-3 max-w-2xl text-muted">{plans.length} health and dental benefit documents from Portugal, Spain and Ireland. Open a plan to see the page and words behind its benefits. The chat uses the same data. {plans.filter((p) => !p.automatic).length} are reference answers: two models read each one, differences were settled, and only part was checked by hand. The {plans.filter((p) => p.automatic).length} marked <b>Automatic</b> were read by two models apart and nobody has reviewed them; where the two differ, no figure is shown. Check the quote either way. Prices are not included.</p>
      <div className="mt-8 flex flex-wrap items-center gap-3" role="group" aria-label="Filter plans">
        {["all", "PT", "ES", "IE"].map((c) => (
          <button key={c} onClick={() => setCountry(c)} aria-pressed={country === c}
            className={`min-h-11 rounded-full border px-4 text-sm ${country === c ? "border-accent bg-accent text-white" : "border-rule bg-card"}`}>
            {c === "all" ? "All countries" : COUNTRY_LABEL[c as keyof typeof COUNTRY_LABEL]}
          </button>
        ))}
        <label className="ml-auto flex items-center gap-2 text-sm">
          <span className="sr-only">Search insurer or product</span>
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search insurer or product" className="min-h-11 w-64 max-w-full rounded border border-rule bg-card px-3" />
        </label>
      </div>
      <p className="mt-6 flex flex-wrap gap-x-5 gap-y-1 text-sm text-muted" aria-label="Legend">
        {(Object.keys(STATUS_LABEL) as Status[]).map((s) => (
          <span key={s} className="flex items-center gap-2"><span className="h-3 w-3 rounded-[1px]" style={{ background: STATUS_COLOR[s] }} />{STATUS_LABEL[s]}</span>
        ))}
        <span>One bar per area, always in the same order.</span>
      </p>
      <ul className="mt-3 border-t border-rule">
        {shown.map((p) => (
          <li key={p.plan_id} className="border-b border-rule">
            <a href={`#/plan/${p.plan_id}/benefits`} className="row-hover grid grid-cols-1 items-center gap-x-6 gap-y-2 px-2 py-4 sm:grid-cols-[2fr_1fr_auto]">
              <span>
                <span className="block font-medium">{p.insurer}{p.automatic && <AutomaticChip />}</span>
                <span className="block text-sm text-muted">{p.plan_name ?? p.product_name}</span>
              </span>
              <span className="text-sm text-muted">{COUNTRY_LABEL[p.country]} · {p.doc_type === "ipid" ? "IPID" : "Table of cover"}{p.is_group_product ? " · Group" : ""}</span>
              <span className="flex items-center gap-3"><Strip plan={p} /><span className="w-24 text-sm"><b>{covered(p)}</b> of 15 covered</span></span>
            </a>
          </li>
        ))}
        {shown.length === 0 && <li className="py-8 text-muted">No plan matches. Clear the search or pick another country.</li>}
      </ul>
    </>
  );
}

const TABS = [["benefits", "Benefits by area"], ["baseline", "Against the baseline"], ["gaps", "Gap flags"]] as const;

function PlanView({ plan, tab }: { plan: Plan; tab: string }) {
  return (
    <>
      <a href="#/plans" className="text-sm text-accent underline underline-offset-4">← All plans</a>
      <h1 className="mt-3 text-3xl font-semibold tracking-tight">{plan.insurer}</h1>
      <p className="text-muted">{plan.plan_name ?? plan.product_name} · {COUNTRY_LABEL[plan.country]} · <a className="text-accent underline underline-offset-4" href={plan.source_url} target="_blank" rel="noreferrer">source document</a></p>
      {plan.automatic && (
        <p role="note" className="mt-4 max-w-2xl border-l-4 border-check bg-card px-4 py-3 text-sm">
          <b>Automatic: nobody has reviewed this plan.</b> Two models from different companies read the document apart. A figure is shown only where they agree; "Readings differ" means they did not, and the source has both quotes. They can still make the same mistake. Check the source before relying on it.
        </p>
      )}
      {plan.tier_count > 1 && <p className="mt-2 max-w-2xl text-sm text-muted">The document describes {plan.tier_count} tiers. Only the labelled tier is shown.</p>}
      <nav className="mt-6 flex gap-1 border-b border-rule" aria-label="Plan views">
        {TABS.map(([key, label]) => (
          <a key={key} href={`#/plan/${plan.plan_id}/${key}`} aria-current={tab === key ? "page" : undefined}
            className={`min-h-11 border-b-2 px-4 py-2.5 text-sm ${tab === key ? "border-accent font-medium" : "border-transparent text-muted"}`}>{label}</a>
        ))}
      </nav>
      <div className="mt-6">
        {tab === "benefits" && <Benefits plan={plan} />}
        {tab === "baseline" && <Baseline plan={plan} />}
        {tab === "gaps" && <Gaps plan={plan} />}
      </div>
    </>
  );
}

function Quotes({ items, url }: { items: Evidence[]; url: string }) {
  if (!items.length) return <p className="text-sm text-muted">No quote: not stated in this document.</p>;
  return (
    <ul className="space-y-2">
      {items.map((e, i) => (
        <li key={i} className="text-sm"><a href={`${url}#page=${e.page}`} target="_blank" rel="noreferrer" aria-label={`Open the source document at page ${e.page}`} className="mr-2 inline-block rounded bg-accent-soft px-1.5 font-mono text-xs underline">p.{e.page}</a><q className="italic">{e.quote}</q></li>
      ))}
    </ul>
  );
}

const noFigures = (a: Area) => a.status === "not_stated" || a.status === "excluded" || a.status === "differs";
const factText = (status: Slot, value: string | null) => value ?? (status === "none" ? "None" : status === "differs" ? "Readings differ" : "Not stated");

function Benefits({ plan }: { plan: Plan }) {
  const [open, setOpen] = useState<string | null>(null);
  return (
    <>
      <dl className="grid grid-cols-2 gap-x-6 gap-y-3 border-b border-rule pb-6 text-sm sm:grid-cols-5">
        <Fact k="How care is accessed" v={NETWORK[plan.network_model] ?? "Not stated"} />
        <Fact k="Where covered" v={SCOPE[plan.territorial_scope] ?? "Not stated"} />
        <Fact k="Overall annual limit" v={factText(plan.overall_limit_status, plan.overall_annual_limit && limitText(plan.overall_annual_limit))} />
        <Fact k="Plan-wide excess" v={factText(plan.general_excess_status, plan.general_excess && costText(plan.general_excess))} />
        <Fact k="General waiting" v={factText(plan.general_waiting_status, plan.general_waiting_period_days ? `${plan.general_waiting_period_days} days` : null)} />
      </dl>
      <div className="hidden grid-cols-[1.1fr_1fr_1.5fr_1.3fr_0.8fr_6.5rem] gap-4 border-b border-rule py-2 text-xs uppercase tracking-wide text-muted md:grid">
        <span>Area</span><span>Status</span><span>Limits</span><span>You pay</span><span>Waiting</span><span aria-hidden="true">Source</span>
      </div>
      <ul>
        {plan.coverage.map((a) => (
          <li key={a.area} className="border-b border-rule">
            <div className="grid grid-cols-1 items-start gap-x-4 gap-y-1 py-3 md:grid-cols-[1.1fr_1fr_1.5fr_1.3fr_0.8fr_6.5rem]">
              <span className="font-medium">{AREA_LABEL[a.area]}</span>
              <span className="flex items-center gap-2 text-sm"><span className="h-2.5 w-2.5 rounded-full" style={{ background: STATUS_COLOR[a.status] }} />{STATUS_LABEL[a.status]}</span>
              <span className="text-sm">{noFigures(a) ? <span className="text-muted">–</span> : <><span className="text-muted md:hidden">Limits: </span>{slotText(a.limits_status, a.limits.map(limitText))}{!!a.other_rows?.length && <span className="block text-muted">First item only; others in the source</span>}</>}</span>
              <span className="text-sm">{noFigures(a) ? <span className="text-muted">–</span> : <><span className="text-muted md:hidden">You pay: </span>{slotText(a.cost_sharing_status, a.cost_sharing.map(costText))}</>}</span>
              <span className="text-sm">{noFigures(a) ? <span className="text-muted">–</span> : <><span className="text-muted md:hidden">Waiting: </span>{waitingText(a.waiting_status, a.waiting_period_days)}</>}</span>
              <button className="min-h-11 self-start text-left align-top text-sm text-accent md:-mt-2.5 underline underline-offset-4 disabled:text-muted disabled:no-underline" disabled={!evidenceOf(a).length}
                aria-expanded={open === a.area} onClick={() => setOpen(open === a.area ? null : a.area)}>
                {evidenceOf(a).length ? (open === a.area ? "Hide source" : "Show source") : "No source"}
              </button>
            </div>
            {open === a.area && <div className="mb-3 bg-card px-4 py-3"><Quotes items={evidenceOf(a)} url={plan.source_url} />{!!a.other_rows?.length && <><p className="mb-1 mt-4 text-sm font-medium">Other items the document lists for this benefit</p><Quotes items={a.other_rows} url={plan.source_url} /></>}</div>}
          </li>
        ))}
      </ul>
      {plan.exclusions.length > 0 && (
        <section className="mt-10">
          <h2 className="text-lg font-semibold">General exclusions</h2>
          <ul className="mt-3 space-y-4">
            {plan.exclusions.map((x) => (
              <li key={x.category}><span className="font-medium">{x.category.replaceAll("_", " ")}</span>{x.differs && <span className="ml-2 text-sm text-check">Only one of the two models found this</span>}<div className="mt-1"><Quotes items={x.evidence} url={plan.source_url} /></div></li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
}
const NETWORK: Record<string, string> = { network: "Insurer's provider network", reimbursement: "Reimbursement", mixed: "Network and reimbursement", not_stated: "Not stated", differs: "Readings differ" };
const SCOPE: Record<string, string> = { national: "In the home country", europe: "Europe", worldwide: "Worldwide", not_stated: "Not stated", differs: "Readings differ" };
const Fact = ({ k, v }: { k: string; v: string }) => (<div><dt className="text-muted">{k}</dt><dd className="font-medium">{v}</dd></div>);

const MockBanner = () => (
  <p role="note" className="mb-5 border-l-4 border-check bg-card px-4 py-3 text-sm">
    <b>Illustrative.</b> There is no statutory baseline in the project yet, so the expectations and the flags below are placeholders built from the labels' own statuses. They are not facts about any country's public system.
  </p>
);

function flagsFor(plan: Plan): (Flag & { areaRow: Area })[] {
  return plan.coverage.map((a) => {
    const level = mockFlag(MOCK_BASELINE[a.area].expect, a.status);
    const text =
      level === "ok" ? `${STATUS_LABEL[a.status]}.`
      : a.status === "not_stated" ? "The document does not say whether this is covered."
      : a.status === "differs" ? "Two models read this differently. Check the source."
      : a.status === "excluded" ? "The document excludes this."
      : "Only available as an optional add-on.";
    return { area: a.area, level, text, areaRow: a };
  });
}

function Baseline({ plan }: { plan: Plan }) {
  return (
    <>
      <MockBanner />
      <ul>
        {flagsFor(plan).map((f) => (
          <li key={f.area} className="grid grid-cols-1 gap-x-4 border-b border-rule py-3 md:grid-cols-[1.2fr_1.2fr_1.2fr_auto] md:items-center">
            <span className="font-medium">{AREA_LABEL[f.area]}</span>
            <span className="text-sm"><span className="text-muted">Plan: </span>{STATUS_LABEL[f.areaRow.status]}</span>
            <span className="text-sm"><span className="text-muted">Baseline: </span>{EXPECT_LABEL[MOCK_BASELINE[f.area].expect]}</span>
            <FlagChip level={f.level} />
          </li>
        ))}
      </ul>
    </>
  );
}
const FlagChip = ({ level }: { level: Flag["level"] }) => (
  <span className="inline-flex w-fit items-center rounded px-2 py-0.5 text-xs font-medium" style={{
    background: level === "gap" ? "#f4dedb" : level === "check" ? "#f3e6cc" : "#dcebe1",
    color: level === "gap" ? "var(--color-gap)" : level === "check" ? "var(--color-check)" : "var(--color-covered)",
  }}>{level === "gap" ? "Gap" : level === "check" ? "Check" : "No flag"}</span>
);

function Gaps({ plan }: { plan: Plan }) {
  const flags = flagsFor(plan).filter((f) => f.level !== "ok").sort((a, b) => (a.level === b.level ? 0 : a.level === "gap" ? -1 : 1));
  return (
    <>
      <MockBanner />
      {flags.length === 0 && <p className="text-muted">No flags for this plan.</p>}
      <ul className="space-y-5">
        {flags.map((f) => {
          const ev = evidenceOf(f.areaRow);
          return (
            <li key={f.area} className="border-b border-rule pb-5">
              <div className="flex items-center gap-3"><FlagChip level={f.level} /><h2 className="font-semibold">{AREA_LABEL[f.area]}</h2></div>
              <p className="mt-1 text-sm">{f.text} <span className="text-muted">({EXPECT_LABEL[MOCK_BASELINE[f.area].expect].toLowerCase()})</span></p>
              <div className="mt-2"><Quotes items={ev.slice(0, 2)} url={plan.source_url} /></div>
            </li>
          );
        })}
      </ul>
    </>
  );
}
