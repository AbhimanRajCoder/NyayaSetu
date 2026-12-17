# NyayaSetu — Multilingual Indian Legal Information & Action-Sheet Engine

**Describe your everyday legal problem in English, Hinglish, or any of India's 22 Eighth Schedule languages; find the verified Indian law that speaks to it; and get an actionable, deadline-checked next-step sheet.**

- **Public GitHub Repository:** https://github.com/AbhimanRajCoder/NyayaSetu
- **Language Scope (Plain Disclosure):** **Query input** works across **English, Hinglish, and all 22 Eighth Schedule Indian languages** (`param2-embedding` cross-lingual matching, zero translation APIs). **Answers, action sheets, and notice templates render in English or Hindi only** so no unverified machine-translated legal text is shown.
- **Single AI Model Guarantee:** **BharatGen Param 2 Embedding (`param2-embedding`)** is the **only** AI model inside NyayaSetu. Zero LLMs, zero re-rankers, zero external translation APIs, and zero AI-generated legal advice.

---

## 1. The Problem & Unseen Citizen Example

Ordinary Indians facing unpaid wages, e-commerce fraud, cyber "digital arrest" scams, police FIR refusal, bounced cheques, RTI delays, or Maharashtra rent disputes rarely know the exact Act or section—especially after India's **1 July 2024** criminal code overhaul (`IPC`/`CrPC`/`IEA` → `BNS`/`BNSS`/`BSA`) and **21 November 2025** Labour Codes (`Code on Wages, 2019`, `Code on Social Security, 2020`, `Industrial Relations Code, 2020`).

**Example (Unseen Hinglish Query, not in `cards.json`):**
- **Input (`state="IN"`, `lang="auto"`):** `"Boss pichle do mahine se tankhwah rok kar baithe hain aur HR koi reply nahi de raha"`
- **Result:** `param2-embedding` matches **`wage-delayed-salary`** (`Code on Wages, 2019 — Section 17(1)`), triggers **Old-Law Guard** (`Payment of Wages Act, 1936` replaced on `2025-11-21`), shows **Samadhan (`samadhan.labour.gov.in`)** + `3-year` limitation check, and drafts a bilingual demand notice.

**Who It's For:** Everyday Indian citizens (primary) and legal-aid volunteers, paralegals, and NGO helpdesks (secondary).

---

## 2. Mandatory AI Model Call Disclosure

Every AI call hits `POST https://api-3cf4b59f.bharatgen.com/v1/embeddings` with `"model": "param2-embedding"`:

| Stage | Script / Endpoint | What Is Embedded | Instruction Prefix |
| --- | --- | --- | --- |
| **Offline Layer 1** | `scripts/build_vectors.py` | `1,440` situation sentences (`720` EN + `720` HI/Hinglish) + `90` statutory passages + `6` unseen demo examples | None (passages); `"Retrieve text based on user query. "` (examples) |
| **Offline Layer 2** | `scripts/build_statutes.py` + `clean_statute_index.py` | `3,627` text chunks across `2,766` unique sections in `23` active Central Acts | None |
| **Runtime Search** | `POST /api/v1/search` | User's single normalized query (`10..1000` chars); `0` calls on cached examples or `keyword_fallback` | `"Retrieve text based on user query. "` |
| **Offline Evals** | `evaluate.py`, `eval_unseen.py`, `eval_multilingual.py` | `70` calibration queries + `25` unseen test queries + `22` Eighth Schedule queries | `"Retrieve text based on user query. "` |

---

## 3. Evaluation Results (Calibration + Unseen Frozen Test + All 22 Languages)

| Benchmark | What It Tests | Param 2 Result | Keyword Baseline | Source |
| --- | --- | ---: | ---: | --- |
| **25-Query Unseen Frozen Test** *(no retuning, `T=0.59`)* | 22 fresh in-scope queries across 9 domains + 3 OOS queries | **90.9% Rank-1 (`20/22`) · 95.5% Top-3 (`21/22`) · 100% OOS refusal (`3/3`) · 0 MH leaks** | — | [`evaluation/unseen_test_results.json`](evaluation/unseen_test_results.json) |
| **70-Query Calibration & EN/HI Pair Set** | 58 EN/HI/Hinglish + 12 OOS queries used to calibrate `T=0.59` | **100.0% acceptable Rank-1 · 89.7% strict · 92.6% EN/HI consistency · 100% OOS refusal** | 74.1% Rank-1 · 44.4% EN/HI · 58.3% OOS | [`evaluation/eval_report.md`](evaluation/eval_report.md) |
| **All 22 Eighth Schedule Languages** | 22 native-script queries (Assamese through Urdu) | **95.5% Rank-1 (`21/22`) · 100.0% Top-3 (`22/22`)** | 9.1% Top-3 (`2/22`) | [`evaluation/multilingual_results.json`](evaluation/multilingual_results.json) |

