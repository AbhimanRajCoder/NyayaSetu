"""Legal Card & Legacy-to-New Law Crosswalk endpoints."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query

from app.api.deps import ContainerDep
from app.models.card import CardCategory, LegalCard
from app.services.rules import is_card_eligible_for_state

router = APIRouter(prefix="/api/v1", tags=["cards"])


@router.get("/cards", response_model=list[LegalCard])
def list_cards(
    container: ContainerDep,
    category: CardCategory | None = None,
    state: str = Query(default="IN"),
) -> list[LegalCard]:
    cards = container.store.ordered_cards
    return [
        c
        for c in cards
        if is_card_eligible_for_state(c.jurisdiction, state)
        and (category is None or c.category == category)
    ]


@router.get("/cards/{card_id}", response_model=LegalCard)
def get_card(
    card_id: str,
    container: ContainerDep,
) -> LegalCard:
    card = container.store.cards_by_id.get(card_id)
    if not card:
        raise HTTPException(status_code=404, detail=f"Card '{card_id}' not found")
    return card


@router.get("/crosswalk")
def get_law_crosswalk(
    container: ContainerDep,
    q: str | None = Query(
        default=None,
        description="Search old/new section or Act (e.g. '420', '125', 'IPC', 'Wages').",
    ),
) -> dict:
    """Deterministic lookup mapping legacy IPC/CrPC/IEA/Wages laws to current enactments."""
    entries = container.crosswalk_entries
    if not q or not q.strip():
        return {"count": len(entries), "items": entries}

    needle = q.strip().lower()
    matched = [
        item
        for item in entries
        if any(
            needle in str(item.get(k, "")).lower()
            for k in ("old_act", "old_section", "new_act", "new_section", "topic")
        )
    ]
    return {"count": len(matched), "items": matched}
