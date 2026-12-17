# NyayaSetu — Evaluation Suite & Results

This folder contains the test queries, raw outputs, and benchmark reports comparing a zero-AI lexical baseline against BharatGen **Param 2 Embedding (`param2-embedding`)**.

## Contents
- [`eval_queries.json`](eval_queries.json) — **70 held-out test queries** strictly disjoint from `data/cards.json` situations:
  - `58` in-scope queries (paired English, Hindi, Hinglish, legacy-law queries, and `MH`/`DL`/`KA` state-isolation boundary checks)
  - `12` out-of-scope queries (ITR-1 tax, GST, US visa, recipes, cricket, Python asyncio, MCA registration, dengue remedies, etc.)
- [`eval_report.md`](eval_report.md) — Side-by-side summary table (`Keyword Baseline` vs `Param 2 Embedding`) and calibration notes.
- [`eval_report.json`](eval_report.json) — Full programmatic metrics, threshold sweep (`2048` vs `1024` dims), and per-failure diagnostics.
- [`multilingual_results.json`](multilingual_results.json) — **All 22 Eighth Schedule Indian languages evaluation** (Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri/Meitei, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu, Urdu) matched against English/Hindi Legal Cards: **`95.5%` (`21/22`) Rank-1, `100.0%` (`22/22`) Top-3** vs **`9.1%` (`2/22`) Keyword Baseline**.

## Reproducing Locally
```bash
# Layer-1 70-query benchmark (Keyword Baseline vs Param 2)
.venv/bin/python scripts/evaluate.py

# All 22 Eighth Schedule Indian languages benchmark
.venv/bin/python scripts/eval_multilingual.py
```
