"""Strict Pydantic v2 schemas for Legal Cards (Requirement F7 + USP #5)."""

from __future__ import annotations

from datetime import date
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator


class CardCategory(StrEnum):
    WAGES = "wages"
    CONSUMER = "consumer"
    CYBER = "cyber"
    POLICE = "police"
    CRIMINAL = "criminal"
    CHEQUE_MONEY = "cheque_money"
    RTI = "rti"
    FAMILY_WOMEN = "family_women"
    RENT = "rent"


class LocalizedText(BaseModel):
    model_config = ConfigDict(extra="forbid")

    en: str = Field(..., min_length=3)
    hi: str = Field(..., min_length=3)
    mr: str | None = None


class LocalizedList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    en: list[str] = Field(..., min_length=1)
    hi: list[str] = Field(..., min_length=1)
    mr: list[str] | None = None


class LocalizedSituations(BaseModel):
    model_config = ConfigDict(extra="forbid")

    en: list[str] = Field(..., min_length=8)
    hi: list[str] = Field(..., min_length=8)
    mr: list[str] | None = None

    @field_validator("en", "hi")
    @classmethod
    def check_non_empty_strings(cls, items: list[str]) -> list[str]:
        cleaned = [item.strip() for item in items if item.strip()]
        if len(cleaned) < 8:
            raise ValueError("Each language must contain at least 8 non-empty situation sentences")
        return cleaned


class CardSource(BaseModel):
    model_config = ConfigDict(extra="forbid")

    act: str = Field(..., min_length=3)
    section: str = Field(..., min_length=2)
    passage: str = Field(..., min_length=20)
    url: HttpUrl


class CardStatus(BaseModel):
    model_config = ConfigDict(extra="forbid")

    is_replaced_law_alert: bool = False
    replaces: str | None = None
    effective_from: date | None = None
    checked_on: date
    reviewed_by: str = Field(..., min_length=2)
    note: LocalizedText | None = None


class AuthorityInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    authority: str = Field(..., min_length=3)
    helpline: str = Field(..., min_length=3)
    url: HttpUrl | None = None


class LocalizedAuthority(BaseModel):
    model_config = ConfigDict(extra="forbid")

    en: AuthorityInfo
    hi: AuthorityInfo
    mr: AuthorityInfo | None = None


class LegalCard(BaseModel):
    """Canonical schema for a reviewed NyayaSetu Legal Card."""

    model_config = ConfigDict(extra="forbid")

    id: str = Field(..., pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    category: CardCategory
    jurisdiction: str = Field(..., pattern=r"^(IN|MH|DL|KA|UP|TN|GJ|WB|RJ|TG|KL)$")
    title: LocalizedText
    situations: LocalizedSituations
    source: CardSource
    plain: LocalizedText
    limits: LocalizedText
    status: CardStatus
    evidence: LocalizedList
    steps: LocalizedList
    where_to_go: LocalizedAuthority
    time_limit_years: float | None = Field(default=None, gt=0)
    time_limit_days: int | None = Field(default=None, gt=0)
    time_limit_note: LocalizedText | None = None
    clarify_chips: list[str] = Field(default_factory=list)
    notice_template: LocalizedText | None = None
