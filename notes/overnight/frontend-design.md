# Frontend design note (prototype in `frontend/`)

Built with the three design skills you named. Impeccable classes this as an **Operate** surface (a reading and checking tool), so it favours scanability and restraint over expression.

## Who it is for
A hiring manager or technical reviewer with about 90 seconds, who wants to see that (1) the data is structured, (2) every value is traceable to a page and quote, and (3) the project can compare a plan with a baseline. A second reader is an analyst checking one plan. (Assumption, see the question in `evening3-scope.md`.)

## Screens
1. **Plan list.** Headline question, country filter, search, and per plan a 15-bar strip (one bar per area, coloured by status) plus "N of 15 covered". The strip shows the shape of a plan before you open it.
2. **Benefits by area.** Plan-level facts (access model, territory, overall limit, general waiting), then one row per area: status, limits, what you pay, and a "Show source" toggle that reveals the page numbers and exact quotes. General exclusions below.
3. **Against the baseline** (mock). Plan status next to a placeholder expectation, with a flag chip.
4. **Gap flags** (mock). Only the flagged areas, worst first, each with its evidence.

## Layout and visual direction
Warm paper background, near-black ink, one deep teal accent. Status colours are green / amber / red / grey, always paired with a text label (never colour alone). System sans-serif stack so nothing is fetched. A single 1152px column, rows separated by rules instead of cards; no gradients, shadows or icons. Controls are 44px tall, focus rings are always visible, reduced motion is respected. Mobile: rows stack to one column.

Why not bolder: the product is trust in numbers, so the quotes and the status strip carry the page.

## Components
`App` (hash router), `PlanList`, `Strip`, `PlanView` (tabs), `Benefits`, `Quotes`, `Fact`, `Baseline`, `Gaps`, `FlagChip`, `MockBanner`. Data in `src/data.ts`, mock in `src/baseline.mock.ts`.

## How it reads data
`import.meta.glob` over `data/labels/claude/*.json` at build time. When gold exists, change that one glob to `data/gold/*.json`. Nothing else changes, because gold has the same shape as a label.

## Stack
**Recommended: React + Vite + TypeScript + Tailwind.** It matches the stack in CLAUDE.md (React + TS), starts in seconds, and builds to static files.

| Alternative | Gains | Costs |
|---|---|---|
| Astro (islands) | Faster, simplest static deploy; content-site feel | A second mental model; the interactive parts still need React |
| Next.js static export | One path to a later server-rendered or API-backed demo; routing built in | Heavier; the static export drops the features that justify it |

## Checks I did and did not do
- Done: `tsc --noEmit`, `vite build`, screenshots at 1280 and 390 wide (`notes/overnight/screens/`).
- Done: the impeccable detector over `frontend/src` (no findings).
- Not done: keyboard walk-through, screen-reader test, contrast measurement. Status text and chips use colours picked by eye.
- Known rough edges: the "Show source" link sits slightly low in each row; 15 near-identical rows are dense on a phone; the plan name for some documents is long.
