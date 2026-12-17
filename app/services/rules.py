"""Deterministic rules engine: validation, script detection, safety gate, state filter,
legacy-law translation, and clarification chips. Zero AI/LLM calls.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from app.models.card import LegalCard, LocalizedText
from app.models.search import (
    ClarifyChipOption,
    DetectedLanguageCode,
    OldLawReference,
    QueryLanguageCode,
    SafetyAlert,
)

MIN_QUERY_CHARS = 10
MAX_QUERY_CHARS = 1000

SUPPORTED_LANGUAGES: list[dict[str, str]] = [
    {"code": "auto", "label": "Auto-detect script (EN + 22 Indian languages)"},
    {"code": "en", "label": "English"},
    {"code": "hi", "label": "Hindi / Hinglish (हिन्दी)"},
    {"code": "as", "label": "Assamese (অসমীয়া)"},
    {"code": "bn", "label": "Bengali (বাংলা)"},
    {"code": "brx", "label": "Bodo (बर')"},
    {"code": "doi", "label": "Dogri (डोगरी)"},
    {"code": "gu", "label": "Gujarati (ગુજરાતી)"},
    {"code": "kn", "label": "Kannada (ಕನ್ನಡ)"},
    {"code": "ks", "label": "Kashmiri (کٲشُر)"},
    {"code": "kok", "label": "Konkani (कोंकणी)"},
    {"code": "mai", "label": "Maithili (मैथिली)"},
    {"code": "ml", "label": "Malayalam (മലയാളം)"},
    {"code": "mni", "label": "Manipuri / Meitei (ꯃꯤꯇꯩ ꯂꯣꯟ)"},
    {"code": "mr", "label": "Marathi (मराठी)"},
    {"code": "ne", "label": "Nepali (नेपाली)"},
    {"code": "or", "label": "Odia (ଓଡ଼ିଆ)"},
    {"code": "pa", "label": "Punjabi (ਪੰਜਾਬੀ)"},
    {"code": "sa", "label": "Sanskrit (संस्कृतम्)"},
    {"code": "sat", "label": "Santali (ᱥᱟᱱᱛᱟᱲᱤ)"},
    {"code": "sd", "label": "Sindhi (سنڌي)"},
    {"code": "ta", "label": "Tamil (தமிழ்)"},
    {"code": "te", "label": "Telugu (తెలుగు)"},
    {"code": "ur", "label": "Urdu (اردو)"},
]

DETECTED_LANGUAGE_SET: frozenset[str] = frozenset(
    entry["code"] for entry in SUPPORTED_LANGUAGES if entry["code"] != "auto"
)
DEVANAGARI_LANGS: frozenset[str] = frozenset(
    {"hi", "brx", "doi", "kok", "mai", "mr", "ne", "sa"}
)

# Distinctive script ranges mapped to primary language code when auto-detecting
_UNIQUE_SCRIPT_RANGES: tuple[tuple[str, str, str], ...] = (
    ("\u0A80", "\u0AFF", "gu"),   # Gujarati
    ("\u0A00", "\u0A7F", "pa"),   # Gurmukhi (Punjabi)
    ("\u0B00", "\u0B7F", "or"),   # Odia
    ("\u0B80", "\u0BFF", "ta"),   # Tamil
    ("\u0C00", "\u0C7F", "te"),   # Telugu
    ("\u0C80", "\u0CFF", "kn"),   # Kannada
    ("\u0D00", "\u0D7F", "ml"),   # Malayalam
    ("\uABC0", "\uABFF", "mni"),  # Meetei Mayek (Manipuri)
    ("\u1C50", "\u1C7F", "sat"),  # Ol Chiki (Santali)
)
_ASSAMESE_MARKERS = frozenset("\u09F0\u09F1")  # ৰ, ৱ
_KASHMIRI_ARABIC_MARKERS = frozenset("\u0620\u0672\u06C4\u06C5\u06C6\u06C7\u06C8\u06C9")
_SINDHI_ARABIC_MARKERS = frozenset("\u067B\u0680\u0683\u0684\u068A\u068D\u068F\u06B3")

# Legacy Indian statutory citations mapped deterministically to current 2023/2025 enactments.
_OLD_LAW_PATTERNS: list[tuple[re.Pattern[str], str, str, str, LocalizedText]] = [
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*420\b", re.IGNORECASE),
        "IPC Section 420",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Section 318",
        "2024-07-01",
        LocalizedText(
            en="IPC 420 (Cheating) has been replaced by BNS Section 318 from 1 July 2024.",
            hi="IPC धारा 420 (धोखाधड़ी) की जगह 1 जुलाई 2024 से BNS धारा 318 लागू है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*498\s*a\b|\b498\s*a\b", re.IGNORECASE),
        "IPC Section 498A",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Sections 85 & 86",
        "2024-07-01",
        LocalizedText(
            en="IPC 498A (Matrimonial Cruelty) has been replaced by BNS Sections 85 & 86.",
            hi="IPC धारा 498A की जगह अब BNS धारा 85 व 86 लागू हैं।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*406\b", re.IGNORECASE),
        "IPC Section 406",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Section 316",
        "2024-07-01",
        LocalizedText(
            en="IPC 406 (Criminal Breach of Trust) is now BNS Section 316.",
            hi="IPC धारा 406 (अमानत में खयानत) अब BNS धारा 316 है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*50[36]\b", re.IGNORECASE),
        "IPC Section 503/506",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Section 351",
        "2024-07-01",
        LocalizedText(
            en="IPC 503/506 (Criminal Intimidation) is now BNS Section 351.",
            hi="IPC धारा 503/506 (धमकी) अब BNS धारा 351 है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*37[89]\b", re.IGNORECASE),
        "IPC Section 378/379",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Section 303 (and Sec 304 Snatching)",
        "2024-07-01",
        LocalizedText(
            en="IPC 378/379 (Theft) is now BNS Section 303; Snatching is BNS Section 304.",
            hi="IPC 378/379 (चोरी) अब BNS धारा 303 है और झपटमारी BNS धारा 304 में है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*354\s*d\b", re.IGNORECASE),
        "IPC Section 354D",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Section 78",
        "2024-07-01",
        LocalizedText(
            en="IPC 354D (Stalking) has been replaced by BNS Section 78.",
            hi="IPC धारा 354D (पीछा करना) की जगह BNS धारा 78 लागू है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*32[35]\b", re.IGNORECASE),
        "IPC Section 323/325",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Sections 115 & 117",
        "2024-07-01",
        LocalizedText(
            en="IPC 323/325 (Hurt / Grievous Hurt) are now BNS Sections 115 & 117.",
            hi="IPC धारा 323/325 (मारपीट/चोट) अब BNS धारा 115 व 117 हैं।",
        ),
    ),
    (
        re.compile(r"\bcrpc\s*(?:section|sec\.?|s\.?)?\s*125\b", re.IGNORECASE),
        "CrPC Section 125",
        "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 — Section 144",
        "2024-07-01",
        LocalizedText(
            en="CrPC 125 (Maintenance) has been replaced by BNSS Section 144.",
            hi="CrPC धारा 125 (गुजारा भत्ता) की जगह BNSS धारा 144 लागू है।",
        ),
    ),
    (
        re.compile(r"\bcrpc\s*(?:section|sec\.?|s\.?)?\s*154\b", re.IGNORECASE),
        "CrPC Section 154",
        "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 — Section 173",
        "2024-07-01",
        LocalizedText(
            en="CrPC 154 (FIR / Zero FIR) is now BNSS Section 173.",
            hi="CrPC धारा 154 (FIR / Zero FIR) अब BNSS धारा 173 है।",
        ),
    ),
    (
        re.compile(r"\bcrpc\s*(?:section|sec\.?|s\.?)?\s*41\s*a\b|\b41\s*a\b", re.IGNORECASE),
        "CrPC Section 41A",
        "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 — Section 35(3)",
        "2024-07-01",
        LocalizedText(
            en="CrPC 41A (Notice before arrest) is now BNSS Section 35(3).",
            hi="CrPC धारा 41A (गिरफ्तारी पूर्व नोटिस) अब BNSS धारा 35(3) है।",
        ),
    ),
    (
        re.compile(r"\bpayment\s+of\s+wages\s+act\b", re.IGNORECASE),
        "Payment of Wages Act, 1936",
        "Code on Wages, 2019",
        "2025-11-21",
        LocalizedText(
            en=(
                "Payment of Wages Act, 1936 is subsumed under "
                "Code on Wages, 2019 (effective 21 Nov 2025)."
            ),
            hi="वेतन भुगतान अधिनियम, 1936 की जगह 21 नवंबर 2025 से वेतन संहिता, 2019 लागू है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*(?:499|500)\b", re.IGNORECASE),
        "IPC Section 499/500",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Section 356",
        "2024-07-01",
        LocalizedText(
            en="IPC 499/500 (Defamation) is now BNS Section 356.",
            hi="IPC धारा 499/500 (मानहानि) अब BNS धारा 356 है।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*(?:441|447|448)\b", re.IGNORECASE),
        "IPC Section 441/448",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Sections 329 & 332",
        "2024-07-01",
        LocalizedText(
            en="IPC 441/447/448 (Criminal / House Trespass) are now BNS Sections 329–332.",
            hi="IPC धारा 441/448 (अवैध प्रवेश) अब BNS धारा 329–332 हैं।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*(?:465|467|468|471)\b", re.IGNORECASE),
        "IPC Section 465/467/468",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Sections 336, 338 & 340",
        "2024-07-01",
        LocalizedText(
            en="IPC 465/467/468/471 (Forgery) are now BNS Sections 336, 338 & 340.",
            hi="IPC धारा 465/467/468 (जालसाजी) अब BNS धारा 336, 338 व 340 हैं।",
        ),
    ),
    (
        re.compile(r"\bipc\s*(?:section|sec\.?|s\.?)?\s*(?:279|304\s*a)\b", re.IGNORECASE),
        "IPC Section 279/304A",
        "Bharatiya Nyaya Sanhita (BNS), 2023 — Sections 281 & 106",
        "2024-07-01",
        LocalizedText(
            en="IPC 279/304A (Rash driving / negligence) are now BNS Sections 281 & 106.",
            hi="IPC धारा 279/304A (तेज व लापरवाह ड्राइविंग) अब BNS धारा 281 व 106 हैं।",
        ),
    ),
    (
        re.compile(r"\bcrpc\s*(?:section|sec\.?|s\.?)?\s*438\b", re.IGNORECASE),
        "CrPC Section 438",
        "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 — Section 482",
        "2024-07-01",
        LocalizedText(
            en="CrPC 438 (Anticipatory Bail) is now BNSS Section 482.",
            hi="CrPC धारा 438 (अग्रिम जमानत) अब BNSS धारा 482 है।",
        ),
    ),
    (
        re.compile(r"\bcrpc\s*(?:section|sec\.?|s\.?)?\s*(?:451|457)\b", re.IGNORECASE),
        "CrPC Section 451/457",
        "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 — Sections 497 & 503",
        "2024-07-01",
        LocalizedText(
            en=(
                "CrPC 451/457 (Release of seized property / Superdari) "
                "are now BNSS Sections 497 & 503."
            ),
            hi="CrPC धारा 451/457 (जब्त संपत्ति सुपुर्दगी) अब BNSS धारा 497 व 503 हैं।",
        ),
    ),
    (
        re.compile(
            r"\b(?:epf\s*(?:&|and)?\s*mp\s*act|provident\s*fund\s*act)\b",
            re.IGNORECASE,
        ),
        "EPF & MP Act, 1952",
        "Code on Social Security, 2020 — Chapter III (Sec 14–23 & Sec 133)",
        "2025-11-21",
        LocalizedText(
            en=(
                "EPF & MP Act, 1952 is subsumed under the Code on Social Security, 2020 "
                "(effective 21 Nov 2025)."
            ),
            hi="EPF अधिनियम, 1952 की जगह 21 नवंबर 2025 से सामाजिक सुरक्षा संहिता, 2020 लागू है।",
        ),
    ),
    (
        re.compile(r"\bpayment\s+of\s+gratuity\s+act\b", re.IGNORECASE),
        "Payment of Gratuity Act, 1972",
        "Code on Social Security, 2020 — Chapter V (Sections 53–58)",
        "2025-11-21",
        LocalizedText(
            en=(
                "Payment of Gratuity Act, 1972 is subsumed under Chapter V of the "
                "Code on Social Security, 2020 (effective 21 Nov 2025)."
            ),
            hi="ग्रेच्युटी भुगतान अधिनियम, 1972 की जगह सामाजिक सुरक्षा संहिता, 2020 (अध्याय V) लागू है।",
        ),
    ),
    (
        re.compile(r"\bmaternity\s+benefit\s+act\b", re.IGNORECASE),
        "Maternity Benefit Act, 1961",
        "Code on Social Security, 2020 — Chapter VI (Sections 59–69)",
        "2025-11-21",
        LocalizedText(
            en=(
                "Maternity Benefit Act, 1961 is subsumed under Chapter VI of the "
                "Code on Social Security, 2020 (effective 21 Nov 2025)."
            ),
            hi="मातृत्व लाभ अधिनियम, 1961 की जगह सामाजिक सुरक्षा संहिता, 2020 (अध्याय VI) लागू है।",
        ),
    ),
    (
        re.compile(r"\bindustrial\s+disputes\s+act\b", re.IGNORECASE),
        "Industrial Disputes Act, 1947",
        "Industrial Relations Code, 2020 — Chapter IX (Sections 67–70)",
        "2025-11-21",
        LocalizedText(
            en=(
                "Industrial Disputes Act, 1947 is subsumed under the "
                "Industrial Relations Code, 2020 (effective 21 Nov 2025)."
            ),
            hi="औद्योगिक विवाद अधिनियम, 1947 की जगह औद्योगिक संबंध संहिता, 2020 लागू है।",
        ),
    ),
]


@dataclass
class QueryValidationError(ValueError):
    code: Literal["QUERY_TOO_SHORT", "QUERY_TOO_LONG"]
    en: str
    hi: str

    def __str__(self) -> str:
        return f"{self.code}: {self.en}"


def validate_and_normalize_query(text: str) -> str:
    """Trim whitespace and enforce 10..1000 character rule (Requirement F1)."""
    cleaned = " ".join(text.strip().split())
    if len(cleaned) < MIN_QUERY_CHARS:
        raise QueryValidationError(
            code="QUERY_TOO_SHORT",
            en=f"Please enter at least {MIN_QUERY_CHARS} characters describing your problem.",
            hi=f"कृपया अपनी समस्या कम से कम {MIN_QUERY_CHARS} अक्षरों में लिखें।",
        )
    if len(cleaned) > MAX_QUERY_CHARS:
        raise QueryValidationError(
            code="QUERY_TOO_LONG",
            en=f"Please keep your description under {MAX_QUERY_CHARS} characters.",
            hi=f"कृपया विवरण {MAX_QUERY_CHARS} अक्षरों से कम रखें।",
        )
    return cleaned


def preferred_card_lang(lang_code: str) -> Literal["en", "hi"]:
    """Map any of the 22 detected languages to reviewed card display language ('hi' or 'en')."""
    return "hi" if lang_code in DEVANAGARI_LANGS else "en"


def detect_script_language(
    text: str, requested_lang: QueryLanguageCode = "auto"
) -> DetectedLanguageCode:
    """Deterministic Unicode script detection across India's 22 scheduled languages + English."""
    if requested_lang != "auto" and requested_lang in DETECTED_LANGUAGE_SET:
        return requested_lang  # type: ignore[return-value]

    letters = [ch for ch in text if ch.isalpha()]
    alpha = len(letters)
    if alpha == 0:
        return "en"

    # Unique regional Indic scripts
    for lo, hi_bound, code in _UNIQUE_SCRIPT_RANGES:
        count = sum(1 for ch in letters if lo <= ch <= hi_bound)
        if (count / alpha) >= 0.15:
            return code  # type: ignore[return-value]

    # Bengali vs Assamese (shared Bengali-Assamese block)
    bengali_count = sum(1 for ch in letters if "\u0980" <= ch <= "\u09FF")
    if (bengali_count / alpha) >= 0.15:
        return "as" if any(ch in _ASSAMESE_MARKERS for ch in text) else "bn"

    # Perso-Arabic script (Urdu, Kashmiri, Sindhi)
    arabic_count = sum(1 for ch in letters if "\u0600" <= ch <= "\u06FF")
    if (arabic_count / alpha) >= 0.15:
        if any(ch in _KASHMIRI_ARABIC_MARKERS for ch in text):
            return "ks"
        if any(ch in _SINDHI_ARABIC_MARKERS for ch in text):
            return "sd"
        return "ur"

    # Devanagari script (Hindi default; Marathi/Nepali/etc. use dropdown override when desired)
    devanagari = sum(1 for ch in letters if "\u0900" <= ch <= "\u097F")
    if (devanagari / alpha) >= 0.15:
        return "hi"
    return "en"


