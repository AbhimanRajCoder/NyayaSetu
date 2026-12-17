"""Anonymous card usefulness feedback endpoint (Requirement F10)."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.api.deps import ContainerDep
from app.models.feedback import FeedbackRequest, FeedbackResponse

router = APIRouter(prefix="/api/v1", tags=["feedback"])


@router.post("/feedback", response_model=FeedbackResponse)
def submit_feedback(
    payload: FeedbackRequest,
    container: ContainerDep,
) -> FeedbackResponse:
    if payload.card_id not in container.store.cards_by_id:
        raise HTTPException(status_code=404, detail=f"Card '{payload.card_id}' not found")
    return container.feedback_store.record(payload)
