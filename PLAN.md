# NyayaSetu Backend Implementation Plan (`FastAPI` + Param 2 Embedding)

**Scope:** Backend only (FastAPI, Python 3.11+).  
**Event:** BharatGen Embeddathon 2026 (Submission closes **17 December 2026, 6:00 PM IST**; API access ends at 6:00 PM IST).  
**Core Constraint:** **Param 2 Embedding (`param2-embedding`) is the ONLY AI model allowed in the product.** Zero LLMs, zero external translation/language-detection ML models, zero re-rankers (`/rerank` and `/score` endpoints are strictly banned).

---

## 1. Architectural Shift & Core Principles

The initial PRD proposed a Next.js monolith; this plan establishes a **clean, decoupled FastAPI backend** designed to serve any web/mobile client (or Swagger/cURL demos) over versioned JSON REST endpoints.

### Non-Negotiable Guardrails
1. **Single AI Model Policy:** Every AI call hits `POST https://api-3cf4b59f.bharatgen.com/v1/embeddings` with `"model": "param2-embedding"`. All safety checks, script detection, state filtering, clarification rules, deadline math, and notice drafts are **100% deterministic Python rules/templates**.
2. **Privacy by Design (USP #11, F10):** User problem text is **never persisted** to disk, database, analytics, or application logs. Request logging middleware must redact/omit `text` fields; feedback stores only `card_id`, `helpful`, and `timestamp`.
3. **Zero Unverified Legal Content (F7):** Startup validation (Pydantic v2) fails fast if any Legal Card is missing `source.act`, `source.section`, `source.passage`, `source.url`, or `status.checked_on`.
4. **Demo Survival After 6:00 PM IST:** Pre-computed embeddings for curated example queries + deterministic lexical keyword fallback when the BharatGen API is unreachable or returns auth/timeout errors—explicitly tagged in the response metadata so judges are never misled.
5. **Secrets Hygiene:** Keep `BHARATGEN_API_KEY` strictly in `.env` (gitignored). Never hardcode or commit API keys in code, tests, or documentation.

---

## 2. Proposed Repository Layout

```text
NyayaSetu/
├── .env                          # Local secrets (gitignored): BHARATGEN_API_KEY
├── .env.example                  # Template env vars (no real key)
├── .gitignore
├── pyproject.toml                # Dependencies & pytest/ruff config
├── README.md                     # Model-call disclosure, setup, eval summary
├── PLAN.md
├── CHECKLIST.md
│
├── app/
│   ├── __init__.py
│   ├── main.py                   # FastAPI app, lifespan (loads corpus + vectors), CORS, privacy logging
│   ├── config.py                 # pydantic-settings configuration & thresholds (T, M, weights)
│   │
│   ├── models/                   # Pydantic v2 schemas (strict validation)
│   │   ├── __init__.py
│   │   ├── card.py               # LegalCard, CardSource, CardStatus, ClarificationChip, ClarifyRule
│   │   ├── search.py             # SearchRequest, SearchResponse, MatchResult, SafetyAlert, ClarifyRequest
│   │   ├── action_sheet.py       # ActionSheetResponse, DeadlineCheckRequest/Response, NoticeDraftRequest/Response
│   │   └── feedback.py           # FeedbackRequest, FeedbackResponse
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── embedder.py           # Async httpx client for Param 2 API + retry + saved-example lookup
│   │   ├── vector_store.py       # In-memory numpy float32 matrices (situation index + passage index)
│   │   ├── retrieval.py          # Scoring (0.7*sit + 0.3*pas), state filter, threshold T, margin M, fallback
│   │   ├── rules.py              # Safety keyword gate (112), Unicode script detection, clarification rules
│   │   ├── action_sheet.py       # Deadline arithmetic, fixed notice template renderer, printable sheet builder
│   │   ├── corpus_loader.py      # Loads & validates data/cards.json + data/vectors.npz + metadata
│   │   └── feedback_store.py     # Append-only anonymous JSONL/SQLite counter (card_id + bool only)
│   │
│   └── api/
│       ├── __init__.py
│       ├── deps.py               # FastAPI dependency injection for loaded app state
│       └── routes/
│           ├── __init__.py
│           ├── health.py         # GET /health, GET /api/v1/meta (topics, states, example queries)
│           ├── search.py         # POST /api/v1/search, POST /api/v1/clarify
│           ├── cards.py          # GET /api/v1/cards, GET /api/v1/cards/{card_id}
│           ├── action_sheet.py   # POST /api/v1/action-sheet, POST /api/v1/deadline-check, POST /api/v1/notice-draft
│           └── feedback.py       # POST /api/v1/feedback
│
├── data/
│   ├── cards.json                # 18–24 reviewed Legal Cards (Wages, Consumer, Rent-MH)
│   ├── clarify_rules.json        # Deterministic chip definitions & card re-ranking/step adjustments
│   ├── safety_keywords.json      # Curated EN/HI/Hinglish crisis/violence triggers -> 112/181/1098
│   ├── example_queries.json      # 6–8 curated home screen demo queries
│   ├── vectors.npz               # Precomputed float32 matrices (situations, passages, saved examples)
│   ├── vector_meta.json          # Index mapping rows -> (card_id, lang, text) + model/dim metadata
│   └── eval_queries.json         # >= 60 held-out test queries (EN, HI/Hinglish, out-of-scope)
│
├── scripts/
│   ├── probe_api.py              # Step 1 smoke test: verify Param 2 payload, dim, batching, latency
│   ├── validate_corpus.py        # Schema + official URL + duplicate situation/eval leak checker
│   ├── build_vectors.py          # Offline embedder: generates vectors.npz & vector_meta.json
│   └── evaluate.py               # Keyword baseline vs Param 2 metrics + T/M grid search + failure report
│
└── tests/
    ├── conftest.py               # Mock Param 2 client & synthetic test vectors (no live API needed in CI)
    ├── test_rules.py             # Safety gate, Unicode script detection, state filtering, deadline math
    ├── test_retrieval.py         # Weighted scoring, abstention threshold T, margin M, clarification rules
    ├── test_api.py               # End-to-end FastAPI TestClient contracts, validation errors, privacy checks
    └── test_corpus.py            # Validates real data/cards.json & verifies zero overlap with eval_queries.json
```

---

## 3. Tech Stack & Dependencies

Keep dependencies minimal, fast to install, and battle-tested:
- **Framework:** `fastapi>=0.115`, `uvicorn[standard]>=0.32`
- **Validation & Settings:** `pydantic>=2.9`, `pydantic-settings>=2.6`
- **HTTP Client (Param 2 API):** `httpx>=0.27` (async connection pooling via `lifespan` for low-latency calls)
- **Vector Math & Eval:** `numpy>=2.0` (float32 normalized dot product; optional `scikit-learn` or pure-NumPy TF-IDF for the keyword baseline)
- **Testing & Quality:** `pytest>=8.3`, `pytest-asyncio`, `respx` (or `unittest.mock` for mocking `httpx`), `ruff`

---

## 4. Phase-by-Phase Technical Design

### Phase 0: Environment & Param 2 API Probe (First 20 Minutes)
Before writing retrieval code, verify the exact live API contract using `scripts/probe_api.py`:
- **Endpoint:** `POST https://api-3cf4b59f.bharatgen.com/v1/embeddings`
- **Payload:** `{"model": "param2-embedding", "input": ...}`
- **Checks to verify empirically:**
  1. Single string vs array of strings (`input: list[str]`) support and max batch size.
  2. Returned embedding dimension (`2048` expected per PRD) and whether vectors returned are already L2-normalized (`||v||_2 == 1.0`).
  3. Whether slicing to `1024` dimensions + L2 re-normalization preserves cosine ranking quality (Matryoshka Representation Learning check) vs keeping `2048` (note: for ~300 vectors, `300 x 2048` float32 is only **~2.4 MB**, so keeping full `2048` in memory is trivial unless disk/speed favors `1024`—benchmark both in `evaluate.py`).
  4. Whether the query instruction prefix (`"Retrieve text based on user query.\n"` or `"Retrieve text based on user query. "`) improves retrieval on Hindi/Hinglish/English pairs, and average round-trip latency (target total request time `< 3s`).

### Phase 1: Data Contracts & Legal Corpus (`app/models/`, `data/cards.json`)
Target **54 reviewed Legal Cards (Tier 2: Pan-India Citizen Pack)** — 6 cards per domain across 9 everyday domains:
1. **Wages (`IN` - Pan-India):** Code on Wages, 2019 (in force 21 Nov 2025; replaces Payment of Wages Act, 1936, Minimum Wages Act, 1948, Payment of Bonus Act, 1965, Equal Remuneration Act, 1976).
   - Unpaid / delayed monthly salary (Sec 17(1))
   - Final dues after resignation / removal / termination within **2 working days** (Sec 17(2))
   - Illegal / unauthorized deductions (Sec 18)
   - Minimum wage shortfall / overtime unpaid (Sec 5/14)
   - Limitation period (**3 years**, Sec 45(6)) + where to file (Labour Commissioner / Samadhan portal)
   - Central vs state rules variance & contractor liability.
2. **Consumer (`IN` - Pan-India):** Consumer Protection Act, 2019 (replaces Consumer Protection Act, 1986).
   - Paid online, product/service not delivered
   - Defective goods / refusal to repair or replace
   - Refund / cancellation refused (e-commerce / coaching / travel)
   - Deficiency in service / hidden charges
   - How to file (NCH **1915** / **e-Jagriti** portal; District Commission jurisdiction)
   - Limitation period (**2 years**, Sec 69).
3. **Cyber & UPI Fraud (`IN` - Pan-India):** Information Technology Act, 2000 & RBI Limited Liability Circular.
   - Unauthorized UPI/bank debit (3-day zero-liability reporting, helpline **1930**)
   - Online phishing / fake KYC / OTP scam (IT Act Sec 66C/66D)
   - Fake social media impersonation / cyberbullying
   - Non-consensual intimate image sharing (IT Act Sec 66E/67)
   - `cybercrime.gov.in` & bank freeze escalation.
4. **Police & FIR Rights (`IN` - Pan-India):** Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 (replaces CrPC, 1973; effective 1 July 2024).
   - Right to file FIR / Zero FIR / e-FIR (BNSS Sec 173)
   - Police refusal to file FIR -> SP & Magistrate remedy (BNSS Sec 173(4)/175(3))
   - Notice of appearance before arrest (BNSS Sec 35(3))
   - Rights upon arrest, arrest memo & informing family (BNSS Sec 36/47/48)
   - 24-hour Magistrate production right (BNSS Sec 58).
5. **Criminal Offences & Safety (`IN` - Pan-India):** Bharatiya Nyaya Sanhita (BNS), 2023 (replaces IPC, 1860; effective 1 July 2024).
   - Criminal intimidation & threats (BNS Sec 351)
   - Cheating & property fraud (BNS Sec 318)
   - Criminal breach of trust (BNS Sec 316)
   - Theft & snatching (BNS Sec 303/304)
   - Stalking & workplace/street sexual harassment (BNS Sec 78/79).
6. **Cheque Bounce & Money Recovery (`IN` - Pan-India):** Negotiable Instruments Act, 1881 & Indian Contract Act, 1872.
   - Dishonoured cheque statutory notice within 30 days (NI Act Sec 138)
   - 15-day payment cure window & 1-month court filing limit (Sec 142)
   - Written loan / IOU / WhatsApp acknowledgment recovery basics.
7. **RTI & Public Services (`IN` - Pan-India):** Right to Information Act, 2005.
   - Filing an RTI & Rs 10 fee / BPL exemption (Sec 6 & Sec 7(5))
   - 30-day PIO reply deadline & 48-hour life/liberty rule (Sec 7(1))
   - First Appeal within 30 days (Sec 19(1)) & Second Appeal to CIC/SIC within 90 days (Sec 19(3)).
8. **Family, Women & Senior Maintenance (`IN` - Pan-India):** PWDVA 2005, BNSS 2023 Sec 144 (replaces CrPC Sec 125), MWPSC Act 2007, BNS Sec 85.
   - Domestic violence protection & residence rights (PWDVA Sec 12/18/19, helpline **181**)
   - Maintenance for spouse, children & dependent parents (BNSS Sec 144)
   - Senior citizen maintenance & welfare tribunal (MWPSC Act 2007)
   - Cruelty by husband or relatives (BNS Sec 85, replacing IPC 498A).
9. **Rent & Housing (`MH` - Maharashtra Only + `IN` General):** Maharashtra Rent Control Act, 1999 (+ explicit Leave & Licence vs Tenancy distinction) & general `IN` contract deposit notice.
   - Security deposit not returned after vacating (`MH` + general `IN` notice card)
   - Forced eviction / lock-out without due process (`MH`)
   - Essential supply (water/electricity) cut off by landlord (`MH`, Sec 29)
   - No written / registered agreement & Leave & Licence Sec 24 distinction (`MH`).

**Strict `LegalCard` Schema:**
```json
{
  "id": "wage-final-dues",
  "category": "wages",
  "jurisdiction": "IN",
  "title": {"en": "Final Dues After Leaving or Removal", "hi": "नौकरी छोड़ने या हटाए जाने के बाद बकाया वेतन"},
  "situations": {
    "en": ["I resigned and my company has not paid my last salary", "... (8-12 varied phrases)"],
    "hi": ["मैंने इस्तीफा दे दिया लेकिन कंपनी ने पूरा पैसा नहीं दिया", "job chhodne ke baad fnf nahi mila", "... (8-12 incl. Hinglish & typos)"]
  },
  "source": {
    "act": "Code on Wages, 2019",
    "section": "Section 17(2)",
    "passage": "<exact verified statutory passage>",
    "url": "https://legislative.gov.in/..."
  },
  "plain": {
    "en": "...",
    "hi": "..."
  },
  "limits": {
    "en": "This provides general legal information, not legal advice. Does not determine employment classification or exact payout calculation.",
    "hi": "..."
  },
  "status": {
    "is_replaced_law_alert": true,
    "replaces": "Payment of Wages Act, 1936",
    "effective_from": "2025-11-21",
    "checked_on": "2026-12-17",
    "reviewed_by": "<team member>",
    "note": {"en": "Replaced four older wage laws; state rules may vary.", "hi": "..."}
  },
  "evidence": {
    "en": ["Offer / appointment letter", "Last 3 payslips", "Bank statements", "Resignation / termination email or WhatsApp message"],
    "hi": ["..."]
  },
  "steps": {
    "en": ["Send a written demand with dates and exact amount", "..."],
    "hi": ["..."]
  },
  "where_to_go": {
    "en": {"authority": "Assistant Labour Commissioner / Samadhan Portal", "helpline": "15100 (NALSA Legal Aid)", "url": "https://samadhan.labour.gov.in/"},
    "hi": {"..."}
  },
  "time_limit_years": 3,
  "clarify_chips": ["still_employed", "left_or_removed"],
  "notice_template": {
    "en": "Subject: Demand for unpaid final dues under Section 17(2), Code on Wages, 2019\n\nDear [Employer Name],\n...",
    "hi": "..."
  }
}
```

### Phase 2: Deterministic Rules Engine (`app/services/rules.py`)
1. **Input Validation (F1):**
   - Strip leading/trailing whitespace; enforce `10 <= len(text) <= 1000`.
   - Return structured HTTP 422 with user-friendly bilingual error codes (`QUERY_TOO_SHORT`, `QUERY_TOO_LONG`).
2. **Script Detection (F2):**
   - Scan characters for Devanagari Unicode range (`\u0900`–`\u097F`) vs ASCII Latin letters.
   - If `lang` is `"en"`, `"hi"`, or `"mr"` explicitly -> honor user override (critical because Hindi and Marathi share Devanagari).
   - If `lang == "auto"`: return `"hi"` when Devanagari ratio >= 20%, else `"en"`.
3. **Safety Check (Journey Step 2):**
   - Run normalized lowercase text + Devanagari keyword matching against `data/safety_keywords.json` (e.g., physical assault, domestic violence, threats to life, suicide/self-harm, locked inside, immediate danger, मारपीट, जान से मारने की धमकी, आत्महत्या).
   - Returns `safety_alert: {triggered: true, emergency_numbers: ["112", "181", "1098"], message: ...}`.
   - Design choice: return `safety_alert` prominently at the top of the response (`status: "safety_priority"` or alongside results if non-blocking) so emergency help `112` is impossible to miss.
4. **State / Jurisdiction Filter (F4):**
   - Supported states list (e.g., `"ALL"`, `"MH"`, `"DL"`, `"KA"`, `"UP"`, etc.).
   - Card is eligible iff `card.jurisdiction == "IN"` OR `card.jurisdiction == request.state`.
   - Therefore, a `"MH"` (Maharashtra) rent card **never** appears when `state` is `"DL"`, `"KA"`, `"ALL"` (unless user selects `"MH"`). Add a dedicated unit test asserting this invariant!

### Phase 3: Offline Indexer & Param 2 Client (`scripts/build_vectors.py`, `app/services/embedder.py`)
1. **`Param2Embedder` (`app/services/embedder.py`):**
   - Uses a shared `httpx.AsyncClient` with strict timeout (e.g. `connect=3.0s, read=6.0s`) and max 1 transient retry on 5xx/timeout.
   - Prepends query instruction ONLY for runtime/eval queries (`"Retrieve text based on user query. "` — exact format validated in Phase 0), NEVER for document indexing.
   - Slices to configured `EMBEDDING_DIM` (if `< model_dim`) and L2-normalizes (`v / max(||v||_2, 1e-12)`).
   - Never logs the input query string! Only logs latency_ms, HTTP status, and vector dim.
2. **Offline Index Builder (`scripts/build_vectors.py`):**
   - Validates `cards.json` first.
   - Collects all situation texts (tagged with `card_id`, `lang`, `idx`) and all passage texts (`act + section + passage`, tagged with `card_id`).
   - Also embeds curated `example_queries.json` (with query instruction!) and stores them in `vectors.npz` for post-6 PM demo survival.
   - Batches calls cleanly, normalizes float32 vectors, writes `data/vectors.npz` and `data/vector_meta.json`.

### Phase 4: Retrieval, Scoring, Abstention & Clarification (`app/services/vector_store.py`, `app/services/retrieval.py`)
1. **In-Memory Vector Store:**
   - Loaded once during FastAPI `lifespan`.
   - Holds `sit_matrix: np.ndarray` `(N_sit, D)` float32 (L2-normalized) and `pas_matrix: np.ndarray` `(N_pas, D)` float32 (L2-normalized), plus index masks per `jurisdiction`.
2. **Scoring Formula (Section 6 of PRD):**
   - Filter valid indices by state (`jurisdiction in ("IN", request.state)`).
   - Compute `sit_sims = sit_matrix[valid_sit_idx] @ q_vec` and `pas_sims = pas_matrix[valid_pas_idx] @ q_vec`.
   - For each eligible `card_id`:
     - `best_sit_sim = max(sit_sims for card)`, keeping `best_situation_text` (in user's preferred script if tied/close, or exact top match — USP #4 "Why this matched").
     - `best_pas_sim = max(pas_sims for card)`.
     - `card_score = w_sit * best_sit_sim + w_pas * best_pas_sim` (default `0.7` and `0.3`, tuned in Phase 6).
   - Sort descending; take top 3.
3. **Abstention & Confidence Labelling (USP #3, F6):**
   - If `top_1_score < T`: return `status = "no_match"`, `results = []`, `covered_topics = [...]`, `legal_aid = {"helpline": "15100", "name": "NALSA Free Legal Aid"}`.
   - Else label each returned card (up to 3, filtering out tail results far below `T` or keeping only scores `>= T_min`):
     - `"strength": "strong"` if `score >= T_strong` else `"possible"`. (No raw percentages exposed as primary UI labels).
4. **Clarification Chips (USP #7, F8):**
   - Trigger clarification when `(top_1_score - top_2_score) < M` OR top card defines disambiguation chips (e.g., wage unpaid vs final dues: `"Still employed"` vs `"Left or removed"`).
   - `POST /api/v1/clarify` takes `{candidate_card_ids, selected_chip_id, lang}` (no query text required!) and deterministically adjusts card ordering, adds tailored sub-steps, or warns about applicability (e.g., Leave & Licence vs Rent Control Act).
5. **Fallback Mode (After 6 PM / API Outage):**
   - Step 1: Check if normalized query matches an entry in `example_queries.json` -> use saved embedding vector, set `retrieval_mode = "saved_example"`.
   - Step 2: Try live Param 2 API -> `retrieval_mode = "param2_live"`.
   - Step 3: On timeout/HTTP error/missing key -> run deterministic token + fuzzy/char-ngram Jaccard/BM25 keyword matcher over `situations` + `plain` + `source.passage`, set `retrieval_mode = "keyword_fallback"` with a clear disclaimer flag.

### Phase 5: Action Sheet, Deadline Arithmetic, Notice Draft & Feedback (`app/services/action_sheet.py`, `app/routes/`)
1. **Action Sheet (`POST /api/v1/action-sheet` or `GET /api/v1/cards/{card_id}/action-sheet`):**
   - Returns full verified card details, evidence checklist, ordered next steps, authority/helpline, old-law guard banner, limits disclaimer, shareable path (`/card/{card_id}?lang={lang}&chip={chip_id}`), and optional computed deadline + filled notice draft.
2. **Deadline Check (USP #8):**
   - Input: `{card_id, incident_date: date}` (e.g., resignation date or purchase failure date).
   - Computes `deadline_date` (handling leap years cleanly, plus special note for Sec 17(2) 2-working-day employer payment rule vs 3-year claim limitation), `days_remaining`, `status` (`"within_limit" | "urgent_under_90_days" | "expired"`), and disclaimer that exact limitation may depend on facts/condonation of delay.
3. **Draft Notice Generator (USP #9):**
   - Pure template substitution (`str.format_map` with safe escaping/defaults) for blanks like `[Employer/Seller/Landlord Name]`, `[Date]`, `[Amount INR]`, `[Reference/Order ID]`. Zero AI generation.
4. **Anonymous Feedback (F10):**
   - `POST /api/v1/feedback` accepts ONLY `{card_id: str, helpful: bool, lang?: str}`. Extra fields are forbidden (`model_config = ConfigDict(extra="forbid")`) so query text cannot accidentally be accepted or stored.

### Phase 6: Evaluation Harness & Threshold Calibration (`scripts/evaluate.py`)
Build `data/eval_queries.json` with **>= 60 queries** strictly disjoint from `cards.json` situations:
- ~25 English queries (including varied phrasing and boundary cases like "salary paid 10 days late" vs "salary not paid at all")
- ~25 Hindi & Hinglish queries (Devanagari + Romanized Hinglish + realistic spelling errors)
- ~10 Out-of-scope queries (criminal law/murder, divorce/custody, income tax filing, US/UK law, cricket/weather) + state-boundary queries (rent deposit in Delhi when Rent is MH-only!).

**Metrics Computed Automatically (Section 9 Table):**
1. Rank-1 Accuracy (in-scope queries)
2. Top-3 Recall (in-scope queries)
3. Mean Reciprocal Rank (MRR)
4. Cross-lingual Consistency (% of paired EN/HI queries returning the same top-1 `card_id`)
5. Out-of-Scope Refusal Rate (% of OOS queries returning `status == "no_match"`)
6. Verified Official Link Coverage (% of cards with valid official URL + `checked_on`)

**Outputs of `scripts/evaluate.py`:**
- Side-by-side Markdown/JSON table: **Keyword Baseline (TF-IDF/BM25)** vs **Param 2 Embedding**.
- Grid-search calibration report recommending `T` (abstention threshold), `T_strong`, `M` (clarification margin), and `(w_sit, w_pas)`.
- **Top Failure Diagnostics:** Prints the worst 3–5 misranked/false-accept/false-refusal cases with their scores and matched situations so we can fix corpus gaps or document honest failure analysis in `README.md`.

---

## 5. API Endpoint Summary

| Method | Path | Purpose | Model Call? |
| --- | --- | --- | --- |
| `GET` | `/health` | Liveness, corpus count, vector matrix shape, API key configured bool | No |
| `GET` | `/api/v1/meta` | Supported languages, states, covered topics, 6 example queries | No |
| `POST` | `/api/v1/search` | Validate -> safety check -> state filter -> Param 2 embed (or saved/fallback) -> rank/abstain/chips | **1 call** (`param2-embedding`) |
| `POST` | `/api/v1/clarify` | Apply selected clarification chip rules to candidate cards | No |
| `GET` | `/api/v1/cards` | List all cards (filtered by optional `category`, `state`) | No |
| `GET` | `/api/v1/cards/{card_id}` | Fetch single verified Legal Card | No |
| `POST` | `/api/v1/action-sheet` | Build printable action sheet + optional deadline check & notice draft | No |
| `POST` | `/api/v1/deadline-check` | Standalone deadline calculator (`card_id` + `incident_date`) | No |
| `POST` | `/api/v1/notice-draft` | Fill fixed template blanks for formal notice | No |
| `POST` | `/api/v1/feedback` | Store `{card_id, helpful}` anonymously (forbids query text) | No |

---

## 6. Privacy & Security Verification Plan

1. **No Query Logging Middleware:** Configure Uvicorn/FastAPI loggers so request bodies are never logged; add a unit test asserting that calling `POST /api/v1/search` with a sentinel string leaves zero occurrences of that string in captured logs or feedback/data files.
2. **Strict Pydantic `extra="forbid"`** on `/feedback` and `/clarify` so unexpected `text` payloads fail validation rather than slipping into logs/storage.
3. **CORS & Headers:** Configurable `ALLOWED_ORIGINS` in `.env` (permissive for local hackathon dev, locked down for prod).
4. **Rate/Size Bounds:** Request text capped at 1,000 chars; body size guard; bounded `httpx` timeouts so a slow upstream never hangs worker threads.

---

## 7. Hackathon Execution Schedule (17 Dec 2026 -> 6:00 PM IST Cutoff)

| Target Time (IST) | Milestone | "If Behind" Fallback |
| --- | --- | --- |
| **01:30 AM** | Phase 0 & Project Scaffold: probe Param 2 API, setup FastAPI skeleton, config, Pydantic models | Keep single-file config + 2048 dim as-is |
| **04:00 AM** | Phase 1 Corpus v1: 12–18 reviewed cards (Wages + Consumer + Rent MH) + official URLs + `validate_corpus.py` passing | Start with 12 cards (Wages + Consumer), add Rent later |
| **07:00 AM** | Phase 2–3: Rules engine (safety 112, script detection, state filter) + Param 2 embedder + `build_vectors.py` | Skip Hinglish variants in first pass; add before eval |
| **10:00 AM** | Phase 4–5: Full `/search`, `/clarify`, `/action-sheet`, `/deadline-check`, `/notice-draft`, `/feedback` + saved-example & keyword fallback | Defer `/notice-draft` and `/deadline-check` (P1) |
| **01:00 PM** | Phase 6 Eval: Write 60+ disjoint `eval_queries.json`, run `evaluate.py`, tune `T`, `M`, weights, fix corpus blind spots | Run 30+ queries & report exact count honestly |
| **03:30 PM** | Full test suite (`pytest`), freeze `example_vectors` & `vectors.npz`, finalize `README.md` with model-call list & eval table | — |
| **05:00 PM** | Final smoke tests against live API + offline fallback simulation + submit (1 hr buffer before 6:00 PM API shutoff) | Do not wait past 5:30 PM |

---

## 8. Phase 8: Indian Law PDFs & Two-Layer Statutory Index Plan

To scale NyayaSetu from curated scenarios to **real Indian Bare Act PDFs**—within the **no-LLM rule** and **6:00 PM IST cutoff**—we extend the existing 54 Action Cards into a **Two-Layer Hybrid Retrieval Architecture** (still **1 single Param 2 call** per search):

```mermaid
flowchart LR
  Q[User Query] --> R[Rules: 10-1000 chars, Safety 112/1930, State Filter, Old-Law Regex]
  R --> E[1x Param 2 Query Embedding]
  E --> L1[Layer 1: 54 Actionable Legal Cards]
  E --> L2[Layer 2: Bare-Act PDF Sections Index]
  L1 --> M[Merge & Gate: Action Card >= T OR Statute-Only >= T_stat OR Abstain 15100]
  L2 --> M
```

### 8.1 Resumable & Concurrent Vector Indexing (Fix for `build_vectors.py`)
- **Problem observed:** Sequential `batch=8` timed out / lost progress at batch `70/108` during a DNS blip.
- **Upgrade:**
  1. Add **per-batch checkpointing** (`data/vectors_ckpt.npz`) so interrupted runs resume from the last completed batch without re-paying API time/cost.
  2. Use bounded async concurrency (`asyncio.Semaphore(3)`) + exponential backoff retries (up to 3 attempts on `ReadTimeout`/`ConnectError`/5xx).
  3. Keep `Layer 1` (`vectors.npz`) and `Layer 2` (`statute_vectors.npz`) as separate archives so Action Cards never break if Bare Act PDFs are updated incrementally.

### 8.2 PDF Ingestion & Legal-Aware Section Chunking (`scripts/ingest_pdf.py`)
- **Input:** Official Bare Act PDFs downloaded from `indiacode.nic.in` / `legislative.gov.in` placed in `data/pdfs/`, described by `data/pdf_manifest.json` (`act_name`, `year`, `jurisdiction`, `replaces`, `effective_from`, `official_url`).
- **Library:** `pymupdf` (`fitz`) or `pypdf` (deterministic text extraction, zero AI).
- **Legal Chunking Pipeline:**
  1. Extract text per page; strip repeating headers/footers, page numbers, and the opening *Arrangement of Sections* (Table of Contents) so TOC titles do not pollute similarity.
  2. Split at statutory section boundaries (`^\s*(\d+[A-Z]?)\.\s+`) rather than blind fixed character windows.
  3. If a long section exceeds ~1,400 characters, split on sub-sections `(1)`, `(2)` while prepending `"Act Name (Year) | Section N — Heading:"` to every chunk so each vector remains self-contained.
  4. Output `data/statute_chunks.json` validated via Pydantic (`chunk_id`, `act`, `section`, `heading`, `jurisdiction`, `text`, `official_url`, `replaces`).
  5. Embed incrementally in batches of 8 with checkpointing into `data/statute_vectors.npz` + `data/statute_meta.json`.

### 8.3 Target Bare Act PDFs (Before 5:00 PM IST vs Post-Hackathon)
- **Hackathon Core Set (~10 Official Central/MH Acts, ~1,300–1,450 sections total -> ~9–12 min with `Semaphore(3)`):**
  1. *Bharatiya Nyaya Sanhita (BNS), 2023* (replaces IPC 1860)
  2. *Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023* (replaces CrPC 1973)
  3. *Bharatiya Sakshya Adhiniyam (BSA), 2023* (replaces Evidence Act 1872)
  4. *Code on Wages, 2019* (replaces Payment of Wages / Minimum Wages / Bonus / Equal Remuneration Acts)
  5. *Consumer Protection Act, 2019*
  6. *Information Technology Act, 2000*
  7. *Right to Information Act, 2005*
  8. *Negotiable Instruments Act, 1881* (Chapter XVII)
  9. *Protection of Women from Domestic Violence Act, 2005* & *POSH Act, 2013*
  10. *Maharashtra Rent Control Act, 1999* (`jurisdiction: "MH"`)
- **Post-Hackathon Scale:** Drop any additional IndiaCode PDFs into `data/pdfs/` and run `scripts/ingest_pdf.py --append` (or move Layer 2 to FAISS/Qdrant once > 50,000 sections).

### 8.4 Search Response Behaviour with Two Layers
1. **`matched` / `needs_clarification` (Action Card >= `T`):** Returns top 1–3 Action Cards (plain summary, evidence, steps, deadline, notice draft) **plus** `statute_references` (top 2–3 exact matching sections from the Bare Act PDFs).
2. **`statute_only` (Action Card < `T`, Bare Act Section >= `T_statute`):** Handles long-tail legal queries outside the 54 cards (e.g., forgery, defamation, public nuisance) by returning the verified statutory section text, official PDF/Act link, old-law alert, and a prominent *"Raw statutory provision — consult NALSA 15100 for action steps"* notice.
3. **`no_match` (Both below threshold):** Abstains cleanly with covered topics and `15100`.
4. **Bonus Crosswalk Endpoint (`GET /api/v1/crosswalk?q=420`):** Deterministic IPC->BNS, CrPC->BNSS, IEA->BSA, and 1936 Wages->Code on Wages lookup table (`data/law_crosswalk.json`, zero AI).
