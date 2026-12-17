"""Search and deterministic clarification endpoints."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.api.deps import ContainerDep
from app.models.search import (
    ClarifyRequest,
    ClarifyResponse,
    SearchRequest,
    SearchResponse,
)
from app.services.retrieval import to_card_match_summary
from app.services.rules import (
    QueryValidationError,
    apply_clarification_chip,
    is_card_eligible_for_state,
    preferred_card_lang,
)

router = APIRouter(prefix="/api/v1", tags=["search"])


@router.post("/search", response_model=SearchResponse)
async def search_legal_cards(
    payload: SearchRequest,
    container: ContainerDep,
) -> SearchResponse:
    """Match everyday problem text to verified Legal Cards using Param 2 Embedding."""
    try:
        return await container.retrieval.search(payload)
    except QueryValidationError as exc:
        raise HTTPException(
            status_code=422,
            detail={
                "code": exc.code,
                "message": {"en": exc.en, "hi": exc.hi},
            },
        ) from exc


@router.post("/clarify", response_model=ClarifyResponse)
def clarify_results(
    payload: ClarifyRequest,
    container: ContainerDep,
) -> ClarifyResponse:
    """Deterministically re-rank candidate cards after a clarification chip tap (zero AI calls)."""
    candidates = []
    for cid in payload.candidate_card_ids:
        card = container.store.cards_by_id.get(cid)
        if card and is_card_eligible_for_state(card.jurisdiction, payload.state):
            candidates.append(card)

    if not candidates:
        raise HTTPException(status_code=404, detail="No valid candidate cards found")

    reordered, extra_note, extra_steps_map = apply_clarification_chip(
        candidates, payload.selected_chip_id, container.clarify_rules
    )
    lang_key = preferred_card_lang(payload.lang)
    extra_steps = extra_steps_map.get(lang_key, [])

    summaries = [
        to_card_match_summary(
            card,
            strength="strong" if idx == 0 else "possible",
            matched_situation=(
                card.situations.hi[0] if lang_key == "hi" else card.situations.en[0]
            ),
        )
        for idx, card in enumerate(reordered)
    ]

    return ClarifyResponse(
        selected_chip_id=payload.selected_chip_id,
        ordered_card_ids=[c.id for c in reordered],
        extra_note=extra_note,
        extra_steps=extra_steps,
        cards=summaries,
    )
