// Types mirror backend/app/schema.py (the source of truth). Keep them in step by hand until a generated
// type exists; see README "Known gaps".
import caveats from "../../data/caveats.json";
import dates from "../../data/document_dates.json";
import watched from "../../data/watch.json";
import unread from "../../data/listed.json";
import { brand } from "./brand";
import { flagsOf } from "./flags";
import type { Charge, PublicStatus } from "./gaps";
import { labels } from "./i18n";

export type Evidence = { page: number; quote: string };
export type Basis =
  | "per_year" | "per_month" | "per_24_months" | "per_event" | "per_visit" | "per_day" | "per_claim"
  | "per_prescription" | "lifetime" | "other" | "unspecified";
// Set from data/caveats.json where the recorded period is known to be wrong.
type Caveat = { period?: string };
// "differs" is not in the schema: scripts/pair.py sets it on automatic plans where a value is not confirmed.
export type Slot = "stated" | "none" | "not_stated" | "differs";
export type Status = "covered" | "excluded" | "optional_addon" | "not_stated" | "differs";
export type Limit = { money: { amount: number } | null; max_count: number | null; basis: Basis; evidence: Evidence[] } & Caveat;
export type CostShare = Caveat & {
  kind: "copay_fixed" | "coinsurance" | "excess";
  money: { amount: number } | null;
  member_pct: number | null;
  basis: Basis;
  evidence: Evidence[];
};
export type Area = {
  area: string;
  status: Status;
  evidence: Evidence[];
  limits_status: Slot;
  limits: Limit[];
  limits_evidence: Evidence[];
  cost_sharing_status: Slot;
  cost_sharing: CostShare[];
  cost_sharing_evidence: Evidence[];
  waiting_status: Slot;
  waiting_period_days: number | null;
  waiting_evidence: Evidence[];
  other_rows?: Evidence[] | null; // rules v3 only: rows for this benefit beyond the one recorded
};
export type Plan = {
  plan_id: string;
  flags?: string[]; // why some values need care (data/automatic.yaml, data/caveats.json)
  settled?: string[]; // values Claude decided from the PDF: "area", "area.limits", "territorial_scope" (scripts/pair.py)
  reasons?: Record<string, [string, string]>; // the same names: why a value is not confirmed, in Portuguese and English
  automatic: boolean; // set below, not in the file: two models apart, reviewed by nobody
  source_url: string;
  doc_type: "ipid" | "table_of_cover";
  country: "PT" | "ES" | "FR" | "IT" | "IE";
  language: string;
  insurer: string;
  product_name: string;
  tier_count: number;
  plan_name: string | null;
  ambiguities: string[];
  is_group_product: boolean | null;
  network_model: string;
  territorial_scope: string;
  overall_limit_status: Slot;
  overall_annual_limit: Limit | null;
  general_excess_status: Slot;
  general_excess: CostShare | null;
  general_waiting_status: Slot;
  general_waiting_period_days: number | null;
  plan_evidence: Record<string, Evidence[]>;
  coverage: Area[];
  exclusions: { category: string; evidence: Evidence[]; differs?: boolean }[];
};

// The same reference answers and known errors the chat reads (backend/app/tools.py).
const gold = import.meta.glob("../../data/gold/*.json", { eager: true, import: "default" }) as Record<string, Plan>;
const automatic = import.meta.glob(["../../data/labels/automatic/*.json", "!**/*.error.json"], { eager: true, import: "default" }) as Record<string, Plan>;
const reviewed = new Set(Object.values(gold).map((p) => p.plan_id));
export const plans: Plan[] = [
  ...Object.values(gold).map((p) => ({ ...p, automatic: false })),
  ...Object.values(automatic).filter((p) => !reviewed.has(p.plan_id)).map((p) => ({ ...p, automatic: true })),
]
  .sort((a, b) => a.country.localeCompare(b.country) || brand(a.insurer).localeCompare(brand(b.insurer)) || a.plan_id.localeCompare(b.plan_id));

// Plans whose document nobody could read: name, reason and link only.
export type Unread = { id: string; country: Plan["country"]; insurer: string; plan: string; url: string; why: string };
export const unreadPlans = unread as Unread[];
// Written by scripts/watch.py just before the site is built. In a local copy it is empty.
const watch = watched as { checked: string | null; documents: Record<string, string> };
export const lastCheck = watch.checked;
export const planFlags = (p: Plan) => flagsOf(p, (dates as Record<string, string>)[p.plan_id], watch.documents[p.plan_id]);

