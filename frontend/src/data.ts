// Types mirror backend/app/schema.py (the source of truth). Keep them in step by hand until a generated
// type exists; see README "Known gaps".
export type Evidence = { page: number; quote: string };
export type Basis = "per_year" | "per_event" | "per_visit" | "per_day" | "per_claim" | "lifetime" | "unspecified";
export type Slot = "stated" | "none" | "not_stated";
export type Status = "covered" | "excluded" | "optional_addon" | "not_stated";
export type Limit = { money: { amount: number } | null; max_count: number | null; basis: Basis; evidence: Evidence[] };
export type CostShare = {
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
};
export type Plan = {
  plan_id: string;
  source_url: string;
  doc_type: "ipid" | "table_of_cover";
  country: "PT" | "ES" | "IE";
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
  exclusions: { category: string; evidence: Evidence[] }[];
};

// Sample data: the real Claude reference labels (labeller A). Not gold: gold is not finished yet.
const files = import.meta.glob("../../data/labels/claude/*.json", { eager: true, import: "default" }) as Record<string, Plan>;
export const plans: Plan[] = Object.entries(files)
  .filter(([path]) => !path.endsWith(".error.json"))
  .map(([, plan]) => plan)
  .sort((a, b) => a.country.localeCompare(b.country) || a.insurer.localeCompare(b.insurer) || a.plan_id.localeCompare(b.plan_id));

export const AREA_LABEL: Record<string, string> = {
  inpatient: "In-patient",
  day_case: "Day case",
  outpatient_gp: "GP",
  outpatient_specialist: "Specialist",
  diagnostics: "Diagnostics",
  emergency: "Emergency",
  maternity: "Maternity",
  mental_health: "Mental health",
  dental: "Dental",
  optical: "Optical",
  therapies: "Therapies",
  pharmacy: "Pharmacy",
  oncology: "Oncology",
  overseas_emergency: "Overseas emergency",
  telemedicine: "Telemedicine",
};
export const STATUS_LABEL: Record<Status, string> = {
  covered: "Covered",
  optional_addon: "Optional add-on",
  excluded: "Excluded",
  not_stated: "Not stated",
};
export const COUNTRY_LABEL = { PT: "Portugal", ES: "Spain", IE: "Ireland" } as const;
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
  `${l.money ? eur(l.money.amount) : `${l.max_count} ${l.max_count === 1 ? "unit" : "units"}`} · ${BASIS[l.basis]}`;
export const costText = (c: CostShare) => {
  const what =
    c.kind === "coinsurance" ? `${c.member_pct}% you pay` : `${c.money ? eur(c.money.amount) : "?"} ${c.kind === "excess" ? "excess" : "co-pay"}`;
  return `${what} · ${BASIS[c.basis]}`;
};
export const covered = (p: Plan) => p.coverage.filter((a) => a.status === "covered").length;
export const evidenceOf = (a: Area): Evidence[] => [
  ...a.evidence,
  ...a.limits.flatMap((l) => l.evidence),
  ...a.cost_sharing.flatMap((c) => c.evidence),
  ...a.limits_evidence,
  ...a.cost_sharing_evidence,
  ...a.waiting_evidence,
];
