// Why a plan should be read with care, in plain words. No data imports, so node can test it.
import { labels } from "./i18n.ts";

type Flag = "automatic" | "old" | "undated" | "no_quotes" | "known_wrong" | "tariff" | "untested" | "blocked" | "dead" | "elsewhere";

const SHORT = labels<Flag>({
  automatic: ["lido automaticamente, não revisto", "read automatically, not reviewed"],
  old: ["documento antigo", "old document"],
  undated: ["documento sem data", "undated document"],
  no_quotes: ["citações não verificáveis", "quotes that cannot be checked"],
  known_wrong: ["erro conhecido na leitura", "known reading mistake"],
  tariff: ["valores que não conseguimos registar", "amounts we cannot record"],
  untested: ["método não testado neste país", "method not tested for this country"],
  blocked: ["não lido: o site não deixa descarregar", "not read: the site blocks downloads"],
  dead: ["não lido: a ligação deixou de funcionar", "not read: the link no longer works"],
  elsewhere: ["não lido: não está no site da seguradora", "not read: not on the insurer's own site"],
});
const LONG = labels<Flag>({
  automatic: [
    "Dois modelos de empresas diferentes leram o documento em separado e nenhuma pessoa o reviu. Só mostramos um valor quando os dois coincidem, mas podem cometer o mesmo erro.",
    "Two models from different companies read the document apart and no person reviewed it. A value is shown only where both agree, but they can make the same mistake.",
  ],
  old: ["O plano pode ter mudado. Peça à seguradora o documento em vigor.", "The plan may have changed. Ask the insurer for the current document."],
  undated: ["O ficheiro não diz quando foi feito. Pode ser antigo.", "The file does not say when it was made. It may be old."],
  no_quotes: [
    "Parte do texto deste PDF não se consegue ler por software, por isso não pudemos verificar algumas citações. Esses valores aparecem como «Não confirmado».",
    'Part of this PDF\'s text cannot be read by software, so some quotes could not be checked. Those values appear as "Not confirmed".',
  ],
  known_wrong: [
    "Os dois modelos registaram valores do reembolso, para cuidados fora da rede, como se valessem para todos os cuidados. Por isso não os mostramos.",
    "Both models recorded amounts for reimbursement, outside the insurer's network, as if they applied to all care. So they are not shown.",
  ],
  tariff: [
    "O documento indica muitos valores como percentagem da tarifa do Estado, que o nosso formato não guarda. Veja os limites e o que paga no PDF.",
    "The document gives many amounts as a share of the state tariff, which our format cannot hold. See the limits and what you pay in the PDF.",
  ],
  untested: ["Nunca medimos quantas vezes este método acerta em documentos franceses ou italianos.", "We have never measured how often this method is right on French or Italian documents."],
  blocked: ["O site da seguradora não permite que programas descarreguem o documento.", "The insurer's site does not let programs download the document."],
  dead: ["O documento já não está onde estava. A ligação abre o site da seguradora.", "The document is no longer where it was. The link opens the insurer's site."],
  elsewhere: ["Só encontrámos o documento no site de outra empresa.", "We found the document only on another company's site."],
});

// shortcut: two years is a guess at when a yearly document is out of date; change it if insurers say otherwise
const OLD_AFTER_YEARS = 2;

export type Shown = { key: string; short: string; long: string };
const show = (key: Flag, note = ""): Shown => ({ key, short: SHORT[key] + note, long: LONG[key] });

/** `date` is when the PDF file was last changed (data/document_dates.json), or undefined if it does not say. */
export function flagsOf(p: { automatic: boolean; country: string; flags?: string[] }, date: string | undefined, today = new Date()): Shown[] {
  const limit = new Date(today);
  limit.setFullYear(limit.getFullYear() - OLD_AFTER_YEARS);
  return [
    ...(p.automatic ? [show("automatic")] : []),
    ...(!date ? [show("undated")] : new Date(date) < limit ? [show("old", ` (${date.slice(0, 4)})`)] : []),
    ...(p.flags ?? []).map((f) => show(f as Flag)),
    ...(p.automatic && (p.country === "FR" || p.country === "IT") ? [show("untested")] : []),
  ];
}
export const whyUnread = (why: string): Shown => show(why as Flag);
