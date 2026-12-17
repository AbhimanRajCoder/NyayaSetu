# NyayaSetu — Evaluation Suite & Results

This directory contains all test queries, raw model outputs, and side-by-side comparisons between a zero-AI lexical **Keyword Baseline** and BharatGen **Param 2 Embedding (`param2-embedding`, 2048-dim)** across three benchmark suites.

> **Language Transparency:** Input queries are supported across **all 22 Eighth Schedule Indian languages + Hinglish**, while verified action sheets and notices render strictly in **reviewed English or Hindi** (zero runtime machine translation).

---

## 1. Headline Results (`Keyword Baseline` vs `Param 2 Embedding`)

### A. Fresh Unseen Held-Out Test Set (`25` queries, frozen `T = 0.59`, zero retuning)
Source: [`unseen_test_queries.json`](unseen_test_queries.json) → [`unseen_test_results.json`](unseen_test_results.json)

| Metric | Keyword Baseline | Param 2 Embedding |
| :--- | ---: | ---: |
| **In-Scope Rank-1 Accuracy** (`22` queries) | `90.9%` (`20/22`) | **`90.9%` (`20/22`)** |
| **In-Scope Top-3 Recall** | — | **`95.5%` (`21/22`)** |
| **Out-of-Scope Refusal** (`3` OOS queries) | `33.3%` (`1/3`) | **`100.0%` (`3/3`)** |
| **State-Isolation Leaks (`MH` vs `DL`/`KA`)** | `0` | **`0`** |

### B. All 22 Eighth Schedule Indian Languages (`22` native-script queries)
Source: [`multilingual_results.json`](multilingual_results.json)

| Metric | Keyword Baseline | Param 2 Embedding |
| :--- | ---: | ---: |
| **Rank-1 Accuracy (Strict)** | — | **`95.5%` (`21/22`)** |
| **Top-3 Recall** | `9.1%` (`2/22`) | **`100.0%` (`22/22`)** |

### C. Calibration Set (`70` disjoint EN / HI / Hinglish / OOS queries)
Source: [`eval_queries.json`](eval_queries.json) → [`eval_report.md`](eval_report.md) · [`eval_report.json`](eval_report.json)

| Metric | Keyword Baseline | Param 2 Embedding |
| :--- | ---: | ---: |
| **Strict Rank-1 Accuracy** | `69.0%` | **`89.7%`** |
| **Acceptable Rank-1 Accuracy** | `74.1%` | **`100.0%`** |
| **Top-3 Recall** | `87.9%` | **`100.0%`** |
| **Mean Reciprocal Rank (MRR)** | `0.7989` | **`1.0000`** |
| **EN ↔ HI Pair Consistency** | `44.4%` | **`92.6%`** |
| **Out-of-Scope Refusal (`12` queries)** | `58.3%` | **`100.0%`** |
| **State-Isolation Leaks** | `0` | **`0`** |

---

## 2. Sample Queries & What NyayaSetu Returned

| Test ID / Language | Input Query | Expected Outcome | Param 2 Returned (Score) | Keyword Baseline |
| :--- | :--- | :--- | :--- | :--- |
| `test-03` (Hinglish) | Employer refused gratuity after 6 years of service | `wage-gratuity-denial` | `wage-gratuity-denial` (`0.8067`) — **Pass** | Matched |
| `test-08` (Cyber) | Fake CBI officer on Skype video call claiming digital arrest | `cyber-digital-arrest-scam` + `1930` gate | `cyber-digital-arrest-scam` (`0.8088`) — **Pass** | Matched |
| `ml-20-ta` (Tamil) | `"ஆன்லைனில் வாங்கிய போன் உடைந்து வந்தது, பணம் தர மறுக்கிறார்கள்."` | `consumer-defective-goods` | `consumer-defective-goods` (`0.7633`) — **Pass** | **Miss (`0.0`)** |
| `ml-02-bn` (Bengali) | Native Bengali unauthorized UPI debit query | `cyber-unauthorized-upi-debit` | `cyber-unauthorized-upi-debit` (`0.7745`) — **Pass** | **Miss (`0.0`)** |
| `ml-22-ur` (Urdu) | Native Urdu RTI 30-day timeout query | `rti-30day-timeout` | `rti-30day-timeout` (`0.8140`) — **Pass** | **Miss (`0.0`)** |
| `test-23..25` (OOS) | Tax / non-legal / off-scope queries | Honest Refusal + NALSA `15100` | **Refused (`100.0%`)** | **Failed `2/3` (`33.3%`)** |

---

## 3. Repository Files in `evaluation/`

| File | Purpose |
| :--- | :--- |
| [`unseen_test_queries.json`](unseen_test_queries.json) | `25` fresh held-out queries (`22` in-scope + `3` OOS) never used for threshold tuning |
| [`unseen_test_results.json`](unseen_test_results.json) | Per-query results on the `25` unseen queries at frozen `T = 0.59` |
| [`multilingual_results.json`](multilingual_results.json) | Full `22`-language Eighth Schedule benchmark results (`Param 2` vs `Keyword`) |
| [`eval_queries.json`](eval_queries.json) | `70` disjoint EN / HI / Hinglish / OOS calibration queries |
| [`eval_report.md`](eval_report.md) | Detailed breakdown of the `70`-query calibration & `22`-language results + error analysis |
| [`eval_report.json`](eval_report.json) | Programmatic metrics, `2048` vs `1024` dim sweep, and threshold margins |

---

## 4. Reproduce Locally

```bash
# 1. Fresh 25-query unseen held-out test (frozen T=0.59)
.venv/bin/python scripts/eval_unseen.py

# 2. All 22 Eighth Schedule Indian languages benchmark
.venv/bin/python scripts/eval_multilingual.py

# 3. 70-query calibration suite (Keyword Baseline vs Param 2)
.venv/bin/python scripts/evaluate.py
```
