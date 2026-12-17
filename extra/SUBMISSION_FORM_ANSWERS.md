# BharatGen Embeddathon 2026 — Ready-to-Paste Submission Form Answers

Copy and paste the sections below into the official submission form (`https://go.bharatgen.com/site-embeddathon-submit`). Fill in your personal/team fields at the bottom.

---

### 1. Project name
`NyayaSetu`

### 2. Use case
Indian citizens facing everyday legal problems—unpaid salary or full-and-final dues, e-commerce non-delivery/defects, unauthorized UPI debits, police FIR refusal, bounced cheques, RTI delays, domestic violence/maintenance, or Maharashtra rent/deposit disputes—rarely know the exact Act or section number (especially after India's 2024 criminal and 2025 labour code reforms). For example, a worker types *"Boss pichle do mahine se tankhwah rok kar baithe hain aur HR koi reply nahi de raha"* and receives the exact Code on Wages, 2019 provision, an Old-Law Guard warning that it replaced the Payment of Wages Act, 1936, an evidence checklist, the Samadhan portal link, and a fill-in-the-blank demand notice—without hallucinated AI advice.

### 3. What it does
NyayaSetu uses **Param 2 Embedding** (the sole AI model in the product) to semantically match a citizen's problem across **all 22 Eighth Schedule Indian languages, English, and Hinglish** onto 90 bilingual Legal Cards (1,440 everyday situations + 90 passages) and 3,627 statutory chunks across 2,766 unique sections in 23 active Central Acts (answers render in English or Hindi only). Deterministic rules enforce emergency safety alerts (`112`/`181`/`1098`/`1930`), strict state filtering (`MH` Rent Act isolation), legacy IPC/CrPC/Labour-Code crosswalks, honest out-of-scope abstention (`NALSA 15100`), one-tap clarification chips, limitation deadline checks, and printable/WhatsApp-shareable action sheets—while never logging or saving user query text.

### 4. Who it's for
1. **Primary:** Everyday Indian citizens dealing with wage, consumer, cyber/UPI, police, cheque/money, RTI, family/senior, or housing disputes who do not know legal terminology.
2. **Secondary:** Legal aid volunteers, paralegals, and NGO workers assisting citizens in English, Hindi, or regional Indian languages.

### 5. Future plans / vision
- Expand reviewed bilingual Action Cards to all 22 scheduled Indian languages and additional state-specific Rent, Tenancy, and Labour rules.
- Ingest the full IndiaCode Central & State Bare Act PDF corpus into Layer 2 using our `scripts/ingest_pdf.py` pipeline and partner with District Legal Services Authorities (DLSA) / legal aid clinics for review.
- Deploy an offline-capable NGO kiosk mode so community legal-aid desks can run semantic routing + printable action sheets even on low-connectivity rural networks.

### 6. Languages tested on
`All 22` *(plus English and Hinglish — cross-lingual Param 2 retrieval tested live across all 22 Eighth Schedule Indian languages: Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri/Meitei, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu, Urdu -> **21/22 Rank-1 (95.5%), 22/22 Top-3 Recall (100.0%)** vs 2/22 (9.1%) keyword baseline; plus 98.3% strict Rank-1 / 100.0% acceptable Rank-1 across 70 EN/HI/Hinglish & OOS eval queries).*

### 7. GitHub repository link
`https://github.com/AbhimanRajCoder/NyayaSetu`

### 8. Live demo link (optional)
`<PASTE LIVE URL IF DEPLOYED (e.g. Render/Railway/Vercel), OR LEAVE BLANK IF LOCAL>`

### 9. Presentation link (optional)
`<PASTE GOOGLE SLIDES / DRIVE LINK ("Anyone with the link") OR ADD PPT TO extra/>`

---

### 10. Team & Confirmation Fields (Fill Personally on the Form)
- **API key used:** *(Paste your event-only `BHARATGEN_API_KEY` from `.env` directly into the form — never commit it to GitHub)*
- **Solo or team, and team name:** *(e.g. Solo — Abhiman Raj, or your team name)*
- **Techfest Team ID & Competition ID:** *(`TM-...` and `BGA-...` if registered on techfest.org; leave blank if registered only on BharatGen)*
- **Full names of all members:** *(As they should appear on certificates)*
- **Team lead's email and phone number:** *(Your email & phone)*
- **Team background:** *(Tech / Non-tech / Mixed)*
- **In person or online:** *(In person at IIT Bombay / Online)*
- **Age:** *(Confirm 18+ or note mentorship-only if under 18)*
- **Declaration & Judging checkboxes:** Confirm Param 2 Embedding is the only AI model, `README.md` lists every model call, work is original, and judging decisions are final.
