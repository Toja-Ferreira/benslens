import { useRef, useState } from "react";
import { blocks, bold } from "./answer";
import { plans } from "./data";

type Source = { plan_id: string; page: number; quote: string; link: string };
type Reply = { text: string; sources: Source[]; unverified: string[]; notice: string };
type Turn = { role: "user" | "assistant"; content: string; reply?: Reply };

const STARTERS = [
  "Which Laya plans cover emergency casualty visits, and how much?",
  "Compare dental cover for the Portuguese group plans.",
  "What does Vhi Company Plan say about maternity?",
];

async function ask(turns: Turn[]): Promise<Reply> {
  const messages = turns.map(({ role, content, reply }) => ({ role, content, unverified: reply?.unverified ?? [] }));
  let response: Response;
  try {
    response = await fetch("/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ messages }) });
  } catch {
    throw new Error("The assistant is not running. Start the backend with `make up`, or browse the plans instead.");
  }
  if (response.status === 503) throw new Error("The assistant has no language model set up yet (see .env.example). You can still browse the plans.");
  if (response.status === 429) throw new Error("Too many questions for now. Wait a little, or browse the plans.");
  if (!response.ok) throw new Error("The language model did not answer. Try again in a moment.");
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
          Not found in what I looked up: {reply.unverified.join(", ")}. Do not rely on these numbers without checking.
        </p>
      )}
      {reply.sources.length > 0 && (
        <details>
          <summary className="cursor-pointer py-1 text-accent underline underline-offset-4">Sources ({reply.sources.length})</summary>
          <ul className="mt-2 space-y-2">
            {reply.sources.map((s, i) => (
              <li key={i} className="border-l-2 border-rule pl-3">
                <span className="text-muted">{s.plan_id}, page {s.page}: </span>“{s.quote}”{" "}
                <a className="whitespace-nowrap text-accent underline underline-offset-4" href={s.link} target="_blank" rel="noreferrer">Open the insurer’s PDF at page {s.page}</a>
              </li>
            ))}
          </ul>
        </details>
      )}
      <p className="text-muted">{reply.notice}</p>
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
      setError(e instanceof Error ? e.message : "Something went wrong.");
    } finally {
      setBusy(false);
      setTimeout(() => end.current?.scrollIntoView({ block: "end" }), 0);
    }
  }

  return (
    <div className="mx-auto max-w-3xl">
      <h1 className="text-3xl font-semibold tracking-tight">Ask about the plans</h1>
      <p className="mt-2 text-muted">
        Questions about {plans.length} health insurance documents from Portugal, Spain and Ireland. Every figure comes with the quote
        and page it was taken from. It does not recommend plans. Prototype: the data is only partly audited, and {plans.filter((p) => p.automatic).length} of the documents were read by two models without review, so check each quote against the PDF.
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
        {busy && <p className="text-muted">Looking it up…</p>}
        {error && <p role="alert" className="rounded border border-excluded p-3 text-excluded">{error} <a className="underline" href="#/plans">Browse all plans</a></p>}
        <div ref={end} />
      </div>
      {turns.length === 0 && (
        <div className="mt-6 flex flex-wrap gap-2">
          {STARTERS.map((s) => (
            <button key={s} onClick={() => send(s)} className="min-h-11 rounded border border-rule bg-card px-3 py-2 text-left text-sm hover:bg-accent-soft">{s}</button>
          ))}
        </div>
      )}
      <form className="sticky bottom-0 mt-6 flex gap-2 bg-paper py-4" onSubmit={(e) => { e.preventDefault(); send(text); }}>
        <label className="sr-only" htmlFor="q">Your question</label>
        <input id="q" value={text} onChange={(e) => setText(e.target.value)} maxLength={2000} placeholder="Ask a question, in any of the three languages"
          className="min-h-11 flex-1 rounded border border-rule bg-card px-3" />
        <button disabled={busy || !text.trim()} className="min-h-11 rounded bg-accent px-5 text-card disabled:opacity-50">Ask</button>
      </form>
    </div>
  );
}
