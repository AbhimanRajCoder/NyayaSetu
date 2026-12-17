# NyayaSetu Frontend Implementation Plan
> **Aesthetic Direction:** Editorial Legal Research Journal — fusing **Maze's** warm bone paper (`#f5f4f0`), tight editorial serif display type, hairline-bordered flat surfaces, and chartreuse highlighter (`#dbf570`) with **Lattice's** parchment warmth (`#f7f6f2`), forest-ink anchoring (`#001f1f`), and pastel specimen domain cards (`Mint`, `Lime`, `Lavender`, `Buttercream`, `Meadow`).

**Delivery Target:** Separate **Next.js (App Router + TypeScript + Tailwind CSS v4)** application in `frontend/`, communicating with our FastAPI backend (`http://127.0.0.1:8000`) via Next.js `/api/v1/*` rewrites (zero CORS issues, zero client-side API keys, clean `@media print` Action Sheet, and 360px mobile-first layout).

---

## 1. Visual Design System & Token Synthesis

### 1.1 Color Palette (Strict Restraint — Warm Paper, Near-Black Ink, Purposeful Accents)

| Role | Token | Hex | Usage Rules |
| --- | --- | --- | --- |
| **Page Canvas** | `--color-bone` | `#f5f4f0` | Global body background, sticky nav, footer. Never pure `#ffffff` for page canvas. |
| **Secondary Parchment** | `--color-parchment` | `#f7f6f2` | Subtle section contrast and print-sheet background. |
| **Elevated Card / Input** | `--color-paper` | `#ffffff` | Search workspace, Legal Cards, Action Sheet, Crosswalk table, inputs. |
| **Primary Ink & CTA** | `--color-ink` | `#1c1c1c` | Primary headings, body text, filled CTA buttons, primary borders. |
| **Forest Ink** | `--color-forest-ink` | `#001f1f` | Domain badges, table headers, quiet structural borders. |
| **Hairline / Charcoal** | `--color-charcoal` | `#000000` | Top 40px announcement bar & thinnest 1px borders. |
| **Secondary Text** | `--color-fossil` | `#706f6c` | Subheadings, annotations, metadata, timestamps. |
| **Muted / Border** | `--color-ash` / `--color-sand` | `#d2cec6` / `#eae6e1` | Hairline dividers (`1px`), active tabs, secondary button hover. |
| **Highlighter Accent** | `--color-chartreuse` | `#dbf570` | **Sparingly used:** `Strong match` badge, live-status pill, dot-matrix globe motif, highlighted match sentence. Never a primary CTA button. |
| **Link / Accent Underline** | `--color-olive` | `#4b5b0a` | Hero underline accent, verified official source link underlines. |
| **Domain Specimen Pastels** | `--color-mint`, `--color-lime`, `--color-lavender`, `--color-buttercream`, `--color-meadow`, `--color-blush` | `#e4f7f9`, `#f8fbe7`, `#e1e1fa`, `#fff3c2`, `#cdface`, `#fcf2fe` | **Contained cards only** (9 Legal Domains grid, feature cards, Old-Law Guard notice in Buttercream). |
| **Safety Alert (Functional)** | `--color-alert-bg` / `--color-alert-ink` | `#fff1f0` / `#8b1e1e` | Reserved **exclusively** for Emergency `112` / `181` / `1098` / `1930` safety banners. |

