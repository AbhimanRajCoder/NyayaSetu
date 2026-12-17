"""Two-layer hybrid retrieval: Layer 1 Legal Cards + Layer 2 Bare-Act Sections."""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass

import numpy as np

from app.config import Settings
from app.models.card import LegalCard, LocalizedText
from app.models.search import (
    CardMatchSummary,
    NoMatchGuidance,
    SearchRequest,
    SearchResponse,
    StatuteReference,
)
from app.services.embedder import EmbedderError, Param2Embedder
from app.services.rules import (
    build_clarify_options,
    check_safety_alerts,
    detect_old_law_references,
    detect_script_language,
    is_card_eligible_for_state,
    normalize_state_code,
    preferred_card_lang,
    validate_and_normalize_query,
)
from app.services.vector_store import VectorStore, norm_query_text

logger = logging.getLogger("nyayasetu.retrieval")

COVERED_TOPICS_SUMMARY = [
    "Wages & Salary (Code on Wages, 2019 — Pan-India)",
    "Consumer & E-Commerce (Consumer Protection Act, 2019 — Pan-India)",
    "Cyber & UPI Fraud (IT Act 2000 & RBI Rules — Pan-India)",
    "Police & FIR Rights (BNSS, 2023 — Pan-India)",
    "Criminal Offences & Safety (BNS, 2023 — Pan-India)",
    "Cheque Bounce & Money Recovery (NI Act 138 & Contract Act — Pan-India)",
    "RTI & Public Services (RTI Act, 2005 — Pan-India)",
    "Family, Women & Senior Citizens (PWDVA / BNSS 144 / POSH / 1098 — Pan-India)",
    "Rent & Housing (Maharashtra Rent Control Act, 1999 — Maharashtra only)",
    "Official Indian Central Statutes Reference (23 Active Acts: BNS, BNSS, BSA, RERA, MVA)",
]

DOMAIN_ALLOWED_ACTS: dict[str, set[str]] = {
    "wages": {
        "Bharatiya Nyaya Sanhita, 2023 (BNS)",
        "Indian Contract Act, 1872",
        "Limitation Act, 1963",
    },
    "consumer": {
        "Consumer Protection Act, 2019",
        "Indian Contract Act, 1872",
        "Limitation Act, 1963",
        "Arbitration and Conciliation Act, 1996",
    },
    "cyber": {
        "Information Technology Act, 2000",
        "Bharatiya Nyaya Sanhita, 2023 (BNS)",
        "Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS)",
        "Bharatiya Sakshya Adhiniyam, 2023 (BSA)",
    },
    "police": {
        "Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS)",
        "Bharatiya Nyaya Sanhita, 2023 (BNS)",
        "Bharatiya Sakshya Adhiniyam, 2023 (BSA)",
    },
    "criminal": {
        "Bharatiya Nyaya Sanhita, 2023 (BNS)",
        "Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS)",
        "Bharatiya Sakshya Adhiniyam, 2023 (BSA)",
        "Motor Vehicles Act, 1988",
    },
    "cheque_money": {
        "Negotiable Instruments Act, 1881",
        "Indian Contract Act, 1872",
        "Real Estate (Regulation and Development) Act, 2016 (RERA)",
        "Banning of Unregulated Deposit Schemes Act, 2019",
        "Limitation Act, 1963",
        "Arbitration and Conciliation Act, 1996",
    },
    "rti": {"Right to Information Act, 2005"},
    "family_women": {
        "Protection of Women from Domestic Violence Act, 2005",
        "Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS)",
        "Bharatiya Nyaya Sanhita, 2023 (BNS)",
        "Dowry Prohibition Act, 1961",
        "Maintenance and Welfare of Parents and Senior Citizens Act, 2007",
        "POSH Act, 2013",
        "Juvenile Justice (Care and Protection of Children) Act, 2015",
        "Protection of Children from Sexual Offences (POCSO) Act, 2012",
        "Hindu Marriage Act, 1955",
        "Special Marriage Act, 1954",
    },
    "rent": {
        "Transfer of Property Act, 1882",
        "Indian Contract Act, 1872",
        "Bharatiya Nyaya Sanhita, 2023 (BNS)",
    },
}

