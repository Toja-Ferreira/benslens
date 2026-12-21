# benslens frontend (prototype)

Static React + TypeScript + Tailwind app that reads the **Claude reference labels** (`../data/labels/claude/*.json`) at build time. No backend, no network calls.

```bash
cd frontend
npm install
npm run dev      # http://localhost:5173
npm test         # formatting rules
npm run build    # type-check + production build into dist/
```

Screens: plan list, compare (up to 3 plans), benefits by area (source page and quote, linked to the PDF page), "against the baseline", and gap flags.

## What is real and what is mocked
- **Real:** every value on "Benefits by area" and every quote. They come straight from the labels. These are labeller A's labels, not gold: gold is not finished.
- **Mocked:** the Baseline and the gap flags (`src/baseline.mock.ts`). The project has no statutory baseline yet. The placeholder expectations ("core / common / extra") are not facts about any public system, and both screens say so on the page. The flag rule only reads the status already in the label. Gap flags are meant to be computed from Plan + Baseline (CLAUDE.md), never stored in Plan.

## Known gaps
- Types in `src/data.ts` are written by hand from `backend/app/schema.py`; generate them when the schema settles.
- Only the labelled tier of each document is shown.
- CI runs `npm test` and the build. `make up` does not start it.
- Design notes: `../notes/overnight/frontend-design.md`.
