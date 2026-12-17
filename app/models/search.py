"""Pydantic request and response contracts for search & clarification endpoints."""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

from app.models.card import CardCategory, LocalizedText

# All 22 Eighth Schedule Indian languages supported by Param 2 Embedding + English
QueryLanguageCode = Literal[
    "auto",
    "en",
    "hi",
    "as",
    "bn",
    "brx",
    "doi",
    "gu",
    "kn",
    "ks",
    "kok",
    "mai",
    "ml",
    "mni",
    "mr",
    "ne",
    "or",
    "pa",
    "sa",
    "sat",
    "sd",
    "ta",
    "te",
    "ur",
]
DetectedLanguageCode = Literal[
    "en",
    "hi",
    "as",
    "bn",
    "brx",
    "doi",
    "gu",
    "kn",
    "ks",
    "kok",
    "mai",
    "ml",
    "mni",
    "mr",
    "ne",
    "or",
    "pa",
    "sa",
    "sat",
    "sd",
    "ta",
    "te",
    "ur",
]


class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    text: str = Field(..., description="Everyday problem description (10 to 1,000 characters).")
    lang: QueryLanguageCode = "auto"
    state: str = Field(
        default="IN",
        description="Two-letter Indian state code (e.g. 'MH', 'DL', 'KA') or 'IN' / 'ALL'.",
    )


class SafetyAlert(BaseModel):
    model_config = ConfigDict(extra="forbid")

    triggered: bool
    kind: Literal["immediate_danger", "cyber_golden_hour"]
    helplines: list[str]
    message: LocalizedText


class OldLawReference(BaseModel):
    model_config = ConfigDict(extra="forbid")

    legacy_citation: str
    current_law: str
    effective_from: str
    note: LocalizedText


class ClarifyChipOption(BaseModel):
    model_config = ConfigDict(extra="forbid")

    chip_id: str
    group: str
    label: LocalizedText


class CardMatchSummary(BaseModel):
    model_config = ConfigDict(extra="forbid")

    card_id: str
    category: CardCategory
    jurisdiction: str
    title: LocalizedText
    strength: Literal["strong", "possible"]
    matched_situation: str
    plain: LocalizedText
    limits: LocalizedText
    source_act: str
    source_section: str
    source_passage: str
    source_url: HttpUrl
    checked_on: date
    is_replaced_law_alert: bool
    replaces: str | None = None
    replaced_law_note: LocalizedText | None = None
    clarify_chips: list[str] = Field(default_factory=list)


class StatuteReference(BaseModel):
    model_config = ConfigDict(extra="forbid")

    chunk_id: str
    act_name: str
    section: str
    heading: str
    jurisdiction: str
    text: str
    official_url: HttpUrl
    replaces: str | None = None
    effective_from: str | None = None
    strength: Literal["strong", "possible"]


class NoMatchGuidance(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: LocalizedText
    covered_topics: list[str]
    legal_aid_helpline: str = "15100"
    legal_aid_name: str = "NALSA Free Legal Aid"


class SearchResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["matched", "needs_clarification", "statute_only", "no_match"]
    detected_lang: DetectedLanguageCode
    state_applied: str
    retrieval_mode: Literal["param2_live", "saved_example", "keyword_fallback"]
    is_saved_result: bool = False
    safety_alerts: list[SafetyAlert] = Field(default_factory=list)
    old_law_translations: list[OldLawReference] = Field(default_factory=list)
    results: list[CardMatchSummary] = Field(default_factory=list)
    statute_references: list[StatuteReference] = Field(default_factory=list)
    statute_only_notice: LocalizedText | None = None
    clarify_options: list[ClarifyChipOption] = Field(default_factory=list)
    no_match: NoMatchGuidance | None = None


class ClarifyRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    candidate_card_ids: list[str] = Field(..., min_length=1, max_length=10)
    selected_chip_id: str = Field(..., min_length=2, max_length=64)
    lang: DetectedLanguageCode = "en"
    state: str = "IN"


class ClarifyResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    selected_chip_id: str
    ordered_card_ids: list[str]
    extra_note: LocalizedText | None = None
    extra_steps: list[str] = Field(default_factory=list)
    cards: list[CardMatchSummary]
