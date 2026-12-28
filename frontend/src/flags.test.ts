import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { flagsOf, whyUnread } from "./flags.ts";
import { setLang } from "./i18n.ts";
import { verdict } from "./same.ts";

const today = new Date("2026-12-25");
const keys = (p: Parameters<typeof flagsOf>[0], date?: string, now?: string) => flagsOf(p, date, now, today).map((f) => f.key);

test("each plan says why it needs care", () => {
  assert.deepEqual(keys({ automatic: true, country: "PT" }, "2020-06-27"), ["automatic", "old"]);
  assert.deepEqual(keys({ automatic: false, country: "PT" }, "2024-12-25"), []);
  assert.deepEqual(keys({ automatic: false, country: "ES" }), ["undated"]);
  assert.deepEqual(keys({ automatic: true, country: "FR", flags: ["tariff"] }, "2026-01-01"), ["automatic", "tariff", "untested"]);
});

test("what the daily check found at the link is shown", () => {
  const plan = { automatic: false, country: "PT" };
  assert.deepEqual(keys(plan, "2026-01-01", "changed"), ["changed"]);
  assert.deepEqual(keys(plan, "2020-01-01", "gone"), ["gone", "old"]);
  assert.deepEqual(keys(plan, "2020-01-01", "same"), ["old_same"]);
  assert.deepEqual(keys(plan, "2020-01-01", "unknown"), ["old"]);
  setLang("pt");
  const label = (now: string) => flagsOf(plan, "2020-01-01", now, today)[0].short;
  assert.equal(label("same"), "documento de 2020, ainda publicado pela seguradora");
  assert.equal(label("unknown"), "documento de 2020"); // nobody saw it at the link, so the app does not say so
});

test("every reason in the data has words in both languages", () => {
  const listed = JSON.parse(readFileSync("../data/listed.json", "utf8")) as { why: string }[];
  const inList = [...readFileSync("../data/automatic.yaml", "utf8").matchAll(/flags: \[(\w+)\]/g)].map((m) => m[1]);
  for (const lang of ["pt", "en"] as const) {
    setLang(lang);
    for (const why of [...listed.map((p) => p.why), ...inList, "no_quotes", "seen", "two_products", "changed", "gone"]) assert.ok(whyUnread(why).short && whyUnread(why).long, why);
  }
});

test("an unconfirmed value decides nothing in a comparison", () => {
  assert.equal(verdict([["Covered", "€20"], ["Covered", "€30"]]), "different");
  assert.equal(verdict([["Covered", null], ["Covered", "€30"]]), "unknown");
  assert.equal(verdict([[null, null], ["Excluded", ""]]), "unknown");
  assert.equal(verdict([["Covered", null], ["Excluded", ""]]), "different");
  assert.equal(verdict([["Covered", "€30"], ["Covered", "€30"]]), "same");
});
