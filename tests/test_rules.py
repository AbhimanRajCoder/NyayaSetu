"""Deterministic unit tests for rules, safety gate, script detection, and deadlines."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from app.models.card import LegalCard
from app.services.action_sheet import compute_deadline, render_notice_draft
from app.services.rules import (
    QueryValidationError,
    check_safety_alerts,
    detect_old_law_references,
    detect_script_language,
    is_card_eligible_for_state,
    load_safety_keywords,
    validate_and_normalize_query,
)

ROOT = Path(__file__).resolve().parent.parent


def test_query_validation_bounds() -> None:
    with pytest.raises(QueryValidationError) as exc_short:
        validate_and_normalize_query("   hi   ")
    assert exc_short.value.code == "QUERY_TOO_SHORT"

    with pytest.raises(QueryValidationError) as exc_long:
        validate_and_normalize_query("a" * 1001)
    assert exc_long.value.code == "QUERY_TOO_LONG"

    assert validate_and_normalize_query("  Salary   pending   since Jan  ") == (
        "Salary pending since Jan"
    )


def test_script_detection_and_override() -> None:
    assert detect_script_language("Mere employer ne salary nahi di", "auto") == "en"
    assert detect_script_language("मेरी सैलरी तीन महीने से नहीं मिली", "auto") == "hi"
    # Marathi shares Devanagari with Hindi; explicit override must be respected (F2)
    assert detect_script_language("माझा पगार तीन महिन्यांपासून मिळाला नाही", "mr") == "mr"

    # Unique Indic & Perso-Arabic scripts auto-detected across 22 scheduled languages
    assert detect_script_language("আমার বেতন তিন মাস ধরে বকেয়া", "auto") == "bn"
    assert detect_script_language("মোৰ দৰমহা তিনি মাহ ধৰি পোৱা নাই", "auto") == "as"
    assert detect_script_language("મારો પગાર ત્રણ મહિનાથી બાકી છે", "auto") == "gu"
    assert detect_script_language("ਮੇਰੀ ਤਨਖਾਹ ਤਿੰਨ ਮਹੀਨੇ ਤੋਂ ਨਹੀਂ ਮਿਲੀ", "auto") == "pa"
    assert detect_script_language("ମୋର ଦରମା ତିନି ମାସ ହେଲା ମିଳିନାହିଁ", "auto") == "or"
    assert detect_script_language("என் சம்பளம் மூன்று மாதமாக வரவில்லை", "auto") == "ta"
    assert detect_script_language("నాకు మూడు నెలలుగా జీతం రాలేదు", "auto") == "te"
    assert detect_script_language("ನನ್ನ ಸಂಬಳ ಮೂರು ತಿಂಗಳಿಂದ ಬಂದಿಲ್ಲ", "auto") == "kn"
    assert detect_script_language("എനിക്ക് മൂന്ന് മാസമായി ശമ്പളം ലഭിച്ചിട്ടില്ല", "auto") == "ml"
    assert detect_script_language("ꯑꯩꯒꯤ ꯇꯂꯕ ꯊꯥ ꯑꯍꯨꯝ ꯐꯪꯗ꯭ꯔꯤ", "auto") == "mni"
    assert detect_script_language("ᱤᱧᱟᱜ ᱵᱮᱛᱚᱱ ᱯᱮ ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱝ ᱧᱟᱢ ᱟᱠᱟᱱᱟ", "auto") == "sat"
    assert detect_script_language("میری تنخواہ تین ماہ سے نہیں ملی", "auto") == "ur"


def test_state_isolation_invariant() -> None:
    assert is_card_eligible_for_state("IN", "IN") is True
    assert is_card_eligible_for_state("IN", "DL") is True
    assert is_card_eligible_for_state("MH", "MH") is True
    assert is_card_eligible_for_state("MH", "IN") is False
    assert is_card_eligible_for_state("MH", "DL") is False
    assert is_card_eligible_for_state("MH", "KA") is False


def test_safety_alerts_and_old_law_translator() -> None:
    safety_cfg = load_safety_keywords(ROOT / "data" / "safety_keywords.json")
    alerts = check_safety_alerts(
        "Someone sent me death threat and knife attack warning", safety_cfg
    )
    assert any(a.kind == "immediate_danger" and "112" in a.helplines for a in alerts)

    cyber_alerts = check_safety_alerts("Unauthorized debit via UPI fraud happened", safety_cfg)
    assert any(a.kind == "cyber_golden_hour" and "1930" in a.helplines for a in cyber_alerts)

    refs = detect_old_law_references(
        "Police refused FIR under CrPC 154 and cheating IPC 420; also Payment of Wages Act"
    )
    cites = {r.legacy_citation for r in refs}
    assert {"CrPC Section 154", "IPC Section 420", "Payment of Wages Act, 1936"} <= cites


def test_deadline_arithmetic_and_notice_template() -> None:
    import json

    cards = {
        c["id"]: LegalCard.model_validate(c)
        for c in json.loads((ROOT / "data" / "cards.json").read_text(encoding="utf-8"))
    }
    wage_card = cards["wage-final-dues"]

    # Leap year check + urgency classification
    res_within = compute_deadline(wage_card, date(2024, 2, 29), today=date(2025, 1, 1))
    assert res_within.deadline_date == date(2027, 2, 28)
    assert res_within.urgency_status == "within_limit"

    res_expired = compute_deadline(wage_card, date(2020, 1, 1), today=date(2026, 12, 17))
    assert res_expired.urgency_status == "expired"

    draft = render_notice_draft(
        wage_card,
        "en",
        {"Employer / HR Name": "Acme Pvt Ltd", "Amount": "45000"},
    )
    assert draft.has_template is True
    assert "Acme Pvt Ltd" in draft.draft_text
    assert "45000" in draft.draft_text
    assert "Last Working Day" in draft.unfilled_placeholders
