"""Empirical cross-lingual & Layer-2 evaluation across ALL 22 Eighth Schedule Indian languages.

Tests cross-script retrieval across all 22 scheduled Indian languages supported by
BharatGen Param 2 Embedding against English/Hindi Legal Cards + Layer-2 statute lookups,
also measuring the zero-AI Keyword Baseline for comparison, and saves results to
evaluation/multilingual_results.json.
"""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import get_settings  # noqa: E402
from app.services.embedder import Param2Embedder  # noqa: E402
from app.services.retrieval import (  # noqa: E402
    keyword_fallback_search,
    score_statutes_against_store,
    score_vector_against_store,
)
from app.services.rules import detect_script_language, preferred_card_lang  # noqa: E402
from app.services.vector_store import VectorStore  # noqa: E402

# 1 citizen legal query in each of India's 22 Eighth Schedule languages (alphabetical order)
CASES = [
    {
        "id": "ml-01-as",
        "code": "as",
        "lang": "Assamese",
        "state": "IN",
        "text": "মোৰ কোম্পানীয়ে যোৱা তিনি মাহ ধৰি মোৰ দৰমহা দিয়া নাই।",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-02-bn",
        "code": "bn",
        "lang": "Bengali",
        "state": "IN",
        "text": "অজানা কারণে ওটিপি শেয়ার না করেই আমার ব্যাংক অ্যাকাউন্ট থেকে টাকা কেটে নেওয়া হয়েছে।",
        "expected_card": "cyber-unauthorized-upi-debit",
        "acceptable_cards": ["cyber-unauthorized-upi-debit"],
    },
    {
        "id": "ml-03-brx",
        "code": "brx",
        "lang": "Bodo",
        "state": "IN",
        "text": "आंनि कम्पानिया थांनाय थाम दाननिफ्राय आंनि बेतन होआखै।",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-04-doi",
        "code": "doi",
        "lang": "Dogri",
        "state": "IN",
        "text": "मेरी कंपनी ने पिछले तिन म्हीने थमां मेरी तनखाह नेईं दित्ती ऐ।",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-05-gu",
        "code": "gu",
        "lang": "Gujarati",
        "state": "IN",
        "text": "ઓનલાઈન ઓર્ડરના પૈસા ચૂકવ્યા પછી પણ માલની ડિલિવરી થઈ નથી.",
        "expected_card": "consumer-non-delivery",
        "acceptable_cards": ["consumer-non-delivery"],
    },
    {
        "id": "ml-06-hi",
        "code": "hi",
        "lang": "Hindi",
        "state": "IN",
        "text": "बिना ओटीपी बताए मेरे बैंक खाते से यूपीआई के जरिए पैसे कट गए हैं।",
        "expected_card": "cyber-unauthorized-upi-debit",
        "acceptable_cards": ["cyber-unauthorized-upi-debit"],
    },
    {
        "id": "ml-07-kn",
        "code": "kn",
        "lang": "Kannada",
        "state": "KA",
        "text": "ನನ್ನ ಕಂಪನಿಯು ಕಳೆದ ಮೂರು ತಿಂಗಳಿನಿಂದ ನನಗೆ ಸಂಬಳ ನೀಡಿಲ್ಲ.",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-08-ks",
        "code": "ks",
        "lang": "Kashmiri",
        "state": "IN",
        "text": "میٲنؠ کَمپَنی چھَنہٕ پٔتمؠو ترٛیو رؠتَو پؠٹھٕ میےٚ تَنخواہ دِوان۔",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-09-kok",
        "code": "kok",
        "lang": "Konkani",
        "state": "IN",
        "text": "म्हज्या कंपनीन गेल्या तीन म्हयन्यांपासून म्हजो पगार दिल्लो ना.",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-10-mai",
        "code": "mai",
        "lang": "Maithili",
        "state": "IN",
        "text": "हमर कंपनी पिछला तीन महीना सँ हमर वेतन नहि देलक अछि।",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-11-ml",
        "code": "ml",
        "lang": "Malayalam",
        "state": "KL",
        "text": "ഞാൻ ഓൺലൈനിൽ വാങ്ങിയ ഫോൺ കേടായിട്ടാണ് കിട്ടിയത്, വിൽപ്പനക്കാരൻ പണം തിരികെ തരുന്നില്ല.",
        "expected_card": "consumer-defective-goods",
        "acceptable_cards": ["consumer-defective-goods", "consumer-refund-refused"],
    },
    {
        "id": "ml-12-mni",
        "code": "mni",
        "lang": "Manipuri (Meitei)",
        "state": "IN",
        "text": "ꯑꯩꯒꯤ ꯀꯝꯄꯅꯤꯅꯥ ꯍꯧꯈꯤꯕꯥ ꯊꯥ ꯑꯍꯨꯃꯗꯥ ꯑꯩꯒꯤ ꯇꯂꯕ ꯄꯤꯗ꯭ꯔꯤ꯫",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-13-mr",
        "code": "mr",
        "lang": "Marathi",
        "state": "IN",
        "text": "मी ओटीपी न सांगताही माझ्या बँक खात्यातून यूपीआयद्वारे पैसे कापले गेले.",
        "expected_card": "cyber-unauthorized-upi-debit",
        "acceptable_cards": ["cyber-unauthorized-upi-debit"],
    },
    {
        "id": "ml-14-ne",
        "code": "ne",
        "lang": "Nepali",
        "state": "IN",
        "text": "मेरो कम्पनीले विगत तीन महिनादेखि मेरो तलब दिएको छैन।",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-15-or",
        "code": "or",
        "lang": "Odia",
        "state": "IN",
        "text": "ଓଟିପି ନ ଦେଇ ମଧ୍ୟ ମୋ ବ୍ୟାଙ୍କ ଆକାଉଣ୍ଟରୁ ୟୁପିଆଇ ମାଧ୍ୟମରେ ଟଙ୍କା କଟିଯାଇଛି।",
        "expected_card": "cyber-unauthorized-upi-debit",
        "acceptable_cards": ["cyber-unauthorized-upi-debit"],
    },
    {
        "id": "ml-16-pa",
        "code": "pa",
        "lang": "Punjabi",
        "state": "IN",
        "text": "ਮੇਰੇ ਗਾਹਕ ਵੱਲੋਂ ਦਿੱਤਾ ਗਿਆ ਚੈੱਕ ਬੈਂਕ ਵਿੱਚ ਖਾਤੇ ਵਿੱਚ ਪੈਸੇ ਨਾ ਹੋਣ ਕਾਰਨ ਬਾਊਂਸ ਹੋ ਗਿਆ ਹੈ।",
        "expected_card": "cheque-bounce-notice",
        "acceptable_cards": ["cheque-bounce-notice", "cheque-bounce-court-filing"],
    },
    {
        "id": "ml-17-sa",
        "code": "sa",
        "lang": "Sanskrit",
        "state": "IN",
        "text": "मम नियोक्त्रा गतमासत्रयात् मम वेतनं न दत्तम्।",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-18-sat",
        "code": "sat",
        "lang": "Santali",
        "state": "IN",
        "text": "ᱤᱧᱟᱜ ᱠᱚᱢᱯᱟᱱᱤ ᱯᱟᱹᱪᱷᱞᱟᱹ ᱯᱮ ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱤᱧᱟᱜ ᱵᱮᱛᱚᱱ ᱵᱟᱝ ᱮᱢ ᱟᱠᱟᱫᱼᱟᱭ ᱾",
        "expected_card": "wage-delayed-salary",
        "acceptable_cards": ["wage-delayed-salary"],
    },
    {
        "id": "ml-19-sd",
        "code": "sd",
        "lang": "Sindhi",
        "state": "IN",
        "text": "آن لائن آرڊر جا پئسا ڏيڻ کان پوءِ بہ مون کي سامان نه مليو آهي.",
        "expected_card": "consumer-non-delivery",
        "acceptable_cards": ["consumer-non-delivery"],
    },
    {
        "id": "ml-20-ta",
        "code": "ta",
        "lang": "Tamil",
        "state": "TN",
        "text": "நான் ஆன்லைனில் வாங்கிய போன் உடைந்து வந்தது, விற்பனையாளர் பணத்தை திருப்பித் தர மறுக்கிறார்.",
        "expected_card": "consumer-defective-goods",
        "acceptable_cards": ["consumer-defective-goods", "consumer-refund-refused"],
    },
    {
        "id": "ml-21-te",
        "code": "te",
        "lang": "Telugu",
        "state": "TG",
        "text": "ఓటీపీ చెప్పకుండానే నా బ్యాంకు ఖాతా నుండి యూపీఐ ద్వారా డబ్బు కట్ అయింది.",
        "expected_card": "cyber-unauthorized-upi-debit",
        "acceptable_cards": ["cyber-unauthorized-upi-debit"],
    },
    {
        "id": "ml-22-ur",
        "code": "ur",
        "lang": "Urdu",
        "state": "IN",
        "text": (
            "آر ٹی آئی درخواست دائر کیے تیس دن گزر چکے ہیں "
            "لیکن سرکاری افسر نے کوئی جواب نہیں دیا۔"
        ),
        "expected_card": "rti-30day-timeout",
        "acceptable_cards": ["rti-30day-timeout", "rti-first-appeal"],
    },
]


