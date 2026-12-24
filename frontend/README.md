# benslens frontend (prototype)

React + TypeScript + Tailwind app. The plan pages read the reference answers (`../data/gold/*.json`) and their known errors (`../data/caveats.json`) at build time, the same files the chat uses. Only the chat needs the backend.

```bash
cd frontend
npm install
npm run dev      # http://localhost:5173
npm test         # formatting rules
npm run build    # type-check + production build into dist/
```

Screens: chat, plan list, compare (up to 3 plans), benefits by area (source page and quote, linked to the PDF page), "against the baseline", and gap flags.

## What is real and what is mocked
- **Real:** every value on "Benefits by area" and every quote. They come from the reference answers, which are model-assisted and only partly checked by hand (see the main README).
- **Mocked:** the Baseline and the gap flags (`src/baseline.mock.ts`). The project has no statutory baseline yet. The placeholder expectations ("core / common / extra") are not facts about any public system, and both screens say so on the page. The flag rule only reads the status already in the label. Gap flags are meant to be computed from Plan + Baseline (CLAUDE.md), never stored in Plan.

## Known gaps
- Types in `src/data.ts` are written by hand from `backend/app/schema.py`; generate them when the schema settles.
- Only the labelled tier of each document is shown.
- CI runs `npm test` and the build. `make up` does not start it.
