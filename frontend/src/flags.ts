// Why a plan should be read with care, in plain words. No data imports, so node can test it.
import { labels } from "./i18n.ts";

type Flag = "automatic" | "old" | "undated" | "no_quotes" | "network" | "tariff" | "untested" | "blocked" | "dead" | "elsewhere" | "old_same" | "changed" | "gone" | "two_products" | "seen";

const SHORT = labels<Flag>({
  automatic: ["lido automaticamente, não revisto", "read automatically, not reviewed"],
  old: ["documento de {year}", "document from {year}"],
  old_same: ["documento de {year}, ainda publicado pela seguradora", "document from {year}, still published by the insurer"],
  changed: ["documento alterado", "document changed"],
  gone: ["documento retirado", "document removed"],
  two_products: ["dois seguros num documento", "two products in one document"],
  undated: ["documento sem data", "undated document"],
  seen: ["citações lidas na imagem da página", "quotes read on a picture of the page"],
  no_quotes: ["citações não verificáveis", "quotes that cannot be checked"],
  network: ["valores só para a rede da seguradora", "values for the insurer's network only"],
  tariff: ["valores que não conseguimos registar", "amounts we cannot record"],
  untested: ["método não testado neste país", "method not tested for this country"],
  blocked: ["não lido: o site não deixa descarregar", "not read: the site blocks downloads"],
  dead: ["não lido: a ligação deixou de funcionar", "not read: the link no longer works"],
  elsewhere: ["não lido: não está no site da seguradora", "not read: not on the insurer's own site"],
});
const LONG = labels<Flag>({
  automatic: [
    "Dois modelos de empresas diferentes leram o documento em separado e nenhuma pessoa o reviu. Mostramos um valor quando os dois coincidem, mas podem cometer o mesmo erro. Alguns dos outros foram decididos pelo Claude, a partir do PDF, e estão marcados.",
    "Two models from different companies read the document apart and no person reviewed it. A value is shown where both agree, but they can make the same mistake. Some of the others were settled by Claude from the PDF, and are marked.",
  ],
  old: ["O plano pode ter mudado. Peça à seguradora o documento em vigor.", "The plan may have changed. Ask the insurer for the current document."],
  old_same: [
    "Não encontrámos uma edição mais recente. O plano pode ter mudado: confirme com a seguradora. O ano é o da data do ficheiro.",
    "We found no newer edition. The plan may have changed: confirm with the insurer. The year is from the file's date.",
  ],
  changed: [
    "A seguradora alterou o texto do documento depois da nossa leitura. Estes valores são da versão anterior: veja o PDF atual.",
    "The insurer changed the document's text after we read it. These values are from the earlier version: see the current PDF.",
  ],
  gone: [
    "A seguradora retirou o documento desta ligação depois da nossa leitura. O plano pode já não existir.",
    "The insurer removed the document from this link after we read it. The plan may no longer exist.",
  ],
  two_products: [
    "O documento junta o Médis Light e o Médis Dental. O dentista e as 2 consultas online por ano estão na lista do Médis Dental, não na do Médis Light.",
    "The document covers both Médis Light and Médis Dental. The dentist and the 2 online consultations a year are in the Médis Dental list, not in Médis Light's.",
  ],
  undated: ["O ficheiro não diz quando foi feito. Pode ser antigo.", "The file does not say when it was made. It may be old."],
  seen: [
    "Parte do texto deste PDF não se consegue ler por software. O Claude leu essas citações na imagem da página, e nenhum programa as pôde confirmar.",
    "Part of this PDF's text cannot be read by software. Claude read those quotes on a picture of the page, and no program could confirm them.",
  ],
  no_quotes: [
    "Parte do texto deste PDF não se consegue ler por software, por isso não pudemos verificar algumas citações. Esses valores aparecem como «Não confirmado».",
    'Part of this PDF\'s text cannot be read by software, so some quotes could not be checked. Those values appear as "Not confirmed".',
  ],
  network: [
    "Este plano também paga cuidados fora da rede da seguradora, por reembolso, com outros limites e com uma parte a seu cargo. Veja-os no PDF.",
    "This plan also pays for care outside the insurer's network, by reimbursement, with other limits and with a share you pay. See them in the PDF.",
  ],
  tariff: [
    "O documento indica muitos valores como percentagem da tarifa do Estado, que o nosso formato não guarda. Explicamo-los em cada benefício, em «Não confirmado».",
    "The document gives many amounts as a share of the state tariff, which our format cannot hold. Each benefit explains them, under 'Not confirmed'.",
  ],
  untested: ["Nunca medimos quantas vezes este método acerta em documentos franceses ou italianos.", "We have never measured how often this method is right on French or Italian documents."],
  blocked: ["O site da seguradora não permite que programas descarreguem o documento.", "The insurer's site does not let programs download the document."],
  dead: ["O documento já não está onde estava. A ligação abre o site da seguradora.", "The document is no longer where it was. The link opens the insurer's site."],
  elsewhere: ["Só encontrámos o documento no site de outra empresa.", "We found the document only on another company's site."],
});

// shortcut: two years is a guess at when a yearly document is out of date; change it if insurers say otherwise
const OLD_AFTER_YEARS = 2;

export type Shown = { key: string; short: string; long: string };
const show = (key: Flag, year = ""): Shown => ({ key, short: SHORT[key].replace("{year}", year), long: LONG[key] });

/** `date` is when the PDF file was last changed (data/document_dates.json), or undefined if it does not say.
 * `now` is what scripts/watch.py found at the link: same, changed, gone, unknown, or undefined if it did not run. */
export function flagsOf(p: { automatic: boolean; country: string; flags?: string[] }, date: string | undefined, now?: string, today = new Date()): Shown[] {
  const limit = new Date(today);
  limit.setFullYear(limit.getFullYear() - OLD_AFTER_YEARS);
  return [
    ...(now === "changed" || now === "gone" ? [show(now)] : []),
    ...(p.automatic ? [show("automatic")] : []),
    ...(!date ? [show("undated")] : new Date(date) < limit ? [show(now === "same" ? "old_same" : "old", date.slice(0, 4))] : []),
    ...(p.flags ?? []).map((f) => show(f as Flag)),
    ...(p.automatic && (p.country === "FR" || p.country === "IT") ? [show("untested")] : []),
  ];
}
export const whyUnread = (why: string): Shown => show(why as Flag);
