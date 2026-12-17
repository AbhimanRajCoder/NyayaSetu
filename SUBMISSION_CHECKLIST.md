# BharatGen Embeddathon 2026 — Submission Checklist (NyayaSetu)

Deadline: **Thursday, 17 Dec 2026, 9:00 PM IST**
Submission Form: [`https://go.bharatgen.com/site-embeddathon-submit`](https://go.bharatgen.com/site-embeddathon-submit)
Ready-to-paste copy for every field is in [`extra/SUBMISSION_FORM_ANSWERS.md`](extra/SUBMISSION_FORM_ANSWERS.md).

---

## 1. Repository & Engineering Readiness (13/13 Verified)

- [x] **Project name:** `NyayaSetu`
- [x] **Use case & example:** Wage, consumer, cyber/UPI, FIR, cheque bounce, RTI, family/senior, and MH rent disputes with real EN/HI/Hinglish examples (`extra/SUBMISSION_FORM_ANSWERS.md`)
- [x] **What it does:** Two-layer Param 2 semantic retrieval (90 Action Cards / 1,440 situations + 3,627 chunks across 2,766 unique sections in 23 active Central Acts) + deterministic safety, state isolation, 2024/2025 crosswalk, abstention, deadlines, and notice builder (`README.md`)
- [x] **Who it's for:** Documented in `README.md` Section 0 (everyday Indian citizens + legal-aid volunteers/NGOs)
- [x] **Future plans / vision:** Documented in `README.md` Section 5 (22 languages, more states, full IndiaCode + DLSA, offline NGO kiosk)
- [x] **Languages tested on:** `All 22` (plus English & Hinglish) empirically benchmarked (`21/22` Rank-1 = `95.5%`, `22/22` Top-3 = `100.0%` vs `9.1%` keyword baseline) & documented in `README.md` Section 3
- [x] **`README.md`:** Covers what it does, for whom, setup/run, every `param2-embedding` model call, results, languages tested, future plans, and credits
- [x] **Evaluation (`evaluation/`):** Includes `eval_queries.json`, `eval_report.json`, `eval_report.md` (Param 2 vs Keyword across 70 queries), and `multilingual_results.json` (all 22 Eighth Schedule languages)
- [x] **`.env.example` & `.gitignore`:** Variable names only (`BHARATGEN_API_KEY=`); `.env` ignored and zero leaked secrets in repo
- [x] **Dependency manifests:** Root `requirements.txt`, `pyproject.toml`, and `frontend/package.json`
- [x] **Source code:** Backend in `app/`, builders/eval in `scripts/`, tests in `tests/`, Next.js frontend in `frontend/`
- [x] **Single AI Model compliance:** Only `param2-embedding` is called; zero LLMs, zero re-rankers, zero external translation APIs
- [x] **Automated checks:** `ruff check`, `pytest`, and Next.js `typecheck` + `build` verified passing

---

## 2. Personal, GitHub & Form Actions Left for You (8 Items)

- [ ] **GitHub repository link (Required):** Push this workspace to a **public** GitHub repo (`git status` first to confirm `.env` and `data/external/` stay untracked) and verify it opens in an incognito browser window
- [ ] **Live demo link (Optional, preferred):** Deploy backend + frontend and verify in an incognito window (or leave blank if submitting repo + local demo)
- [ ] **Presentation link (Optional):** Add a public Google Slides / Drive link ("Anyone with the link") or commit your deck under `extra/`
- [ ] **API key used (Required):** Paste your event-only `BHARATGEN_API_KEY` from `.env` directly into the submission form (never commit it)
- [ ] **Solo or team, and team name (Required):** Enter your team name (or your full name if solo)
- [ ] **Techfest Team ID & Competition ID (If applicable):** Enter `TM-...` and `BGA-...` if registered on techfest.org; leave blank otherwise
- [ ] **Full names, Team Lead email/phone, Team background, Mode & Age (Required):** Fill on the form as they should appear on certificates
- [ ] **Declaration & Judging checkboxes (Required):** Confirm originality, sole use of `param2-embedding`, and acceptance of BharatGen judging rules before **9:00 PM IST**
