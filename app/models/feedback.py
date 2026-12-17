"""Pydantic schemas for anonymous card feedback (Requirement F10 — zero query text)."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class FeedbackRequest(BaseModel):
    # Strictly forbid extra fields so query text can never be submitted or persisted.
    model_config = ConfigDict(extra="forbid")

    card_id: str = Field(..., min_length=2, max_length=100)
    helpful: bool
    lang: Literal["en", "hi", "mr"] | None = None


class FeedbackResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    recorded: bool
    card_id: str
    helpful: bool
    recorded_at: datetime
