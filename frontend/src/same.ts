// What the comparison may conclude about one area. No data imports, so node can test it.
export type Verdict = "different" | "same" | "unknown";

/** One list per plan: the status and each figure as read by a person, or null where the value is not confirmed.
 *  An unconfirmed value never makes plans different, and never makes them the same. */
export function verdict(cells: (string | null)[][]): Verdict {
  const rows = cells[0].map((_, i) => cells.map((c) => c[i]));
  if (rows.some((r) => new Set(r.filter((v) => v !== null)).size > 1)) return "different";
  return rows.some((r) => r.includes(null)) ? "unknown" : "same";
}