### 1.2 Typography (Bilingual Editorial Voice: English + Hindi/Marathi Devanagari)
- **Editorial Display (`--font-serif`):** `Newsreader` (Google Fonts, weights `300`, `400`, italic `400`) with tight negative tracking (`-0.045em` to `-0.055em` on hero/display, line-height `1.00–1.08`), delivering Maze's authoritative, restrained light-serif voice.
- **UI & Multilingual Body (`--font-sans`):** `DM Sans` + `Noto Sans Devanagari` (weights `400`, `500`, `600`, `system-ui` fallback) so English UI, Hinglish, and Hindi/Marathi Devanagari passages render crisp and legible down to 360px mobile screens.
- **Type Scale:**
  - `hero`: `clamp(42px, 5.4vw, 76px)` · weight `300` · line-height `1.00` · tracking `-0.05em`
  - `display`: `clamp(32px, 4vw, 52px)` · weight `300` · line-height `1.05` · tracking `-0.04em`
  - `heading`: `clamp(24px, 2.5vw, 32px)` · weight `400` · line-height `1.12` · tracking `-0.025em`
  - `heading-sm`: `20–22px` · line-height `1.2`
  - `body`: `16px` · line-height `1.5` (`17px` for hero lead & legal plain summaries)
  - `body-sm`: `14px` · line-height `1.4`
  - `caption`: `12px` · tracking `+0.03em` (and `11px` uppercase tracked `+0.08em` for Lattice-style section tags)

### 1.3 Shape, Elevation & Motion Discipline
- **Radii:** `4px` status badges (`22px` Meadow pill badges), `8px` inputs & quiet buttons, `12px` result/domain cards, `16px` hero workspace preview frame.
- **Elevation:** Flat-on-canvas discipline—`1px solid #d2cec6` hairlines and subtle `0 12px 12px -6px rgba(0, 31, 31, 0.04)` only on the hero device/workspace frame and open Action Sheet drawer. Zero heavy SaaS drop shadows.
- **Motion:** Subtle `180ms ease-out` card reveal and nav underline slide (`150ms`). No scroll-jacking, no parallax, zero decorative noise.

---

## 2. Page Architecture & Every Landing Page Section

### Section 1: Announcement Strip (Full-Bleed Charcoal `#000000`)
- Height `40px`, centered white `13–14px` copy + right `×` dismiss button:
  - *"NyayaSetu · Powered solely by BharatGen Param 2 Embedding · 54 Citizen Action Cards + 3,853 Central Statute Sections · Jump to Benchmarks →"*

### Section 2: Sticky Editorial Top Navigation (`#f5f4f0` Bone + `1px solid #d2cec6`)
- **Left:** **NyayaSetu** wordmark (`Newsreader` weight `300`, `24px`) paired with a minimal single-stroke scale/bridge SVG mark in `#1c1c1c`.
- **Center Links:**
  - `Search Law` (`#workspace`)
  - `9 Legal Domains` (`#domains`)
  - `Law Crosswalk` (`#crosswalk`)
  - `Benchmarks & Privacy` (`#benchmarks`)
- **Right Cluster:**
  - UI Language toggle (`EN | हिं`) — switches interface chrome & card display language seamlessly
  - `Emergency 112` outlined ghost pill (opens quick helpline popover/jumps to footer helplines)
  - `Start Searching` filled Ink (`#1c1c1c`) button (`8px` radius)
- Mobile (`<= 768px`): Clean hamburger toggle + sticky `Start Searching` CTA.

### Section 3: Split Editorial Hero + Live Legal Router Card (`#workspace`)
Two-column asymmetric layout (`1200px` max-width, `1.05fr` left / `1.15fr` right on desktop; stacked on 360px phone):
- **Left Column (Editorial Pitch):**
  - Lattice-style Category Pill Badge (`#cdface` Meadow fill + `1px solid #001f1f`): `Param 2 Only · Zero LLM · 100% Verified Sources →`
  - `Newsreader` 300 tight headline: *"Describe your problem. Find the exact Indian law."* (with `#4b5b0a` Olive underline on *"exact Indian law"*).
  - Fossil (`#706f6c`) sub-paragraph: *"Write in everyday English, Hindi, or Hinglish—no Act or section numbers needed. Get verified legal provisions, old-law replacement alerts, evidence checklists, limitation deadlines, and draft notices."*
  - Quiet CTA row: Filled Ink `Find Your Law →` + Outlined Ghost `Browse 9 Domains` + compact trust strip (`54 Action Cards · 3,853 Statute Sections · 98.3% Rank-1 Accuracy`).
