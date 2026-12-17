"""Pydantic schemas for Action Sheet, Deadline Check, and Notice Draft."""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

from app.models.card import AuthorityInfo, CardCategory, CardStatus, LocalizedText


class DeadlineCheckRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str = Field(..., min_length=2)
    incident_date: date


class DeadlineCheckResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str
    incident_date: date
    deadline_date: date | None = None
    days_remaining: int | None = None
    urgency_status: Literal["within_limit", "urgent_under_90_days", "expired", "no_fixed_limit"]
    rule_summary: LocalizedText
    disclaimer: LocalizedText


class NoticeDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str = Field(..., min_length=2)
    lang: Literal["en", "hi", "mr"] = "en"
    fields: dict[str, str] = Field(default_factory=dict)


class NoticeDraftResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str
    lang: Literal["en", "hi", "mr"]
    has_template: bool
    draft_text: str
    unfilled_placeholders: list[str] = Field(default_factory=list)


class ActionSheetRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str = Field(..., min_length=2)
    lang: Literal["en", "hi", "mr"] = "en"
    selected_chip_id: str | None = None
    incident_date: date | None = None


class ActionSheetResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str
    category: CardCategory
    jurisdiction: str
    lang: Literal["en", "hi", "mr"]
    title: str
    plain: str
    limits: str
    source_act: str
    source_section: str
    source_passage: str
    source_url: HttpUrl
    status: CardStatus
    evidence: list[str]
    steps: list[str]
    where_to_go: AuthorityInfo
    extra_chip_note: str | None = None
    deadline_check: DeadlineCheckResponse | None = None
    has_notice_template: bool = False
    share_path: str
