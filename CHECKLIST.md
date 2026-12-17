# NyayaSetu Backend Checklist (`FastAPI` + Param 2 Embedding)

> **Rule Reminder:** Only `param2-embedding` may run inside the product. No LLMs, no re-rankers, no external translation/ML models, and **never commit `.env` or API keys**.

---

## Phase 0: Environment, Repo Hygiene & API Probe
- [x] Create `.gitignore` (include `.env`, `.venv/`, `__pycache__/`, `.pytest_cache/`, `data/feedback.jsonl`, `*.log`).
- [x] Create `.env.example` with `BHARATGEN_API_KEY=`, `BHARATGEN_BASE_URL=https://api-3cf4b59f.bharatgen.com/v1`, `BHARATGEN_MODEL=param2-embedding`, `EMBEDDING_DIM=1024`, `SCORE_THRESHOLD=0.45`, `CLARIFY_MARGIN=0.05`.
- [x] Populate local `.env` with the team's `BHARATGEN_API_KEY` (verify `.gitignore` ignores it via `git status`).
- [x] Set up Python 3.11+ virtual environment and `pyproject.toml` (`fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `httpx`, `numpy`, `pytest`, `pytest-asyncio`, `ruff`).
- [x] Write and run `scripts/probe_api.py` against `https://api-3cf4b59f.bharatgen.com/v1/embeddings`:
  - [x] Confirm single-string input works and inspect returned vector dimension (`2048`).
  - [x] Confirm whether vectors are pre-normalized (`||v||_2 = 1.000000`).
  - [x] Confirm batch `input: list[str]` works (`Batch-5`: `2959.9ms`, `Batch-8`: `2723.7ms`; `Batch-24` timed out at `15s` -> use batch size `8` with `60s` timeout for offline indexing).
  - [x] Test query instruction prefix (`Retrieve text based on user query. `) on English/Hindi/Hinglish/OOS sample pairs and record typical warm single-call latency (`1768.5ms`; `with_inst` boosted EN/HI wage matches and lowered OOS max similarity to `0.3195` at 2048-dim).

## Phase 1: Pydantic Schemas & Verified Legal Corpus
- [x] Implement `app/models/card.py` with strict validation:
  - [x] Require `source.act`, `source.section`, `source.passage`, `source.url` (valid HTTP/HTTPS URL), and `status.checked_on` (ISO date) on every card (F7).
  - [x] Require bilingual fields (`en`, `hi`) for `title`, `plain`, `limits`, `evidence`, `steps`, `where_to_go`.
  - [x] Require `jurisdiction` (`"IN"` or valid state code like `"MH"`).
- [x] Author and fact-check **50–60 cards (Tier 2 Pan-India Citizen Pack)** in `data/cards.json` (6 cards per domain across 9 domains):
  - [x] **Wages (`IN`, 6 cards):** delayed salary, final dues on resignation/removal (Sec 17(2) — 2 working days), unauthorized deductions (Sec 18), minimum wage/overtime, limitation (Sec 45(6) — 3 years), claim authority/Samadhan; include `status.replaces: "Payment of Wages Act, 1936"` & `effective_from: "2025-11-21"`.
  - [x] **Consumer (`IN`, 6 cards):** paid not delivered, defective goods, refund refused, service deficiency/unfair trade practice, how to file (NCH 1915 / e-Jagriti), limitation (Sec 69 — 2 years); `status.replaces: "Consumer Protection Act, 1986"`.
  - [x] **Cyber & UPI Fraud (`IN`, 6 cards):** unauthorized UPI/bank debit (RBI Zero Liability 3-day reporting), online/OTP/phishing scam (IT Act Sec 66C/66D), cyber harassment/impersonation, non-consensual intimate images (IT Act Sec 66E/67), 1930 / `cybercrime.gov.in` reporting.
  - [x] **Police & FIR Rights (`IN`, 6 cards):** Zero FIR & e-FIR right (BNSS Sec 173), refusal to register FIR -> SP/Magistrate (BNSS Sec 173(4)/175(3)), arrest rights & memo (BNSS Sec 35/47/48), bail/production within 24 hrs (BNSS Sec 58), police notice to appear (BNSS Sec 35(3)); `status.replaces: "CrPC, 1973"`.
  - [x] **Criminal Offences & Safety (`IN`, 6 cards):** criminal intimidation/threats (BNS Sec 351), cheating/fraud (BNS Sec 318), criminal breach of trust (BNS Sec 316), theft/snatching (BNS Sec 303/304), stalking/harassment (BNS Sec 78/79); `status.replaces: "IPC, 1860"`.
  - [x] **Cheque Bounce & Money Recovery (`IN`, 6 cards):** cheque dishonour notice within 30 days (NI Act Sec 138), drawer 15-day payment window & 1-month complaint limit (Sec 142), friendly loan/written acknowledgement recovery, summary suit basics.
  - [x] **RTI & Public Services (`IN`, 6 cards):** filing RTI & Rs 10 fee (RTI Act Sec 6), 30-day PIO reply / 48-hr life & liberty (Sec 7), first appeal (Sec 19(1)), second appeal CIC/SIC (Sec 19(3)), BPL fee exemption & deemed refusal.
  - [x] **Family, Women & Maintenance (`IN`, 6 cards):** domestic violence protection/residence orders (PWDVA 2005 Sec 12/18/19), maintenance for wife/children/parents (BNSS Sec 144 replacing CrPC Sec 125), senior citizens maintenance (MWPSC Act 2007), dowry/cruelty protection (BNS Sec 85).
  - [x] **Rent & Housing (`MH` + `IN` general, 6 cards):** Maharashtra Rent Control Act 1999 (`MH`-scoped: deposit, forced eviction, essential supply cut Sec 29, Leave & Licence vs Tenancy Sec 24) + general `IN` contract/advance deposit receipt & notice rules.
- [x] Add **8–12 realistic situation sentences per card per language** (including Hinglish and common spelling mistakes).
- [x] Create `data/example_queries.json` (6 diverse demo queries across EN/HI/Hinglish and all 3 categories).
- [x] Implement `scripts/validate_corpus.py` and verify zero schema errors, valid URLs, and 8+ situations/lang/card.

## Phase 2: Deterministic Rules Engine (`app/services/rules.py`)
- [x] Implement input text normalization & length guard (`10 <= len(stripped) <= 1000` chars) (F1).
- [x] Implement Unicode-range script detection (`\u0900-\u097F` Devanagari vs Latin) with explicit `lang` override (`auto | en | hi | mr`) (F2).
- [x] Author `data/safety_keywords.json` (EN + HI + Hinglish phrases for violence, threats, self-harm, illegal lock-in/danger + `1930` cyber golden hour) and implement safety gate returning `112` / `181` / `1098` emergency banner.
- [x] Implement jurisdiction/state filter: `IN` always eligible; state-specific (`MH`) eligible ONLY when `state == "MH"` (F4).
- [x] Author `data/clarify_rules.json` mapping chip IDs across all 9 domains (e.g., `still_employed` vs `left_or_removed`, `rent_mh_agreement_type`) to deterministic card boosts/filters and extra advisory notes (F8).
- [x] Add deterministic old-law citation detector (`IPC`/`CrPC`/`Payment of Wages Act, 1936` -> `BNS`/`BNSS`/`Code on Wages, 2019`).

## Phase 3: Param 2 Client & Offline Vector Indexing
- [x] Implement `app/services/embedder.py` (`Param2Embedder`):
  - [x] Reusable `httpx.AsyncClient` with timeouts (`connect=3s, read=8s`) and max 1 retry.
  - [x] Optional dimension truncation (e.g., `2048 -> 1024`) + L2 re-normalization (`np.linalg.norm`).
  - [x] Query instruction prefix applied ONLY to queries, never to indexed documents.
  - [x] Ensure query text is **never** written to logs or exceptions.
- [x] Implement `scripts/build_vectors.py`:
  - [x] Embed all `situations` (Index A) and `passages` (Index B) without query instruction.
  - [x] Embed all `example_queries.json` (with query instruction) for post-6 PM demo survival.
  - [x] Save `data/vectors.npz` and `data/vector_meta.json` (recording model, dimension, timestamp, card counts).
- [x] Run `scripts/build_vectors.py` and confirm artifact integrity (`vectors.npz` 6.66 MB: `864` situations, `54` passages, `6` examples in `20.8s`).

## Phase 4: Retrieval Engine, Abstention & Fallback
- [x] Implement `app/services/vector_store.py` loading `cards.json`, `vectors.npz`, and `vector_meta.json` during FastAPI `lifespan`.
- [x] Implement `app/services/retrieval.py`:
  - [x] Vectorized dot product over state-filtered situation and passage matrices.
  - [x] Compute `card_score = w_sit * best_sit_sim + w_pas * best_pas_sim` (starting `0.7 / 0.3`).
  - [x] Return top 3 cards, each with `strength` (`strong` vs `possible`), `matched_situation` (closest stored sentence, USP #4), and old-law replacement metadata (USP #5).
  - [x] Abstain (`status: "no_match"`) when `top_1_score < T`; return covered topics + `15100` NALSA legal aid info (USP #3, F6).
  - [x] Trigger clarification chips when `(top_1_score - top_2_score) < M` or card specifies disambiguation chips (USP #7).
- [x] Implement **demo-survival cascade**:
  1. Exact normalized match in `example_vectors` -> `"retrieval_mode": "saved_example"`.
  2. Live Param 2 API call -> `"retrieval_mode": "param2_live"`.
  3. On API timeout/401/5xx -> deterministic keyword/token overlap fallback -> `"retrieval_mode": "keyword_fallback"`.

## Phase 5: FastAPI Routes, Action Sheet, Deadline & Feedback
- [x] Implement `app/main.py` with `lifespan`, CORS middleware, and **privacy-safe request logging** (never logs request body/query).
- [x] `GET /health` and `GET /api/v1/meta` (states, languages, covered topics, example queries).
- [x] `POST /api/v1/search` (complete pipeline: validate -> safety -> state filter -> embed/fallback -> score -> abstain/chips -> top 3 cards).
- [x] `POST /api/v1/clarify` (deterministic re-ranking/step tailoring with zero AI calls, F8).
- [x] `GET /api/v1/cards` and `GET /api/v1/cards/{card_id}`.
- [x] `POST /api/v1/action-sheet` + `POST /api/v1/deadline-check` + `POST /api/v1/notice-draft`:
  - [x] Evidence list, steps, authority/helpline, old-law alert, limits, share path (`card_id` + `lang` only).
  - [x] Date arithmetic (`incident_date` + `time_limit_years`/`time_limit_days`) returning remaining days & urgency status (USP #8).
  - [x] Fixed template fill-in-the-blank notice generator (USP #9).
- [x] `POST /api/v1/feedback` (`extra="forbid"`, accepts only `{card_id, helpful, lang?}`, writes to `data/feedback.jsonl` with timestamp — **zero query text**, F10).

## Phase 6: Evaluation Harness & Calibration
- [x] Create `data/eval_queries.json` with **>= 60 held-out queries** (70 queries: EN, HI/Hinglish, out-of-scope, legacy-law, and state-mismatch cases).
- [x] Update `scripts/validate_corpus.py` to assert **zero overlap** between `eval_queries.json` and `cards.json` situations.
- [x] Implement `scripts/evaluate.py`:
  - [x] Keyword baseline (TF-IDF / token overlap, zero AI) on identical state-filtered cards.
  - [x] Param 2 Embedding evaluation (comparing `1024` vs `2048` dims, plus tuning `T`, `M`, and `w_sit`).
  - [x] Output complete comparison table: Rank-1 Acc, Top-3 Recall, MRR, EN/HI pair consistency, OOS refusal rate, verified link %.
  - [x] Print top failure cases with scores & matched sentences for error analysis.
- [x] Run `scripts/evaluate.py`, freeze calibrated `SCORE_THRESHOLD`, `CLARIFY_MARGIN`, and weights in `app/config.py` (`dim=2048`, `w_sit=0.7`, `w_pas=0.3`, `SCORE_THRESHOLD=0.59`, `STATUTE_THRESHOLD=0.60`).
- [x] Re-run `scripts/evaluate.py` after calibration if needed and record final measured numbers (`98.3%` strict Rank-1, `100.0%` acceptable Rank-1, `96.3%` EN/HI pair consistency, `100.0%` OOS refusal).

## Phase 7: Automated Tests & Submission Readiness
- [x] Write `tests/test_corpus.py` (validates real `cards.json`, `clarify_rules`, zero eval/train leakage).
- [x] Write `tests/test_rules.py` (input bounds 10–1000, Devanagari vs override, safety 112/1930 triggers, MH isolation rule, legacy-law translation, deadline math).
- [x] Write `tests/test_retrieval.py` (scoring formula, abstention below `T`, clarification within `M`, saved-example & keyword fallback paths).
- [x] Write `tests/test_api.py` (FastAPI `TestClient` end-to-end tests + explicit privacy assertion that query text never appears in logs or `feedback.jsonl`).
- [x] Run `pytest -v` and `ruff check .` — confirm 100% pass with zero warnings/errors.
- [x] Smoke-test live server via `TestClient` / `uvicorn app.main:app` against live Param 2 API:
  - [x] Hindi salary query -> Code on Wages card + old-law alert.
  - [x] Same query in English -> same top card (`wage-delayed-salary`).
  - [x] Out-of-scope query -> `"no_match"` + `15100`.
  - [x] Non-MH state + rent query -> never returns MH Rent card.
  - [x] Simulated API failure -> `"keyword_fallback"` works cleanly without 500 error.
- [x] Update `README.md` with:
  - [x] Product summary & limits.
  - [x] Exhaustive list of every model call (1. offline indexing, 2. Layer-2 statute indexing, 3. runtime `/search`, 4. `evaluate.py`).
  - [x] Final measured evaluation table + documented failure/calibration analyses.
  - [x] Setup, `.env` instructions, and post-6 PM fallback behavior.

## Phase 8: Indian Law PDFs & Two-Layer Bare-Act Index (Expansion)
- [x] Upgrade `scripts/build_vectors.py` with per-batch checkpointing (`data/vectors_ckpt.npz`), `Semaphore(3)` concurrency, and backoff retries; finish building `data/vectors.npz` for all 54 cards.
- [x] Run `scripts/evaluate.py` on Layer 1 (70 held-out queries) and freeze `T`, `M`, and `w_sit`.
- [x] Add `pymupdf` to `pyproject.toml` and build `scripts/ingest_pdf.py` + `data/pdf_manifest.json`:
  - [x] Strip repeating page headers/footers and opening *Arrangement of Sections* (TOC).
  - [x] Split by statutory section boundaries (`Section N`) with sub-section fallback at ~1,400 chars and Act/Section context prefix.
  - [x] Build `scripts/build_statutes.py` & output `data/statute_chunks.json`.
- [x] Index **3,853 statutory sections** across **26 flagship Indian Central Acts** (BNS 2023, BNSS 2023, BSA 2023, CPA 2019, IT Act 2000, RTI 2005, NI Act 1881, PWDVA 2005, POSH 2013, RERA 2016, MVA 1988, Contract Act 1872, etc.) into `data/statute_vectors.npz` + `data/statute_meta.json`.
- [x] Extend `VectorStore`, `RetrievalService`, and `SearchResponse` to search Layer 1 + Layer 2 with the single Param 2 query vector (`statute_references` + `statute_only` fallback mode + `MH` state isolation on Bare Act chunks too).
- [x] Build `data/law_crosswalk.json` and `GET /api/v1/crosswalk` (IPC↔BNS, CrPC↔BNSS, IEA↔BSA, Wages 1936↔2019).
- [x] Add unit/API tests (`tests/test_statutes_and_pdf.py`) for PDF chunking, `statute_only` responses, and `/crosswalk`, then re-run `pytest`, `ruff check`, and update `README.md`.
