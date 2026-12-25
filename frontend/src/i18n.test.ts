import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { afterEach, test } from "node:test";
import { PERIOD, STATUS_LABEL, costText, limitText, slotText } from "./format.ts";
import { gap } from "./gaps.ts";
import { lang, setLang } from "./i18n.ts";
import { reportUrl } from "./report.ts";

afterEach(() => setLang("pt"));

test("Portuguese is the default and labels follow the switch", () => {
  assert.equal(lang, "pt");
  assert.equal(STATUS_LABEL.excluded, "Excluído");
  setLang("en");
  assert.equal(STATUS_LABEL.excluded, "Excluded");
  assert.deepEqual(Object.keys(STATUS_LABEL).length, 5);
});

test("amounts and silence read correctly in Portuguese", () => {
  assert.equal(limitText({ money: { amount: 1500.5 }, max_count: null, basis: "per_year", evidence: [] }).replace(/\s/g, " "), "1500,5 € · por ano");
  assert.equal(costText({ kind: "excess", money: { amount: 50 }, member_pct: null, basis: "per_event", evidence: [] }).replace(/\s/g, " "), "50 € de franquia · por ocorrência");
  assert.equal(slotText("not_stated", []), "Não indicado");
  assert.equal(slotText("none", []), "Nenhum: o documento diz isso");
  assert.match(gap("excluded", "partial").text, /^O plano exclui isto; o sistema público cobre só uma parte\.$/);
});

test("every corrected period has a translation", () => {
  const caveats = JSON.parse(readFileSync(new URL("../../data/caveats.json", import.meta.url), "utf8"));
  for (const c of caveats) if (c.period) assert.ok(c.period in PERIOD, c.period);
});

test("a report carries the plan, the benefit and the page it is about", () => {
  const url = new URL(reportUrl("pt_x", "Seguro & Saúde", "Medicina dentária", "https://a.pt/x.pdf"));
  assert.equal(url.origin + url.pathname, "https://github.com/Toja-Ferreira/benslens/issues/new");
  assert.match(url.searchParams.get("title")!, /pt_x.*Medicina dentária/);
  assert.match(url.searchParams.get("body")!, /Seguro & Saúde[\s\S]*https:\/\/a\.pt\/x\.pdf/);
});
