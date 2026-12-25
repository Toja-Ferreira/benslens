import assert from "node:assert/strict";
import { test } from "node:test";
import { setLang } from "./i18n.ts";
import { gap } from "./gaps.ts";

setLang("en");

test("a gap needs the plan to exclude it and the public system not to cover all of it", () => {
  assert.equal(gap("excluded", "not_covered").level, "gap");
  assert.equal(gap("excluded", "partial").level, "gap");
  assert.equal(gap("excluded", "covered").level, "ok");
  assert.equal(gap("covered", "not_covered").level, "ok");
});

test("what nobody states or settles is a check, never a gap", () => {
  for (const plan of ["not_stated", "optional_addon", "differs"] as const) assert.equal(gap(plan, "not_covered").level, "check");
  for (const system of ["not_stated", "unsettled"] as const) assert.equal(gap("excluded", system).level, "check");
});

test("the text names both sides", () => {
  assert.equal(gap("excluded", "partial").text, "The plan excludes this; the public system covers only part of it.");
});
