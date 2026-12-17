# NyayaSetu Frontend Checklist (Next.js + Tailwind v4 · Maze & Lattice UI)

## Phase F0: Next.js App Scaffold & Design Tokens (`frontend/`)
- [x] Scaffold Next.js App Router + TypeScript + Tailwind CSS v4 inside `frontend/` (`package.json`, `tsconfig.json`, `postcss.config.mjs`, `next.config.ts`, `frontend/.env.example`).
- [x] Configure `next.config.ts` rewrites (`/api/v1/:path*` and `/health` -> `FASTAPI_URL`, default `http://127.0.0.1:8000`).
- [x] Configure `frontend/src/app/layout.tsx` with `Newsreader`, `DM_Sans`, and `Noto_Sans_Devanagari` (`next/font/google`).
- [x] Author `frontend/src/app/globals.css` using Tailwind v4 `@theme` for all Maze (`#f5f4f0`, `#ffffff`, `#1c1c1c`, `#000000`, `#706f6c`, `#eae6e1`, `#d2cec6`, `#dbf570`, `#4b5b0a`) and Lattice (`#f7f6f2`, `#001f1f`, `#cdface`, `#e4f7f9`, `#f8fbe7`, `#e1e1fa`, `#fff3c2`, `#fcf2fe`) tokens + `@media print` Action Sheet styles (F9).

## Phase F1: Typed API Client & Bilingual Copy (`frontend/src/lib/`)
- [x] Implement `frontend/src/lib/types.ts` matching all FastAPI Pydantic request/response schemas.
- [x] Implement `frontend/src/lib/api.ts` (`fetchMeta`, `searchLaw`, `clarifyResults`, `listCards`, `fetchCrosswalk`, `fetchActionSheet`, `checkDeadline`, `draftNotice`, `submitFeedback`) with clean HTTP 422 bilingual error handling.
- [x] Implement `frontend/src/lib/i18n.ts` for seamless `EN | हिं` interface chrome switching.

## Phase F2: All 9 Editorial Landing Page & Workspace Sections (`frontend/src/components/`)
- [x] **Section 1 (`AnnouncementBar.tsx`):** Dismissible Charcoal (`#000000`) status strip.
- [x] **Section 2 (`TopNav.tsx`):** Sticky Bone (`#f5f4f0`) nav with `NyayaSetu` serif wordmark, section links, `EN | हिं` toggle, `Emergency 112` pill, and Ink `Start Searching` button.
- [x] **Section 3 (`HeroSearchConsole.tsx`):** Split editorial hero (`Newsreader` 300 headline + Meadow pill + Olive underline + CTAs) paired with the Paper **Live Legal Router** card (`10–1,000` char counter, `Auto/EN/HI/MR`, `State` selector with `MH` note, 6 clickable example pills from `/api/v1/meta`).
- [x] **Section 4 (`ResultsWorkspace.tsx`, `LegalCardItem.tsx`):** `112`/`1930` safety alerts, legacy-law translations, zero-AI clarification chips, top 3 Legal Cards (`Strong match` Chartreuse badge, `matched_situation`, Buttercream Old-Law Guard, verified passage & link, limits), Layer-2 `statute_references` / `statute_only` view, `no_match` (`15100`) screen, and `retrieval_mode` badge.
- [x] **Section 4b (`ActionSheetModal.tsx`):** Interactive Evidence Checklist, Next Steps, Authority/Helpline, **Deadline Check** tab, **Draft Notice** tab + Copy, **`Print Action Sheet`**, **`Share on WhatsApp`** (`card`+`lang`+`chip` only), and **Helpful `Yes`/`No`** feedback.
- [x] **Section 5 (`DomainsGrid.tsx`):** 3×3 Lattice pastel specimen domain grid (`Mint`, `Lime`, `Lavender`, `Buttercream`, `Blush`, `Meadow`) with inline Domain Card Explorer (`GET /api/v1/cards`).
- [x] **Section 6 (`EditorialProcessBand.tsx`):** Maze Chartreuse dot-matrix globe/India motif + Sand `#eae6e1` 3-tab segment control (`Match Meaning` / `Verify & Guard` / `Act & Print`).
- [x] **Section 7 (`CrosswalkExplorer.tsx`):** Live Legacy-to-New Law Crosswalk lookup (`GET /api/v1/crosswalk?q=...`).
- [x] **Section 8 (`BenchmarksBand.tsx`):** Lavender editorial band containing Measured Evaluation Table, Mandatory AI Model Call Disclosure, and Privacy-by-Design checklist.
- [x] **Section 9 (`Footer.tsx`):** Bone footer with clickable National Helplines (`112`, `181`, `1098`, `1930`, `1915`, `15100`, `14567`), legal-info disclaimer, and dataset credits.

## Phase F3: Build, Typecheck & Live Browser Verification
- [x] Wire `frontend/src/app/page.tsx` including deep-link hydration (`/?card=<id>&lang=<lang>&chip=<chip>`).
- [x] Run `npm run typecheck` and `npm run build` in `frontend/` — confirm zero TypeScript/build errors.
- [x] Start FastAPI (`uvicorn app.main:app --port 8000`) + Next.js (`next start -p 3000`) and visually inspect in Chrome (desktop `1280px` + mobile `360px` viewport):
  - [x] Verify Maze + Lattice editorial visual hierarchy, typography, and zero horizontal overflow at `360px`.
  - [x] Test live Hindi query, clarification chip, Action Sheet + Deadline Check + Notice Draft, Crosswalk filter, and Out-of-Scope refusal (`15100`).
- [x] Update `README.md` with two-command local run instructions (`FastAPI :8000` + `Next.js :3000`).
