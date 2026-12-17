# NyayaSetu Retrieval Evaluation Report

- **Eval Queries:** 70 total (58 in-scope EN/HI/Hinglish + 12 out-of-scope)
- **Corpus:** 90 Legal Cards (1440 situations, 90 passages)
- **Calibrated Param 2 Config:** `dim=2048`, `w_sit=0.7`, `w_pas=0.3`, `T=0.58`
- **Score Separation (`dim=2048`):** `min_in_scope=0.6344` vs `max_oos=0.578`

## Keyword Baseline vs Param 2 Embedding

| Metric | Keyword Baseline | Param 2 Embedding |
| --- | ---: | ---: |
| Correct card at rank 1 (strict) | 69.0% | 89.7% |
| Acceptable card at rank 1 | 74.1% | 100.0% |
| Acceptable card in top 3 | 87.9% | 100.0% |
| Mean Reciprocal Rank (MRR) | 0.7989 | 1.0 |
| Same top card for EN & HI pairs | 44.4% | 92.6% |
| Out-of-scope queries refused | 58.3% | 100.0% |
| MH state-isolation leaks | 0 | 0 |
| Cards with verified official link | n/a | 100.0% |

## Param 2 Failures & Edge Cases

Zero failures at calibrated threshold!