*Note on the 2 misses in the 25-query unseen test:* `test-01` & `test-02` (unseen delayed-salary queries without stating *"still employed"*) ranked sibling `wage-final-dues` #1 ahead of `wage-delayed-salary`—which is resolved in the UI via the deterministic `still_employed` / `left_or_removed` clarification chip.

---

## 4. Architecture & Legal Accuracy Safeguards

1. **Layer 1 — 90 Legal Cards (`data/cards.json`, 10 per domain):** Wages, Consumer, Cyber/UPI, Police/FIR, Criminal, Cheque/Money, RTI, Family/Women/Seniors (`IN`), and Maharashtra Rent (`MH`). Updated to **Code on Wages, 2019**, **Code on Social Security, 2020** (replacing EPF 1952, Gratuity 1972, Maternity Benefit 1961), and **Industrial Relations Code, 2020** (replacing ID Act 1947) from `2025-11-21`.
2. **Layer 2 — 23 Active Central Acts (`3,627` chunks / `2,766` unique sections):** Includes `BNS 2023` (`358` sections / `467` chunks), `BNSS 2023` (`531` sections / `701` chunks), `BSA 2023` (`170` sections / `209` chunks), `Consumer Protection Act 2019`, `IT Act 2000`, `RTI Act 2005`, `NI Act 1881`, `RERA 2016`, `MVA 1988`, etc. Repealed Contract Act `Sec 76–123` (`Sale of Goods Act, 1930`) and repealed 1952/1961/1972 Labour Acts are **excluded**, and Layer-2 attachments are **domain-filtered** (`DOMAIN_ALLOWED_ACTS`) so unrelated Acts never appear under a matched card.
3. **Deterministic Guardrails (`app/services/rules.py`):**
   - **Safety Gate:** `112` / `181` / `1098` (immediate danger) & `1930` / `cybercrime.gov.in` (UPI / digital arrest).
   - **Old-Law Guard (`GET /api/v1/crosswalk`):** Flags `IPC`, `CrPC`, `Payment of Wages Act 1936`, `EPF 1952`, `Gratuity 1972`, `Maternity 1961`, `ID Act 1947`.
   - **State Isolation:** `MH` Rent cards & chunks are excluded when `state != "MH"` (`0` leaks).
   - **Honest Abstention:** Refuses out-of-scope queries (`T < 0.59`) and hands off to **NALSA Free Legal Aid (`15100`)**.
   - **Private by Design:** Query text is never logged; `/api/v1/feedback` enforces `extra="forbid"`.

---

## 5. Quick Start & Verification

```bash
# 1. Setup Python backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env   # Add your BHARATGEN_API_KEY (never commit .env)

# 2. Validate corpus & run FastAPI (port 8000)
.venv/bin/python scripts/validate_corpus.py
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# 3. In a second terminal, run Next.js frontend (port 3000)
cd frontend && npm install && npm run dev
```

Run tests & build checks:
```bash
.venv/bin/ruff check app scripts tests
.venv/bin/pytest -v
cd frontend && npm run typecheck && npm run build
```

- **Full 90-Card Catalog, Complete `curl`/JSON API Examples, 22-Language Query Table & Deployment Guide:** See [`docs/CORPUS_AND_API_REFERENCE.md`](docs/CORPUS_AND_API_REFERENCE.md).
- **Evaluation Data & Scripts:** See [`evaluation/README.md`](evaluation/README.md).

---

## 6. Credits & Limits

- **AI Model:** BharatGen [`param2-embedding`](https://bharatgen.com/).
- **Statutory Sources:** [India Code](https://www.indiacode.nic.in/), [`kanoonhq/open-laws`](https://huggingface.co/datasets/kanoonhq/open-laws) (`CC0-1.0`), [`GSMS-B/indian-legal-sections-bns-bnss-bsa-2023`](https://huggingface.co/datasets/GSMS-B/indian-legal-sections-bns-bnss-bsa-2023) (`Apache-2.0`).
- **Verification & Limits:** Plain-language summaries and official portal links were checked by the NyayaSetu team against India Code and government portals on `2026-12-17` (not reviewed by a practicing advocate). Provides general legal information in English and Hindi (input accepted in 22 languages), not legal advice.
