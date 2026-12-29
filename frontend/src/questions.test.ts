import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { afterEach, test } from "node:test";
import { setLang } from "./i18n.ts";
import { questions } from "./questions.ts";

afterEach(() => setLang("pt"));
const area = (name: string, more = {}) => ({ area: name, status: "covered", limits_status: "none", cost_sharing_status: "none", waiting_status: "none", limits: [], ...more });
const plan = (coverage: object[], more = {}) => ({ coverage, general_waiting_status: "not_stated", network_model: "network", ...more }) as unknown as Parameters<typeof questions>[0];
const same = (a: string) => a;

test("a plan that says everything leaves nothing to ask", () => assert.deepEqual(questions(plan([area("inpatient")]), same), []));

test("each gap becomes one question that names its benefits", () => {
  const p = plan([area("inpatient", { cost_sharing_status: "not_stated" }), area("dental", { cost_sharing_status: "differs", waiting_status: "not_stated" }), area("optical", { status: "not_stated" })]);
  assert.deepEqual(questions(p, same), [
    "Quanto pago do meu bolso em: inpatient, dental?",
    "Quanto tempo tenho de esperar até poder usar: dental?",
    "O plano cobre: optical?",
  ]);
  setLang("en");
  assert.match(questions(p, same)[2], /^Does the plan cover: optical\?$/);
});

test("a general waiting period answers the question, and a dental plan is not asked about cancer", () => {
  assert.deepEqual(questions(plan([area("dental", { waiting_status: "not_stated" }), area("oncology", { status: "not_stated" })], { general_waiting_status: "stated" }), same), []);
});

test("a real plan with an amount and no period asks about the period", () => {
  const real = JSON.parse(readFileSync(new URL("../../data/gold/pt_medis_pme.json", import.meta.url), "utf8"));
  assert.ok(questions(real, same).some((q) => q.startsWith("O limite é por ano") && q.includes("todos os benefícios")));
});
