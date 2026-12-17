"""Action Sheet, Deadline Check, and Notice Draft endpoints."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.api.deps import ContainerDep
from app.models.action_sheet import (
    ActionSheetRequest,
    ActionSheetResponse,
    DeadlineCheckRequest,
    DeadlineCheckResponse,
    NoticeDraftRequest,
    NoticeDraftResponse,
)
from app.services.action_sheet import (
    build_action_sheet,
    compute_deadline,
    render_notice_draft,
)

router = APIRouter(prefix="/api/v1", tags=["action-sheet"])


@router.post("/action-sheet", response_model=ActionSheetResponse)
def get_action_sheet(
    payload: ActionSheetRequest,
    container: ContainerDep,
) -> ActionSheetResponse:
    card = container.store.cards_by_id.get(payload.card_id)
    if not card:
        raise HTTPException(status_code=404, detail=f"Card '{payload.card_id}' not found")
    return build_action_sheet(
        card=card,
        lang=payload.lang,
        selected_chip_id=payload.selected_chip_id,
        incident_date=payload.incident_date,
        clarify_rules=container.clarify_rules,
    )


@router.post("/deadline-check", response_model=DeadlineCheckResponse)
def check_deadline(
    payload: DeadlineCheckRequest,
    container: ContainerDep,
) -> DeadlineCheckResponse:
    card = container.store.cards_by_id.get(payload.card_id)
    if not card:
        raise HTTPException(status_code=404, detail=f"Card '{payload.card_id}' not found")
    return compute_deadline(card=card, incident_date=payload.incident_date)


@router.post("/notice-draft", response_model=NoticeDraftResponse)
def draft_notice(
    payload: NoticeDraftRequest,
    container: ContainerDep,
) -> NoticeDraftResponse:
    card = container.store.cards_by_id.get(payload.card_id)
    if not card:
        raise HTTPException(status_code=404, detail=f"Card '{payload.card_id}' not found")
    return render_notice_draft(card=card, lang=payload.lang, fields=payload.fields)