def normalize_state_code(state: str | None) -> str:
    if not state:
        return "IN"
    upper = state.strip().upper()
    if upper in ("", "ALL", "INDIA", "IN"):
        return "IN"
    return upper


def is_card_eligible_for_state(card_jurisdiction: str, state: str) -> bool:
    """Enforce Requirement F4: state-specific cards (e.g., MH) never leak to other states."""
    norm_state = normalize_state_code(state)
    if card_jurisdiction == "IN":
        return True
    return card_jurisdiction.upper() == norm_state


def load_safety_keywords(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_safety_alerts(text: str, safety_config: dict) -> list[SafetyAlert]:
    """Check deterministic safety keywords for emergency (112) and cyber golden hour (1930)."""
    lowered = text.lower()
    alerts: list[SafetyAlert] = []

    for kind in ("immediate_danger", "cyber_golden_hour"):
        block = safety_config.get(kind)
        if not block:
            continue
        matched = any(kw.lower() in lowered for kw in block.get("keywords", []))
        if matched:
            msg = block["message"]
            alerts.append(
                SafetyAlert(
                    triggered=True,
                    kind=kind,  # type: ignore[arg-type]
                    helplines=block["helplines"],
                    message=LocalizedText(en=msg["en"], hi=msg["hi"]),
                )
            )
    return alerts


def detect_old_law_references(text: str) -> list[OldLawReference]:
    """Detect references to replaced IPC/CrPC/1936 Acts and attach current statutory mapping."""
    matches: list[OldLawReference] = []
    seen_legacy: set[str] = set()
    for pattern, legacy, current, effective_from, note in _OLD_LAW_PATTERNS:
        if pattern.search(text) and legacy not in seen_legacy:
            seen_legacy.add(legacy)
            matches.append(
                OldLawReference(
                    legacy_citation=legacy,
                    current_law=current,
                    effective_from=effective_from,
                    note=note,
                )
            )
    return matches


def load_clarify_rules(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_clarify_options(chip_ids: list[str], clarify_rules: dict) -> list[ClarifyChipOption]:
    chips_map = clarify_rules.get("chips", {})
    options: list[ClarifyChipOption] = []
    seen: set[str] = set()
    for cid in chip_ids:
        if cid in seen or cid not in chips_map:
            continue
        seen.add(cid)
        entry = chips_map[cid]
        options.append(
            ClarifyChipOption(
                chip_id=cid,
                group=entry["group"],
                label=LocalizedText(**entry["label"]),
            )
        )
    return options


def apply_clarification_chip(
    candidate_cards: list[LegalCard],
    selected_chip_id: str,
    clarify_rules: dict,
) -> tuple[list[LegalCard], LocalizedText | None, dict[str, list[str]]]:
    """Deterministically re-order candidate cards and return extra guidance (Requirement F8)."""
    chips_map = clarify_rules.get("chips", {})
    rule = chips_map.get(selected_chip_id)
    if not rule:
        return candidate_cards, None, {"en": [], "hi": []}

    boost_order = {cid: idx for idx, cid in enumerate(rule.get("boost_cards", []))}
    demote_set = set(rule.get("demote_cards", []))

    def sort_key(pair: tuple[int, LegalCard]) -> tuple[int, int]:
        orig_idx, card = pair
        if card.id in boost_order:
            return (0, boost_order[card.id])
        if card.id in demote_set:
            return (2, orig_idx)
        return (1, orig_idx)

    reordered = [card for _, card in sorted(enumerate(candidate_cards), key=sort_key)]
    extra_note = LocalizedText(**rule["extra_note"]) if rule.get("extra_note") else None
    extra_steps = rule.get("extra_steps", {"en": [], "hi": []})
    return reordered, extra_note, extra_steps
