import { useRef, useState } from "react";
import { blocks, bold } from "./answer";
import { plans } from "./data";
import { t } from "./i18n";

type Source = { plan_id: string; page: number; quote: string; link: string };
type Reply = { text: string; sources: Source[]; unverified: string[]; notice: string };
type Turn = { role: "user" | "assistant"; content: string; reply?: Reply };

const starters = () => [
  t("Que planos portugueses cobrem medicina dentária?", "Which Laya plans cover emergency casualty visits, and how much?"),
  t("Compare a cobertura dentária dos planos portugueses para empresas.", "Compare dental cover for the Portuguese group plans."),
  t("O que diz o Médis PME sobre gravidez e parto?", "What does Vhi Company Plan say about maternity?"),
];
const notice = (reply: Reply) => {
  const used = plans.filter((p) => p.automatic && reply.sources.some((s) => s.plan_id === p.plan_id)).map((p) => p.product_name);
  return t(`Isto é informação, não um conselho. Confirme com a seguradora.${used.length ? ` Alguns destes valores foram lidos por dois modelos e ninguém os reviu: ${used.join(", ")}.` : ""}`, reply.notice);
};

async function ask(turns: Turn[]): Promise<Reply> {
  const messages = turns.map(({ role, content, reply }) => ({ role, content, unverified: reply?.unverified ?? [] }));
  let response: Response;
  try {
    response = await fetch("/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ messages }) });
  } catch {
    throw new Error(t("O assistente não está a funcionar. Inicie o servidor com `make up`, ou veja os planos.", "The assistant is not running. Start the backend with `make up`, or browse the plans instead."));
  }
  if (response.status === 503) throw new Error(t("O assistente ainda não tem um modelo de linguagem configurado (ver .env.example). Pode ver os planos na mesma.", "The assistant has no language model set up yet (see .env.example). You can still browse the plans."));
  if (response.status === 429) throw new Error(t("Demasiadas perguntas por agora. Espere um pouco, ou veja os planos.", "Too many questions for now. Wait a little, or browse the plans."));
  if (!response.ok) throw new Error(t("O modelo de linguagem não respondeu. Tente daqui a pouco.", "The language model did not answer. Try again in a moment."));
  return response.json();
}

function Answer({ text }: { text: string }) {
  const inline = (s: string) => bold(s).map((p, i) => (p.bold ? <strong key={i}>{p.text}</strong> : <span key={i}>{p.text}</span>));
  return (
    <div className="space-y-3">
      {blocks(text).map((b, i) =>
        b.kind === "p" ? <p key={i}>{inline(b.text)}</p>
        : b.kind === "ul" ? <ul key={i} className="list-disc space-y-1 pl-5">{b.items.map((t, j) => <li key={j}>{inline(t)}</li>)}</ul>
        : (
          <div key={i} className="overflow-x-auto">
            <table className="w-full border-collapse text-left text-sm">
              <thead><tr>{b.head.map((h, j) => <th key={j} className="border-b border-rule py-1 pr-4 font-semibold">{inline(h)}</th>)}</tr></thead>
              <tbody>{b.rows.map((r, j) => <tr key={j}>{r.map((c, k) => <td key={k} className="border-b border-rule py-1 pr-4 align-top">{inline(c)}</td>)}</tr>)}</tbody>
            </table>
          </div>
        ),
      )}
    </div>
  );
}

function Sources({ reply }: { reply: Reply }) {
  return (
    <div className="mt-4 space-y-3 text-sm">
      {reply.unverified.length > 0 && (
        <p className="rounded border border-check p-2 text-check" role="note">
          {t("Não encontrado no que consultei:", "Not found in what I looked up:")} {reply.unverified.join(", ")}. {t("Não confie nestes números sem os confirmar.", "Do not rely on these numbers without checking.")}
        </p>
      )}
      {reply.sources.length > 0 && (
        <details>
          <summary className="cursor-pointer py-1 text-accent underline underline-offset-4">{t("Fontes", "Sources")} ({reply.sources.length})</summary>
          <ul className="mt-2 space-y-2">
            {reply.sources.map((s, i) => (
              <li key={i} className="border-l-2 border-rule pl-3">
                <span className="text-muted">{s.plan_id}, {t("página", "page")} {s.page}: </span>“{s.quote}”{" "}
                <a className="whitespace-nowrap text-accent underline underline-offset-4" href={s.link} target="_blank" rel="noreferrer">{t("Abrir o PDF da seguradora na página", "Open the insurer’s PDF at page")} {s.page}</a>
              </li>
            ))}
          </ul>
        </details>
      )}
      <p className="text-muted">{notice(reply)}</p>
    </div>
  );
}

export default function Chat() {
  const [turns, setTurns] = useState<Turn[]>([]);
  const [text, setText] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const end = useRef<HTMLDivElement>(null);

  async function send(question: string) {
    const q = question.trim();
    if (!q || busy) return;
    const next: Turn[] = [...turns, { role: "user", content: q }];
    setTurns(next); setText(""); setError(""); setBusy(true);
    try {
      const reply = await ask(next);
      setTurns([...next, { role: "assistant", content: reply.text, reply }]);
    } catch (e) {
      setError(e instanceof Error ? e.message : t("Algo correu mal.", "Something went wrong."));
    } finally {
      setBusy(false);
      setTimeout(() => end.current?.scrollIntoView({ block: "end" }), 0);
    }
  }

  return (
    <div className="mx-auto max-w-3xl">
      <h1 className="text-3xl font-semibold tracking-tight">{t("Pergunte sobre os planos", "Ask about the plans")}</h1>
      <p className="mt-2 text-muted">
        {t(
          `Perguntas sobre ${plans.length} documentos de seguros de saúde de Portugal, Espanha, França, Itália e Irlanda. Cada valor vem com a citação e a página de onde foi tirado. Não recomenda planos. É um protótipo: só parte dos dados foi verificada e ${plans.filter((p) => p.automatic).length} dos documentos foram lidos por dois modelos sem revisão. Confirme cada citação no PDF.`,
          `Questions about ${plans.length} health insurance documents from Portugal, Spain, France, Italy and Ireland. Every figure comes with the quote and page it was taken from. It does not recommend plans. Prototype: the data is only partly audited, and ${plans.filter((p) => p.automatic).length} of the documents were read by two models without review, so check each quote against the PDF.`,
        )}
      </p>
      <div className="mt-8 space-y-6" aria-live="polite">
        {turns.map((t, i) => t.role === "user" ? (
          <p key={i} className="ml-auto w-fit max-w-[85%] rounded bg-accent-soft px-4 py-2">{t.content}</p>
        ) : (
          <div key={i} className="rounded border border-rule bg-card p-4">
            <Answer text={t.content} />
            {t.reply && <Sources reply={t.reply} />}
          </div>
        ))}
        {busy && <p className="text-muted">{t("A procurar…", "Looking it up…")}</p>}
        {error && <p role="alert" className="rounded border border-excluded p-3 text-excluded">{error} <a className="underline" href="#/plans">{t("Ver todos os planos", "Browse all plans")}</a></p>}
        <div ref={end} />
      </div>
      {turns.length === 0 && (
        <div className="mt-6 flex flex-wrap gap-2">
          {starters().map((s) => (
            <button key={s} onClick={() => send(s)} className="min-h-11 rounded border border-rule bg-card px-3 py-2 text-left text-sm hover:bg-accent-soft">{s}</button>
          ))}
        </div>
      )}
      <form className="sticky bottom-0 mt-6 flex gap-2 bg-paper py-4" onSubmit={(e) => { e.preventDefault(); send(text); }}>
        <label className="sr-only" htmlFor="q">{t("A sua pergunta", "Your question")}</label>
        <input id="q" value={text} onChange={(e) => setText(e.target.value)} maxLength={2000} placeholder={t("Escreva a sua pergunta", "Ask a question, in any language")}
          className="min-h-11 flex-1 rounded border border-rule bg-card px-3" />
        <button disabled={busy || !text.trim()} className="min-h-11 rounded bg-accent px-5 text-card disabled:opacity-50">{t("Perguntar", "Ask")}</button>
      </form>
    </div>
  );
}