for (const c of caveats) {
  const plan = plans.find((p) => p.plan_id === c.plan_id)!;
  if (c.flag) {
    plan.flags = [...(plan.flags ?? []), c.flag];
    continue;
  }
  const area = plan.coverage.find((a) => a.area === c.area)!;
  const slot = c.slot as "limits" | "cost_sharing";
  if (c.remove) {
    area[slot].splice(c.index!, 1); // the figure belongs to another area
    area[`${slot}_status`] = area[slot].length ? "stated" : "not_stated";
  } else area[slot][c.index!].period = c.period;
}

// What the public system covers for a standard adult, written by scripts/baseline.py.
export type PublicEvidence = Evidence & { source: string };
export type PublicArea = { area: string; status: PublicStatus; evidence: PublicEvidence[]; charge: Charge; charge_evidence: PublicEvidence[] };
export type Baseline = {
  country: Plan["country"];
  checked: string;
  scored: boolean; // false: no answer key, so nobody knows how often the readings are right
  sources: Record<string, { title: string; url: string; pdf: boolean; lang: string }>;
  areas: PublicArea[];
};
const published = import.meta.glob("../../data/baseline/[A-Z][A-Z].json", { eager: true, import: "default" }) as Record<string, Baseline>;
export const baselines: Partial<Record<Plan["country"], Baseline>> = Object.fromEntries(Object.values(published).map((b) => [b.country, b]));

export * from "./brand";
export * from "./format";

export const AREA_LABEL: Record<string, string> = labels({
  inpatient: ["Internamento", "In-patient"],
  day_case: ["Cirurgia de ambulatório", "Day case"],
  outpatient_gp: ["Clínica geral", "GP"],
  outpatient_specialist: ["Consultas de especialidade", "Specialist"],
  diagnostics: ["Exames e análises", "Diagnostics"],
  emergency: ["Urgência", "Emergency"],
  maternity: ["Gravidez e parto", "Maternity"],
  mental_health: ["Saúde mental", "Mental health"],
  dental: ["Medicina dentária", "Dental"],
  optical: ["Óculos e lentes", "Optical"],
  therapies: ["Fisioterapia e outras terapias", "Therapies"],
  pharmacy: ["Medicamentos", "Pharmacy"],
  oncology: ["Cancro", "Oncology"],
  overseas_emergency: ["Urgência no estrangeiro", "Overseas emergency"],
  telemedicine: ["Consultas à distância", "Telemedicine"],
});
export const COUNTRIES = ["PT", "ES", "FR", "IT", "IE"] as const; // Portugal first: it is the focus
export const COUNTRY_LABEL = labels<Plan["country"]>({ PT: ["Portugal", "Portugal"], ES: ["Espanha", "Spain"], FR: ["França", "France"], IT: ["Itália", "Italy"], IE: ["Irlanda", "Ireland"] });
// What people call the public system. Readers in Portugal know theirs as the SNS.
export const PUBLIC_NAME = labels<Plan["country"]>({
  PT: ["SNS", "SNS (public healthcare)"],
  ES: ["sistema público", "public healthcare"],
  FR: ["sistema público", "public healthcare"],
  IT: ["sistema público", "public healthcare"],
  IE: ["sistema público", "public healthcare"],
});
export const DOC_LABEL = labels<Plan["doc_type"]>({
  ipid: ["Documento de informação (DIPS)", "IPID"],
  table_of_cover: ["Tabela de coberturas", "Table of cover"],
});
export const covered = (p: Plan) => p.coverage.filter((a) => a.status === "covered").length;
export const unconfirmed = (p: Plan) => p.coverage.filter((a) => a.status === "differs").length;
export const evidenceOf = (a: Area): Evidence[] => [
  ...a.evidence,
  ...a.limits.flatMap((l) => l.evidence),
  ...a.cost_sharing.flatMap((c) => c.evidence),
  ...a.limits_evidence,
  ...a.cost_sharing_evidence,
  ...a.waiting_evidence,
];