- **Right Column (Interactive "Live Legal Router" Card — Maze Report Preview Style):**
  - Paper (`#ffffff`) card (`16px` radius, hairline border) topped with a **Chartreuse (`#dbf570`)** header band (`"LIVE PARAM 2 ROUTER"` + retrieval mode pill).
  - **Problem Input Box:** `<textarea>` (`10–1,000` chars) with live character counter (`0 / 1000`), clear validation prompt if `< 10` chars, and one-click `Clear`.
  - **Two Compact Controls Row:**
    - `Language / Script`: `Auto-detect` · `English` · `Hindi (हिन्दी)` · `Marathi (मराठी)`
    - `State / Jurisdiction`: `All India (IN)` · `Maharashtra (MH)` · `Delhi (DL)` · `Karnataka (KA)` · `Uttar Pradesh (UP)` · `Tamil Nadu (TN)` · etc. (Displays helper note when `MH` is picked: *"Includes Maharashtra Rent Control Act, 1999"*).
  - **6 Example Problem Pills** (hydrated from `GET /api/v1/meta`): clicking any chip fills the box and triggers search immediately (zero friction for judges!).
  - **Primary Action:** Full-width Ink-filled `Search Verified Law →` button with quiet loading state (`"Matching with Param 2..."`).

### Section 4: Interactive Results, Clarification & Action Sheet Workspace (`#results-panel`)
Revealed cleanly right below the hero workspace whenever a search runs (or when a domain card / URL share link `?card=...` opens):
1. **Retrieval Mode Status Strip:** Displays subtle badge indicating `param2_live`, `saved_example` (`"Saved Result"` in Chartreuse `#dbf570`), or `keyword_fallback` (`"Offline Keyword Fallback"` in Buttercream `#fff3c2`).
2. **Safety Priority Alert (`112` / `181` / `1098` / `1930`):** High-contrast top banner whenever `safety_alerts` is non-empty, with tap-to-call `tel:` links.
3. **Old-Law Citation Translation Strip:** Appears when query mentions `IPC 420`, `CrPC 125`, `498A`, `Payment of Wages Act`, etc., showing the exact 2024/2025 replacement.
4. **Clarification Chip Bar (`needs_clarification` / `clarify_options`):** Sand (`#eae6e1`) active-style chips calling `POST /api/v1/clarify` (**zero AI call**) to re-order cards and inject tailored legal steps + advisory notes.
5. **Matched Legal Cards (Top 1–3 Cards):**
   - Paper (`#ffffff`) cards, `12px` radius, `1px solid #d2cec6`.
   - Top row: `Strong match` (Chartreuse `#dbf570`) or `Possible match` (Sand `#eae6e1`) + Category badge + Jurisdiction pill (`IN` or `MH Only`).
   - **"Why this matched" Highlight:** Soft Bone/Chartreuse quote bar displaying `matched_situation` (USP #4).
   - **Old-Law Guard Banner (Buttercream `#fff3c2`):** Shown when `is_replaced_law_alert == true` (e.g., *"Replaces Payment of Wages Act, 1936 · Effective 21 Nov 2025"*).
   - Plain bilingual explanation, exact statutory passage block, `Act · Section`, `Reviewed date`, `Official Source ↗`, and `Limits` ("What this does not decide").
   - CTA: Ink-filled `Open Action Sheet & Tools →`.
6. **Layer-2 Bare-Act Statutory References (`statute_references` & `statute_only` view):**
   - Compact expandable accordion / cards showing up to 3 matching official sections from the **3,853 Central Statute Sections** index.
   - In `statute_only` mode, renders a calm Buttercream banner explaining *"Official statutory provision only — call NALSA 15100 for tailored guidance."*
7. **Honest Abstention ("Not Sure") Screen (`no_match`):**
   - Clean Paper panel: *"I could not find a reliable match"*, covered-topics pill grid, and prominent **NALSA Free Legal Aid `15100`** card.
8. **Action Sheet Drawer / Modal (`POST /api/v1/action-sheet`):**
   - **Tab 1 — Action Sheet (Printable):** Interactive Evidence Checklist, numbered Next Steps, Authority & Helpline card, Old-Law Alert, Limits, **`Print Action Sheet`** (`window.print()` with dedicated `@media print` 1–2 page layout), **`Share on WhatsApp`** (URL with `card` + `lang` + `chip` only — never query text!), and **Helpful? `Yes` / `No`** (`POST /api/v1/feedback`).
   - **Tab 2 — Deadline Check (`POST /api/v1/deadline-check`):** Date picker (`incident_date`) computing `deadline_date`, `days_remaining`, and urgency pill (`Within Limit` / `Urgent < 90 Days` / `Expired`).
   - **Tab 3 — Draft Notice (`POST /api/v1/notice-draft`):** Auto-generated inputs for every `[Placeholder]` in the card's template -> live rendered formal notice + `Copy Draft` button.

### Section 5: 9 Legal Domains Specimen Grid (`#domains`) — Lattice Pastel Cards
- Section Header: Meadow pill (`Coverage · 54 Action Cards + 26 Central Acts →`), `Newsreader` 46px heading (*"Everyday citizen disputes, structured by domain"*), Fossil subcopy.
- 3×3 Grid (`3` cols desktop, `2` cols tablet, `1` col mobile), each card assigned a quiet Lattice pastel tint (`Mint #e4f7f9`, `Lime #f8fbe7`, `Lavender #e1e1fa`, `Buttercream #fff3c2`, `Blush #fcf2fe`, `Meadow #cdface`):
  1. **Wages & Labour** (`IN` · Code on Wages, 2019 · `6` cards)
  2. **Consumer & E-Commerce** (`IN` · CPA 2019 · `6` cards)
  3. **Cyber & UPI Fraud** (`IN` · IT Act & RBI · `6` cards)
  4. **Police & FIR Rights** (`IN` · BNSS 2023 · `6` cards)
  5. **Criminal Offences** (`IN` · BNS 2023 · `6` cards)
  6. **Cheque Bounce & Money** (`IN` · NI Act 138 · `6` cards)
  7. **RTI & Public Services** (`IN` · RTI Act 2005 · `6` cards)
  8. **Family, Women & Seniors** (`IN` · PWDVA / BNSS 144 / POSH · `6` cards)
  9. **Rent & Housing** (`MH Only` · Maharashtra Rent Control Act, 1999 · `6` cards)
- **Interactive Domain Explorer Drawer:** Clicking any domain card calls `GET /api/v1/cards?category=...&state=...` and opens a clean Paper list of all cards in that domain so users can browse and open any Action Sheet directly without even typing.

### Section 6: Editorial Break — Dot-Matrix Motif & Interactive 3-Step Architecture (`#how-it-works`)
- **Maze Chartreuse Pixel-Globe Section Break:** Full-width `#dbf570` / bone editorial band featuring a subtle dot-matrix SVG India/globe silhouette behind centered `Newsreader` 46–58px headline: *"One embedding model. Zero hallucinated law."*
- **Maze Segment Tab Control (`Recruit / Research / Analyze` -> `1. Match Meaning` / `2. Verify & Guard` / `3. Act & Print`):** Large serif tab buttons with Sand (`#eae6e1`) active pill switching clean explanatory cards showing how Param 2 + deterministic rules work together.

### Section 7: Legacy-to-New Law Crosswalk Explorer (`#crosswalk`)
- Lattice Section Header (`2024–2025 Reforms →`, *"Translate IPC, CrPC & 1936 Wages sections in one lookup"*).
- Paper card (`12px` radius) with instant search input (`?q=420`, `498A`, `125`, `154`, `41A`, `Wages`) + quick filter pills calling `GET /api/v1/crosswalk`.
- Clean table showing: `Legacy Law & Section` | `Current Law & Section` | `Effective From` | `Topic` | `Action` (`Open Card →`).

### Section 8: Lavender Editorial Band — Measured Benchmarks, Model Calls & Privacy (`#benchmarks`)
- Soft Lavender (`#e1e1fa`) full-bleed band wrapping 3 crisp Paper (`#ffffff`) cards:
  1. **Evaluation Table Card:** Side-by-side Keyword Baseline vs Param 2 Embedding (`98.3%` strict Rank-1, `100%` acceptable Rank-1, `96.3%` EN/HI pair consistency, `100%` OOS refusal, `0` MH leaks).
  2. **Mandatory AI Model Transparency Card:** Exhaustive 4-item disclosure proving `param2-embedding` is the sole AI model.
  3. **Privacy-by-Design Card:** Zero query storage, `extra="forbid"` feedback, deterministic rules, and post-6 PM demo survival.

### Section 9: Editorial Footer & National Helplines Strip (`#f5f4f0` Bone + `#d2cec6` border)
- **National Helplines Bar:** Clickable `112` Emergency · `181` Women · `1098` Childline · `1930` Cyber Crime · `1915` Consumer · `15100` NALSA Free Legal Aid · `14567` Elderline.
- **Footer Links & Disclaimers:** *"NyayaSetu provides verified legal information, not legal advice."* + Dataset credits (`India Code`, `kanoonhq/open-laws CC0-1.0`, `GSMS-B Apache-2.0`) + Swagger `/docs` link.

---

## 3. Technical File Structure & Next.js + FastAPI Wiring

```text
NyayaSetu/
├── app/                          # Existing FastAPI backend (port 8000)
├── data/                         # Legal cards, vectors, statute index
└── frontend/                     # Separate Next.js App Router + TypeScript + Tailwind v4 app (port 3000)
    ├── package.json
    ├── next.config.ts            # Rewrites /api/v1/* & /health -> FASTAPI_URL (default http://127.0.0.1:8000)
    ├── tsconfig.json
    ├── postcss.config.mjs        # @tailwindcss/postcss (Tailwind v4)
    ├── .env.example              # FASTAPI_URL=http://127.0.0.1:8000
    └── src/
        ├── app/
        │   ├── layout.tsx        # next/font/google: Newsreader, DM Sans, Noto Sans Devanagari
        │   ├── globals.css       # Maze + Lattice Tailwind v4 @theme tokens + @media print rules
        │   └── page.tsx          # Editorial landing page + interactive legal workspace
        ├── lib/
        │   ├── types.ts          # TypeScript contracts matching FastAPI Pydantic schemas
        │   ├── api.ts            # Typed fetch wrappers for /api/v1/* & /health
        │   └── i18n.ts           # Bilingual EN / HI UI chrome labels
        └── components/
            ├── AnnouncementBar.tsx
            ├── TopNav.tsx
            ├── HeroSearchConsole.tsx
            ├── ResultsWorkspace.tsx
            ├── LegalCardItem.tsx
            ├── ActionSheetModal.tsx
            ├── DomainsGrid.tsx
            ├── EditorialProcessBand.tsx
            ├── CrosswalkExplorer.tsx
            ├── BenchmarksBand.tsx
            └── Footer.tsx
```

### Security & Quality Invariants in Next.js
1. **Strict React Safe Rendering:** Render all API strings (`matched_situation`, `passage`, `text`, `draft_text`) via JSX text interpolation—never `dangerouslySetInnerHTML`.
2. **Zero Client-Side Secrets or AI Calls:** Next.js proxies `/api/v1/*` to FastAPI; `BHARATGEN_API_KEY` stays strictly on FastAPI (`app/`).
3. **Share Links Without Query Text (USP #10):** Share URL encodes only `?card=<card_id>&lang=<lang>&chip=<chip_id>`.
4. **360px Mobile & Print Verification:** No horizontal overflow at `360px` width; `window.print()` prints only the open Action Sheet cleanly on 1–2 pages.
