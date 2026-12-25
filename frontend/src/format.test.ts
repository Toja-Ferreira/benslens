import assert from "node:assert/strict";
import { test } from "node:test";
import { setLang } from "./i18n.ts";
import { costText, limitText, slotText, waitingText } from "./format.ts";

setLang("en");

test("silence is never shown as none", () => {
  assert.equal(slotText("not_stated", []), "Not stated");
  assert.equal(slotText("none", []), "None: the document says so");
  assert.equal(waitingText("not_stated", null), "Not stated");
  assert.equal(waitingText("stated", 240), "240 days");
  assert.equal(waitingText("differs", null), "Readings differ: check the source");
});

test("a known error shows the document's own period, not the recorded one", () => {
  const l = { money: { amount: 30 }, max_count: null, basis: "per_year" as const, evidence: [], period: "per 24 months" };
  assert.equal(limitText(l), "€30 · per 24 months");
});

test("amounts keep their basis and who pays", () => {
  assert.equal(limitText({ money: { amount: 20000 }, max_count: null, basis: "per_event", evidence: [] }), "€20,000 · per event");
  assert.equal(limitText({ money: null, max_count: 1, basis: "unspecified", evidence: [] }), "max 1 · no period stated");
  assert.equal(costText({ kind: "coinsurance", money: null, member_pct: 50, basis: "per_visit", evidence: [] }), "50% you pay · per visit");
});