_TOKEN_RE = re.compile(
    r"[\w\u0600-\u06FF\u0900-\u0DFF\u1C50-\u1C7F\uABC0-\uABFF]+", re.UNICODE
)


@dataclass
class ScoredCard:
    card: LegalCard
    score: float
    sit_score: float
    pas_score: float
    matched_situation: str


def _tokenize(text: str) -> set[str]:
    return {tok.lower() for tok in _TOKEN_RE.findall(text) if len(tok) >= 2}


def _char_ngrams(text: str, n: int = 3) -> set[str]:
    norm = " ".join(text.lower().split())
    if len(norm) < n:
        return {norm} if norm else set()
    return {norm[i : i + n] for i in range(len(norm) - n + 1)}


def score_vector_against_store(
    query_vec: np.ndarray,
    store: VectorStore,
    state: str,
    preferred_lang: str = "en",
    w_sit: float = 0.7,
    w_pas: float = 0.3,
) -> list[ScoredCard]:
    """Compute weighted (situation + passage) similarity over state-eligible cards."""
    norm_state = normalize_state_code(state)

    sit_indices = [
        i
        for i, meta in enumerate(store.sit_meta)
        if is_card_eligible_for_state(meta["jurisdiction"], norm_state)
    ]
    pas_indices = [
        i
        for i, meta in enumerate(store.pas_meta)
        if is_card_eligible_for_state(meta["jurisdiction"], norm_state)
    ]

    if not sit_indices or not pas_indices:
        return []

    sit_sims = store.sit_vectors[sit_indices] @ query_vec
    pas_sims = store.pas_vectors[pas_indices] @ query_vec

    best_sit_by_card: dict[str, tuple[float, str, bool]] = {}
    for pos, orig_idx in enumerate(sit_indices):
        meta = store.sit_meta[orig_idx]
        cid = meta["card_id"]
        sim = float(sit_sims[pos])
        lang_match = meta["lang"] == preferred_lang
        prev = best_sit_by_card.get(cid)
        if prev is None:
            best_sit_by_card[cid] = (sim, meta["text"], lang_match)
        else:
            prev_sim, _, prev_lang_match = prev
            near_tie = abs(sim - prev_sim) <= 0.015
            if sim > prev_sim + 0.015 or (near_tie and lang_match and not prev_lang_match):
                best_sit_by_card[cid] = (sim, meta["text"], lang_match)
            elif sim > prev_sim and lang_match == prev_lang_match:
                best_sit_by_card[cid] = (sim, meta["text"], lang_match)

    best_pas_by_card: dict[str, float] = {}
    for pos, orig_idx in enumerate(pas_indices):
        cid = store.pas_meta[orig_idx]["card_id"]
        sim = float(pas_sims[pos])
        if cid not in best_pas_by_card or sim > best_pas_by_card[cid]:
            best_pas_by_card[cid] = sim

    scored: list[ScoredCard] = []
    for cid, (s_score, s_text, _) in best_sit_by_card.items():
        p_score = best_pas_by_card.get(cid, 0.0)
        total = w_sit * s_score + w_pas * p_score
        scored.append(
            ScoredCard(
                card=store.cards_by_id[cid],
                score=total,
                sit_score=s_score,
                pas_score=p_score,
                matched_situation=s_text,
            )
        )

    scored.sort(key=lambda item: item.score, reverse=True)
    return scored


