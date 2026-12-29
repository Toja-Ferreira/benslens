import assert from "node:assert/strict";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { test } from "node:test";
import { brand, mapped } from "./brand.ts";

const data = new URL("../../data/", import.meta.url);
const read = (path: string) => JSON.parse(readFileSync(new URL(path, data), "utf8"));
const inDir = (dir: string) => readdirSync(new URL(dir, data)).filter((f) => f.endsWith(".json") && !f.endsWith(".error.json")).map((f) => read(dir + f));
const all: { country: string; insurer: string }[] = [...inDir("gold/"), ...inDir("labels/automatic/"), ...read("listed.json")].filter((p) => p.insurer);

test("every insurer outside Ireland has a short name, and no short name is left over", () => {
  assert.ok(all.length > 60);
  for (const p of all) if (p.country !== "IE") assert.doesNotMatch(brand(p.insurer), /\bS\.?A\b|S\.p\.A|Companhia|.{33}/, p.insurer);
  for (const name of mapped) assert.ok(all.some((p) => p.insurer === name), name);
});

test("the score the site gives for settled values is the one the script wrote", () => {
  const [, right, of, pct] = /\*\*All\*\* \| \d+ \| \d+ \| (\d+) of (\d+) \((\d+%)\)/.exec(readFileSync(new URL("eval/settled-dev.md", data), "utf8"))!;
  const site = readFileSync(new URL("./Compare.tsx", import.meta.url), "utf8");
  assert.ok(site.includes(`${right} de ${of} valores destes (${pct})`) && site.includes(`${right} of ${of} such values right (${pct})`));
});

test("the link preview points at an image that is published with the site", () => {
  const html = readFileSync(new URL("../index.html", import.meta.url), "utf8");
  const image = /og:image" content="https:\/\/toja-ferreira\.github\.io\/benslens\/([^"]+)"/.exec(html);
  assert.ok(image && existsSync(new URL(`../public/${image[1]}`, import.meta.url)));
});
