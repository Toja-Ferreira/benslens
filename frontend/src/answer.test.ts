import assert from "node:assert/strict";
import { test } from "node:test";
import { blocks, bold } from "./answer.ts";

test("tables, lists and paragraphs are told apart", () => {
  const b = blocks("Intro\n\n| A | B |\n|---|---|\n| 1 | 2 |\n| 3 | 4 |\n\n- one\n- two");
  assert.deepEqual(b[0], { kind: "p", text: "Intro" });
  assert.deepEqual(b[1], { kind: "table", head: ["A", "B"], rows: [["1", "2"], ["3", "4"]] });
  assert.deepEqual(b[2], { kind: "ul", items: ["one", "two"] });
});

test("a pipe in plain text is not a table", () => {
  assert.deepEqual(blocks("| not a table"), [{ kind: "p", text: "| not a table" }]);
});

test("bold markers are split out and html is left alone", () => {
  assert.deepEqual(bold("a **b** <i>c</i>"), [
    { text: "a ", bold: false }, { text: "b", bold: true }, { text: " <i>c</i>", bold: false },
  ]);
});