def score_statutes_against_store(
    query_vec: np.ndarray,
    store: VectorStore,
    state: str,
    threshold: float,
    strong_threshold: float,
    top_k: int = 3,
    allowed_acts: set[str] | None = None,
) -> list[StatuteReference]:
    """Search Layer 2 Bare-Act statutory sections using the same Param 2 query vector."""
    if store.statute_vectors is None or not store.statute_meta:
        return []

    norm_state = normalize_state_code(state)
    valid_indices = [
        i
        for i, chunk in enumerate(store.statute_meta)
        if is_card_eligible_for_state(chunk["jurisdiction"], norm_state)
        and (allowed_acts is None or chunk["act_name"] in allowed_acts)
    ]
    if not valid_indices:
        return []

    sims = store.statute_vectors[valid_indices] @ query_vec
    ranked_pos = np.argsort(-sims)

    refs: list[StatuteReference] = []
    seen_sections: set[tuple[str, str]] = set()
    for pos in ranked_pos:
        score = float(sims[pos])
        if score < threshold:
            break
        chunk = store.statute_meta[valid_indices[int(pos)]]
        sec_key = (chunk["act_name"], chunk["section"])
        if sec_key in seen_sections:
            continue
        seen_sections.add(sec_key)
        refs.append(
            StatuteReference(
                chunk_id=chunk["chunk_id"],
                act_name=chunk["act_name"],
                section=chunk["section"],
                heading=chunk["heading"],
                jurisdiction=chunk["jurisdiction"],
                text=chunk["text"],
                official_url=chunk["official_url"],
                replaces=chunk.get("replaces"),
                effective_from=chunk.get("effective_from"),
                strength="strong" if score >= strong_threshold else "possible",
            )
        )
        if len(refs) >= top_k:
            break
    return refs


def keyword_fallback_search(
    query_text: str,
    store: VectorStore,
    state: str,
) -> list[ScoredCard]:
    """Deterministic zero-AI lexical + char-ngram fallback when Param 2 API is unavailable."""
    norm_state = normalize_state_code(state)
    q_tokens = _tokenize(query_text)
    q_grams = _char_ngrams(query_text)
    if not q_tokens and not q_grams:
        return []

    scored: list[ScoredCard] = []
    for card in store.ordered_cards:
        if not is_card_eligible_for_state(card.jurisdiction, norm_state):
            continue

        best_sit_score = 0.0
        best_sit_text = card.situations.en[0]
        for sentence in card.situations.en + card.situations.hi:
            s_tokens = _tokenize(sentence)
            s_grams = _char_ngrams(sentence)
            tok_overlap = (
                len(q_tokens & s_tokens) / max(len(q_tokens | s_tokens), 1)
                if q_tokens
                else 0.0
            )
            gram_overlap = (
                len(q_grams & s_grams) / max(len(q_grams | s_grams), 1)
                if q_grams
                else 0.0
            )
            sim = 0.65 * tok_overlap + 0.35 * gram_overlap
            if sim > best_sit_score:
                best_sit_score = sim
                best_sit_text = sentence

        doc_text = f"{card.title.en} {card.source.act} {card.source.section} {card.plain.en}"
        d_tokens = _tokenize(doc_text)
        pas_overlap = len(q_tokens & d_tokens) / max(len(q_tokens), 1) if q_tokens else 0.0
        total = 0.7 * best_sit_score + 0.3 * pas_overlap

        scored.append(
            ScoredCard(
                card=card,
                score=total,
                sit_score=best_sit_score,
                pas_score=pas_overlap,
                matched_situation=best_sit_text,
            )
        )

    scored.sort(key=lambda item: item.score, reverse=True)
    return scored


