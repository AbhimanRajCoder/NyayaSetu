# NyayaSetu PRD: BharatGen Embeddathon 2026

Abhiman · 17 December 2026 · Submission closes today, 6 pm IST

## 1. Product summary

**NyayaSetu: describe your problem in your language, find the law that speaks to it, and know your next step.**

*A person types an everyday sentence such as “Mere employer ne 3 mahine se salary nahi di.” NyayaSetu matches it to a reviewed **Legal Card**: the official provision, a plain-language explanation written in advance, the deadline, the documents to collect and where to go. Param 2 Embedding does the matching. It is the only AI model in the product.*

It gives legal information, not legal advice. It never says who is right or whether someone will win.

**Users**

- Primary: a citizen with a wage, online purchase or rent deposit problem who does not know the legal words for it.
- Secondary: a legal aid volunteer or NGO worker helping that citizen.

**Goals for today**

1. One flow that works end to end, from problem to action sheet.
2. English and Hindi fully reviewed. Marathi only if someone on the team can check it.
3. Honest, measured retrieval results against a keyword baseline.

**Not building:** chat, generated answers, translation, voice input, OCR, document upload, login, lawyer marketplace, case outcome prediction.

## 2. Unique selling points

| # | USP | What the user gets | How it works without another model | Priority |
| --- | --- | --- | --- | --- |
| 1 | Everyday-words search | No Act or section names needed | Query is matched to sample problem sentences and legal passages | P0 |
| 2 | Cross-language match | Ask in Hindi, find an English source | Param 2 multilingual vectors | P0 |
| 3 | Honest “not sure” | No confident wrong answer | Score threshold and margin, then a legal aid handoff | P0 |
| 4 | Why this matched | Shows the closest sample situation | Displays the nearest stored sentence | P0 |
| 5 | Old-law guard | Warns when an older Act has been replaced | A hand-checked status field on every card | P0 |
| 6 | Action sheet | Evidence list, steps, office or helpline, printable | Pre-written content per card | P0 |
| 7 | One tap clarification | Separates similar situations | Fixed chips and a rules table | P0 |
| 8 | Deadline check | Shows how long the person may have | Date arithmetic on a reviewed time limit | P1 |
| 9 | Draft notice | A starting letter to the other party | Fixed template with blanks the user fills | P1 |
| 10 | Share on WhatsApp | Send the sheet to family or a volunteer | Plain share link with card ID only | P1 |
| 11 | Private by design | Problem text is not saved | No database of queries, no query logging | P0 |

Lead the pitch with 1, 3 and 5. Natural-language legal search on its own is not new.

## 3. User journey

1. **Home.** One text box, language choice, state choice, and six example problems.
2. **Safety check.** A plain keyword list catches violence or immediate danger and shows 112 first. It is a rule, not a classifier, and will miss some cases.
3. **Results.** Up to three cards, best first, each labelled Strong match or Possible match. No percentages.
4. **Clarify.** One or two chips, for example “Still employed” or “Left or removed”.
5. **Card.** Plain explanation, exact passage, Act and section, jurisdiction, date checked, official link.
6. **Action sheet.** Evidence checklist, next steps, where to go, deadline, print or share.
7. **No match.** “I could not find a reliable match”, the covered topics, and free legal aid on 15100.

## 4. Functional requirements

| ID | Requirement | Done when |
| --- | --- | --- |
| F1 | Accept 10 to 1,000 characters of text | Empty and very short input shows a helpful prompt |
| F2 | Detect script for the reply language | Uses Unicode ranges; the user can override, since Hindi and Marathi share a script |
| F3 | Embed the query with Param 2 | One call per search, visible in server code |
| F4 | Filter by state | A Maharashtra card never shows as law for another state |
| F5 | Rank and return top three | Ordering follows the formula in section 6 |
| F6 | Abstain on weak matches | Out-of-scope test queries return the no-match screen |
| F7 | Show source on every card | No card renders without section, passage, link and checked date |
| F8 | Apply chip answers | Card order or steps change by rule, with no new model call |
| F9 | Build the action sheet | Prints cleanly on one or two pages |
| F10 | Feedback button | Stores card ID and yes or no, never the problem text |

**Non-functional:** works on a 360 px phone, readable large text, results in under 3 seconds on a normal connection (target), API key held only on the server and never committed.

## 5. Content: the Legal Card corpus

Quality matters more than size. Target **18 to 24 cards**, 6 to 8 per category.

| Category | Starter cards | Source to verify against |
| --- | --- | --- |
| Wages | Salary late or unpaid; dues after resignation or removal; illegal deduction; where to file a claim | Code on Wages 2019, sections 17, 18 and 45 |
| Consumer | Paid but not delivered; defective goods; refund refused; how to file | Consumer Protection Act 2019, including sections 35 and 69; NCH 1915; e-Jagriti |
| Rent (Maharashtra only) | Deposit not returned; forced eviction; no written agreement; essential supply cut off | Maharashtra Rent Control Act 1999 and the person’s agreement |

**Facts to build in**

- The Code on Wages has been in force since 21 November 2025 and replaced four older wage laws, including the Payment of Wages Act. State rules may differ, so say so on the card.
- Section 17(2): wages are due within two working days after removal, resignation or closure.
- Section 45(6): wage claims have a three year limit. Consumer complaints generally have two years under section 69.
- A deposit dispute under a leave and licence agreement may not fall under the rent Act. Have this checked before writing that card.
- Add a court judgment only if a team member has read it. A wrong citation costs more than a missing one.

**Card schema**