async def main() -> int:
    settings = get_settings()
    store = VectorStore.from_settings(settings)
    offline_cfg = settings.model_copy(update={"embed_read_timeout_s": 60.0})

    results: list[dict] = []
    async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
        embedder = Param2Embedder(offline_cfg, client=client)
        vecs = await embedder.embed_texts(
            [c["text"] for c in CASES],
            is_query=True,
            target_dim=settings.embedding_dim,
        )

    strict_rank1_hits = 0
    accept_rank1_hits = 0
    top3_hits = 0
    kw_top3_hits = 0

    for idx, case in enumerate(CASES):
        detected_script = detect_script_language(case["text"], "auto")
        pref_lang = preferred_card_lang(case["code"])

        scored = score_vector_against_store(
            vecs[idx],
            store,
            state=case["state"],
            preferred_lang=pref_lang,
            w_sit=settings.situation_weight,
            w_pas=settings.passage_weight,
        )
        kw_scored = keyword_fallback_search(case["text"], store, state=case["state"])
        kw_top1 = kw_scored[0] if kw_scored else None
        kw_top3_ids = [s.card.id for s in kw_scored[:3] if s.score >= 0.14]
        kw_hit3 = any(c in kw_top3_ids for c in case["acceptable_cards"])
        kw_top3_hits += int(kw_hit3)

        statutes = score_statutes_against_store(
            vecs[idx],
            store,
            state=case["state"],
            threshold=settings.statute_threshold,
            strong_threshold=settings.strong_threshold,
            top_k=2,
        )
        top3_ids = [s.card.id for s in scored[:3]]
        top1_id = top3_ids[0] if top3_ids else None
        top1_score = round(scored[0].score, 4) if scored else 0.0
        above_threshold = bool(scored and scored[0].score >= settings.score_threshold)

        strict_hit1 = above_threshold and (top1_id == case["expected_card"])
        accept_hit1 = above_threshold and (top1_id in case["acceptable_cards"])
        hit3 = above_threshold and any(c in top3_ids for c in case["acceptable_cards"])

        strict_rank1_hits += int(strict_hit1)
        accept_rank1_hits += int(accept_hit1)
        top3_hits += int(hit3)

        results.append(
            {
                "id": case["id"],
                "code": case["code"],
                "lang": case["lang"],
                "detected_script": detected_script,
                "state": case["state"],
                "expected_card": case["expected_card"],
                "predicted_rank1": top1_id,
                "score": top1_score,
                "above_threshold": above_threshold,
                "top3_cards": top3_ids,
                "strict_rank1_match": strict_hit1,
                "acceptable_rank1_match": accept_hit1,
                "top3_match": hit3,
                "keyword_top1": kw_top1.card.id if kw_top1 else None,
                "keyword_score": round(kw_top1.score, 4) if kw_top1 else 0.0,
                "keyword_top3_match": kw_hit3,
                "statutes": [f"{s.act_name} {s.section}" for s in statutes],
            }
        )
        print(
            f"{case['id']} ({case['lang']} | det={detected_script}): exp={case['expected_card']} "
            f"got={top1_id} ({top1_score}) hit1={accept_hit1} hit3={hit3} kw3={kw_hit3}"
        )

    summary = {
        "total_languages": len(CASES),
        "languages": [c["lang"] for c in CASES],
        "strict_rank1_accuracy_pct": round(100.0 * strict_rank1_hits / len(CASES), 1),
        "acceptable_rank1_accuracy_pct": round(100.0 * accept_rank1_hits / len(CASES), 1),
        "top3_recall_pct": round(100.0 * top3_hits / len(CASES), 1),
        "keyword_baseline_top3_pct": round(100.0 * kw_top3_hits / len(CASES), 1),
        "strict_rank1_count": strict_rank1_hits,
        "acceptable_rank1_count": accept_rank1_hits,
        "top3_count": top3_hits,
        "keyword_top3_count": kw_top3_hits,
        "cases": results,
    }
    eval_dir = ROOT / "evaluation"
    eval_dir.mkdir(parents=True, exist_ok=True)
    (eval_dir / "multilingual_results.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(
        f"Summary (All {len(CASES)} Languages): strict={strict_rank1_hits}/{len(CASES)} "
        f"({summary['strict_rank1_accuracy_pct']}%), acceptable={accept_rank1_hits}/{len(CASES)} "
        f"({summary['acceptable_rank1_accuracy_pct']}%), top3={top3_hits}/{len(CASES)} "
        f"({summary['top3_recall_pct']}%), keyword_top3={kw_top3_hits}/{len(CASES)} "
        f"({summary['keyword_baseline_top3_pct']}%)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