def keyword_fallback_statutes(
    query_text: str,
    store: VectorStore,
    state: str,
    top_k: int = 3,
) -> list[StatuteReference]:
    if not store.statute_meta:
        return []
    q_tokens = _tokenize(query_text)
    if not q_tokens:
        return []
    norm_state = normalize_state_code(state)

    candidates: list[tuple[float, dict]] = []
    for chunk in store.statute_meta:
        if not is_card_eligible_for_state(chunk["jurisdiction"], norm_state):
            continue
        c_tokens = _tokenize(f"{chunk['act_name']} {chunk['heading']} {chunk['text'][:400]}")
        overlap = len(q_tokens & c_tokens) / max(len(q_tokens), 1)
        if overlap >= 0.25:
            candidates.append((overlap, chunk))

    candidates.sort(key=lambda x: x[0], reverse=True)
    refs: list[StatuteReference] = []
    seen: set[tuple[str, str]] = set()
    for score, chunk in candidates:
        key = (chunk["act_name"], chunk["section"])
        if key in seen:
            continue
        seen.add(key)
        refs.append(
            StatuteReference(
                chunk_id=chunk["chunk_id"],
                act_name=chunk["act_name"],
                section=chunk["section"],
                heading=chunk["heading"],
                jurisdiction=chunk["jurisdiction"],
                text=chunk["text"],
                official_url=chunk["official_url"],
                replaces=chunk.get("replaces"),
                effective_from=chunk.get("effective_from"),
                strength="strong" if score >= 0.5 else "possible",
            )
        )
        if len(refs) >= top_k:
            break
    return refs


def to_card_match_summary(
    card: LegalCard,
    strength: str,
    matched_situation: str,
) -> CardMatchSummary:
    return CardMatchSummary(
        card_id=card.id,
        category=card.category,
        jurisdiction=card.jurisdiction,
        title=card.title,
        strength=strength,  # type: ignore[arg-type]
        matched_situation=matched_situation,
        plain=card.plain,
        limits=card.limits,
        source_act=card.source.act,
        source_section=card.source.section,
        source_passage=card.source.passage,
        source_url=card.source.url,
        checked_on=card.status.checked_on,
        is_replaced_law_alert=card.status.is_replaced_law_alert,
        replaces=card.status.replaces,
        replaced_law_note=card.status.note,
        clarify_chips=card.clarify_chips,
    )