```json
{
  "id": "wage-final-dues",
  "category": "wages",
  "jurisdiction": "IN",
  "situations": {"en": ["I resigned and my company has not paid me"], "hi": ["नौकरी छोड़ने के बाद पैसा नहीं मिला"]},
  "source": {"act": "Code on Wages, 2019", "section": "17(2)", "passage": "<copied from official text>", "url": "<official link>"},
  "plain": {"en": "...", "hi": "..."},
  "limits": {"en": "What this does not decide"},
  "evidence": ["Offer letter", "Payslips", "Bank statement", "Resignation email"],
  "steps": ["Ask in writing", "File a claim with the wage authority"],
  "time_limit_years": 3,
  "status": {"replaces": "Payment of Wages Act, 1936", "checked_on": "2026-12-17", "reviewed_by": "<name>"}
}
```

Write 8 to 12 situation sentences per card per language, including Hinglish and spelling mistakes. Keep these separate from the test queries.

## 6. Retrieval design

**Two indexes:** situation sentences (how people talk) and legal passages (what the law says).

1. Documents are embedded without an instruction. Queries use the instruction `Retrieve text based on user query.`
2. The model returns 2048 dimensions. Use 1024 to keep files small, and normalise again if you cut them yourself.
3. Card score = 0.7 × best situation similarity + 0.3 × best passage similarity. This is a starting weight; tune it on the development set.
4. If the top score is below threshold T, abstain. If the top two are within margin M, show the clarification chip.
5. Choose T and M from development queries that include out-of-scope ones. Never guess them.

With a few hundred vectors, a dot product in memory is enough. No vector database is needed.

**Do not call** the rerank or score endpoints, even though the model’s published server offers them. The rules ban re-rankers.

## 7. Architecture

```mermaid
flowchart LR
  A[Browser] --> B[Next.js server route]
  B --> C[Rules: safety and state]
  C --> D[Param 2 embedding API]
  D --> E[Dot product over stored vectors]
  E --> F[Threshold and chips]
  F --> A
```

- One Next.js app with Tailwind. No separate backend.
- `cards.json` holds content and `vectors.json` holds precomputed embeddings.
- `scripts/embed.ts` builds the vectors. `scripts/eval.ts` produces the evaluation table.
- Endpoint `POST /api/search` takes `{text, lang, state}` and returns `{status, results: [{cardId, strength, matchedSituation}]}`.
- Follow the API format in the organisers’ email if it differs from the public model card.

## 8. Demo survival after 6 pm

Event API access ends at 6 pm, when submissions close. A judge opening the live demo later may get no results.

1. Ask at the help desk how judges will test, and whether self-hosting the open weights is allowed.
2. Save embeddings for the example queries, label them “saved result” on screen, and state this in the README.
3. If the API fails on a new query, offer keyword search labelled as such.
4. Record a 2 minute video while the API still works.

## 9. Evaluation

Make at least 60 test queries **not used as situation sentences**: about 25 English, 25 Hindi or Hinglish and 10 out of scope. Ask someone outside the build to write some.

| Metric | Keyword baseline | Param 2 |
| --- | --- | --- |
| Correct card at rank 1 |  |  |
| Correct card in top 3 |  |  |
| Mean reciprocal rank |  |  |
| Same top card for English and Hindi pairs |  |  |
| Out-of-scope queries correctly refused |  |  |
| Cards with a verified official link | n/a |  |

Fill these only with measured numbers. Include three failures and why they happened.

## 10. Build plan, working back from 6 pm

| Finish by | Work | If behind |
| --- | --- | --- |
| 11 am | 12 cards, embed script, search route | Drop to two categories: wages and consumer |
| 1 pm | Home, results, card and no-match screens | Drop the state picker and label rent as Maharashtra |
| 2.30 pm | Chips, action sheet, old-law banner | Drop draft notice, share and deadline check |
| 3.30 pm | Evaluation run and threshold tuning | Run 30 queries and say it was 30 |
| 4.30 pm | Deploy, saved examples, video, README | Skip the live demo, which is optional |
| 5 pm | Submit | Do not wait for 6 pm |

If you are reading this later than a row’s time, take its “If behind” option and move on. With two people, one writes and checks cards while the other builds.

## 11. Fit with judging

| Criterion | What to show |
| --- | --- |
| Usefulness | Problem to printed action sheet |
| Serves India | Hindi or Hinglish query reaching an English source |
| Works end to end | Live search on a sentence a judge types |
| Quality of results | Baseline comparison and the refusal example |
| Clear explanation | The README and a one line pitch |

**Demo script:** Hindi salary problem, then the same in English, then the old-law banner and action sheet, then an unrelated question that is refused.

## 12. README checklist

- What it does, who it is for, and its limits.
- **Every model call:** (1) offline: Param 2 embeds situations and passages; (2) runtime: Param 2 embeds the user’s query; (3) evaluation: Param 2 embeds test queries. Nothing else.
- Sources, licences and credits for data and libraries.
- How content was written and who reviewed it.
- Evaluation table, known failures and the saved-result behaviour.

## 13. Risks and after the hackathon

| Risk | Control |
| --- | --- |
| Wrong or outdated law | Official source, checked date, small corpus |
| Result read as advice | “Possible match” wording and a limits line on every card |
| Negation or fine detail missed by embeddings | Chips and test cases such as “salary paid late” against “not paid” |
| Weaker languages | Claim only the languages you tested |
| Hidden model call | No translation, speech or language detection services |

**Later:** more states and categories, review by a lawyer or legal aid partner, offline kiosk for NGOs, and an institutional licence.
