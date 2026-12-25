// The interface in European Portuguese (default) and English. Quotes from documents are never translated.
export type Lang = "pt" | "en";
const stored = () => { try { return globalThis.localStorage?.getItem("lang"); } catch { return null; } }; // storage can be blocked
export let lang: Lang = stored() === "en" ? "en" : "pt";
export function setLang(next: Lang) {
  lang = next;
  try { globalThis.localStorage?.setItem("lang", next); } catch { /* the choice lasts until the page closes */ }
}
export const t = <T,>(pt: T, en: T): T => (lang === "pt" ? pt : en);

// A record of labels that reads in the current language each time it is used.
export function labels<K extends string>(pairs: Record<K, readonly [pt: string, en: string]>): Record<K, string> {
  const out = {} as Record<K, string>;
  for (const key in pairs) Object.defineProperty(out, key, { enumerable: true, get: () => t(pairs[key][0], pairs[key][1]) });
  return out;
}