class RetrievalService:
    """Orchestrates validation, rules, two-layer Param 2 retrieval, abstention, and fallback."""

    def __init__(
        self,
        settings: Settings,
        store: VectorStore,
        embedder: Param2Embedder,
        safety_config: dict,
        clarify_rules: dict,
    ) -> None:
        self._settings = settings
        self._store = store
        self._embedder = embedder
        self._safety_config = safety_config
        self._clarify_rules = clarify_rules

    async def search(self, request: SearchRequest) -> SearchResponse:
        cleaned = validate_and_normalize_query(request.text)
        detected_lang = detect_script_language(cleaned, request.lang)
        norm_state = normalize_state_code(request.state)

        safety_alerts = check_safety_alerts(cleaned, self._safety_config)
        old_law_refs = detect_old_law_references(cleaned)

        norm_q = norm_query_text(cleaned)
        saved_vec = self._store.example_vectors.get(norm_q)

        retrieval_mode = "param2_live"
        is_saved = False
        threshold = self._settings.score_threshold
        strong_threshold = self._settings.strong_threshold
        q_vec: np.ndarray | None = None

        if saved_vec is not None:
            retrieval_mode = "saved_example"
            is_saved = True
            q_vec = saved_vec
        else:
            try:
                q_vec = await self._embedder.embed_query(cleaned)
            except EmbedderError as exc:
                logger.warning("param2_fallback_triggered reason=%s", type(exc).__name__)
                retrieval_mode = "keyword_fallback"

        if q_vec is not None:
            scored = score_vector_against_store(
                q_vec,
                self._store,
                state=norm_state,
                preferred_lang=preferred_card_lang(detected_lang),
                w_sit=self._settings.situation_weight,
                w_pas=self._settings.passage_weight,
            )
            top_category = (
                scored[0].card.category if (scored and scored[0].score >= threshold) else None
            )
            statute_refs = score_statutes_against_store(
                q_vec,
                self._store,
                state=norm_state,
                threshold=self._settings.statute_threshold,
                strong_threshold=self._settings.strong_threshold,
                top_k=3,
                allowed_acts=DOMAIN_ALLOWED_ACTS.get(top_category) if top_category else None,
            )
        else:
            scored = keyword_fallback_search(cleaned, self._store, state=norm_state)
            statute_refs = keyword_fallback_statutes(
                cleaned, self._store, state=norm_state, top_k=3
            )
            threshold = 0.14
            strong_threshold = 0.28

        # Layer 1 below threshold -> check Layer 2 statute_only vs honest no_match
        if not scored or scored[0].score < threshold:
            if statute_refs:
                return SearchResponse(
                    status="statute_only",
                    detected_lang=detected_lang,
                    state_applied=norm_state,
                    retrieval_mode=retrieval_mode,  # type: ignore[arg-type]
                    is_saved_result=is_saved,
                    safety_alerts=safety_alerts,
                    old_law_translations=old_law_refs,
                    results=[],
                    statute_references=statute_refs,
                    statute_only_notice=LocalizedText(
                        en=(
                            "No pre-written citizen Action Card matched closely, but these "
                            "official Indian statutory sections match your query. Call NALSA "
                            "Free Legal Aid on 15100 before taking legal steps."
                        ),
                        hi=(
                            "इस प्रश्न के लिए कोई तैयार नागरिक एक्शन कार्ड नहीं मिला, लेकिन ये "
                            "आधिकारिक भारतीय कानूनी धाराएं मेल खाती हैं। कार्रवाई से पहले "
                            "नालसा हेल्पलाइन 15100 पर सलाह लें।"
                        ),
                    ),
                    clarify_options=[],
                    no_match=None,
                )

            return SearchResponse(
                status="no_match",
                detected_lang=detected_lang,
                state_applied=norm_state,
                retrieval_mode=retrieval_mode,  # type: ignore[arg-type]
                is_saved_result=is_saved,
                safety_alerts=safety_alerts,
                old_law_translations=old_law_refs,
                results=[],
                statute_references=[],
                clarify_options=[],
                no_match=NoMatchGuidance(
                    message=LocalizedText(
                        en=(
                            "I could not find a reliable match in NyayaSetu's verified legal "
                            "cards or statutory index for this query. Please review the covered "
                            "topics or call NALSA Free Legal Aid on 15100."
                        ),
                        hi=(
                            "न्यायसेतु के सत्यापित कानूनी कार्ड्स या वैधानिक सूचकांक में इस प्रश्न "
                            "का सटीक मिलान नहीं मिला। कृपया उपलब्ध विषय देखें या निःशुल्क कानूनी "
                            "सहायता के लिए नालसा हेल्पलाइन 15100 पर कॉल करें।"
                        ),
                    ),
                    covered_topics=COVERED_TOPICS_SUMMARY,
                ),
            )

        top_score = scored[0].score
        min_keep = max(threshold * 0.88, top_score - 0.12)
        top_three = [scored[0]] + [
            item for item in scored[1:3] if item.score >= min_keep
        ]

        results = [
            to_card_match_summary(
                item.card,
                strength="strong" if item.score >= strong_threshold else "possible",
                matched_situation=item.matched_situation,
            )
            for item in top_three
        ]

        margin_close = (
            len(scored) >= 2 and (scored[0].score - scored[1].score) < self._settings.clarify_margin
        )
        candidate_chip_ids: list[str] = []
        if margin_close or top_three[0].card.clarify_chips:
            for item in top_three[:2]:
                candidate_chip_ids.extend(item.card.clarify_chips)
        clarify_options = build_clarify_options(candidate_chip_ids, self._clarify_rules)

        status = "needs_clarification" if (margin_close and clarify_options) else "matched"
        return SearchResponse(
            status=status,  # type: ignore[arg-type]
            detected_lang=detected_lang,
            state_applied=norm_state,
            retrieval_mode=retrieval_mode,  # type: ignore[arg-type]
            is_saved_result=is_saved,
            safety_alerts=safety_alerts,
            old_law_translations=old_law_refs,
            results=results,
            statute_references=statute_refs,
            clarify_options=clarify_options,
            no_match=None,
        )
