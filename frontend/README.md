# benslens frontend (prototype)

React + TypeScript + Tailwind app. The plan pages read the reference answers (`../data/gold/*.json`) and their known errors (`../data/caveats.json`) at build time, the same files the chat uses. Only the chat needs the backend.

```bash
cd frontend
npm install
npm run dev      # http://localhost:5173
npm test         # formatting and gap rules
npm run build    # type-check + production build into dist/
```

Screens: chat, plan list, compare (up to 3 plans), benefits by area (source page and quote, linked to the PDF page), "against public healthcare", and gap flags.

## Where the data comes from
- **Real:** every value on "Benefits by area" and every quote. They come from the reference answers, which are model-assisted and only partly checked by hand (see the main README).
- **Real, not checked by a person:** what the public system covers (`../data/baseline/`, written by `scripts/baseline.py`). It describes a standard working adult, and the screens say so.
- **Computed:** gap flags, from the plan and its country's baseline (`src/gaps.ts`), never stored.

## Known gaps
- Types in `src/data.ts` are written by hand from `backend/app/schema.py`; generate them when the schema settles.
- Only the labelled tier of each document is shown.
- CI runs `npm test` and the build. `make up` does not start it.
