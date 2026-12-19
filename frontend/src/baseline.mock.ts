// MOCK. There is no statutory Baseline in this repo yet (see notes/overnight/evening3-scope.md).
// These expectations are placeholders so the screens have something to compare against. They are not
// facts about any country's public system and must not be shown as such.
import type { Status } from "./data";

export type Expect = "expected" | "common" | "extra";
export const MOCK_BASELINE: Record<string, { expect: Expect; note: string }> = {
  inpatient: { expect: "expected", note: "Core hospital cover" },
  day_case: { expect: "expected", note: "Core hospital cover" },
  outpatient_gp: { expect: "expected", note: "Core primary care" },
  outpatient_specialist: { expect: "expected", note: "Core specialist care" },
  diagnostics: { expect: "expected", note: "Core diagnostics" },
  emergency: { expect: "expected", note: "Core emergency care" },
  maternity: { expect: "common", note: "Usually included" },
  mental_health: { expect: "common", note: "Usually included" },
  oncology: { expect: "common", note: "Usually included" },
  therapies: { expect: "common", note: "Usually included" },
  pharmacy: { expect: "common", note: "Usually included" },
  dental: { expect: "extra", note: "Often an add-on" },
  optical: { expect: "extra", note: "Often an add-on" },
  telemedicine: { expect: "extra", note: "Often an add-on" },
  overseas_emergency: { expect: "extra", note: "Often an add-on" },
};
export const EXPECT_LABEL: Record<Expect, string> = {
  expected: "Placeholder: core",
  common: "Placeholder: common",
  extra: "Placeholder: extra",
};
export type Flag = { area: string; level: "gap" | "check" | "ok"; text: string };
// Mock rule, deliberately plain: it only reads the status and the three slot statuses already in the label.
export function mockFlag(expect: Expect, status: Status): Flag["level"] {
  if (expect === "extra") return status === "excluded" ? "check" : "ok";
  if (status === "covered") return "ok";
  if (status === "not_stated") return expect === "expected" ? "gap" : "check";
  return expect === "expected" ? "gap" : "check"; // excluded or optional add-on
}
