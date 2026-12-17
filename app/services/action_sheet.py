"""Action Sheet builder, Deadline Arithmetic (USP #8), and Notice Draft template engine."""

from __future__ import annotations

import calendar
import re
from datetime import date, timedelta
from typing import Literal

from app.models.action_sheet import (
    ActionSheetResponse,
    DeadlineCheckResponse,
    NoticeDraftResponse,
)
from app.models.card import LegalCard, LocalizedText
from app.services.rules import apply_clarification_chip

_PLACEHOLDER_RE = re.compile(r"\[([^\[\]]+)\]")


def _add_years_safe(start: date, years: float) -> date:
    whole_years = int(years)
    extra_days = round((years - whole_years) * 365)
    target_year = start.year + whole_years
    last_day = calendar.monthrange(target_year, start.month)[1]
    base = date(target_year, start.month, min(start.day, last_day))
    return base + timedelta(days=extra_days)


def _pick_lang(localized: LocalizedText, lang: Literal["en", "hi", "mr"]) -> str:
    if lang == "mr" and localized.mr:
        return localized.mr
    if lang in ("hi", "mr"):
        return localized.hi
    return localized.en


def compute_deadline(
    card: LegalCard,
    incident_date: date,
    today: date | None = None,
) -> DeadlineCheckResponse:
    """Deterministic limitation / notice deadline arithmetic (zero AI)."""
    ref_today = today or date.today()
    disclaimer = LocalizedText(
        en=(
            "Estimated statutory limit based on the date entered. Actual limitation can vary "
            "with acknowledgment, continuing breach, or court condonation rules."
        ),
        hi=(
            "यह अनुमानित समयसीमा आपके द्वारा दी गई तारीख पर आधारित है। वास्तविक सीमा "
            "दस्तावेजों, लगातार उल्लंघन या अदालत द्वारा देरी माफी पर निर्भर कर सकती है।"
        ),
    )

    if card.time_limit_days is not None:
        deadline = incident_date + timedelta(days=card.time_limit_days)
        rule_en = (
            card.time_limit_note.en
            if card.time_limit_note
            else (
                f"Statutory action window is {card.time_limit_days} days "
                "from the incident/notice date."
            )
        )
        rule_hi = (
            card.time_limit_note.hi
            if card.time_limit_note
            else f"वैधानिक समयसीमा घटना/सूचना की तारीख से {card.time_limit_days} दिन है।"
        )
    elif card.time_limit_years is not None:
        deadline = _add_years_safe(incident_date, card.time_limit_years)
        years_str = (
            str(int(card.time_limit_years))
            if card.time_limit_years.is_integer()
            else str(card.time_limit_years)
        )
        rule_en = (
            card.time_limit_note.en
            if card.time_limit_note
            else f"General statutory limitation under {card.source.act} is {years_str} year(s)."
        )
        rule_hi = (
            card.time_limit_note.hi
            if card.time_limit_note
            else f"{card.source.act} के तहत सामान्य वैधानिक समयसीमा {years_str} वर्ष है।"
        )
    else:
        return DeadlineCheckResponse(
            card_id=card.id,
            incident_date=incident_date,
            deadline_date=None,
            days_remaining=None,
            urgency_status="no_fixed_limit",
            rule_summary=LocalizedText(
                en=(
                    "No single fixed filing countdown applies; urgent criminal/safety matters "
                    "should be reported immediately."
                ),
                hi=(
                    "इस विषय में कोई एक निश्चित दिन सीमा नहीं है; तत्काल सुरक्षा या आपराधिक मामलों "
                    "की रिपोर्ट तुरंत करें।"
                ),
            ),
            disclaimer=disclaimer,
        )

    days_remaining = (deadline - ref_today).days
    if days_remaining < 0:
        urgency: Literal["within_limit", "urgent_under_90_days", "expired", "no_fixed_limit"] = (
            "expired"
        )
    elif days_remaining <= 90:
        urgency = "urgent_under_90_days"
    else:
        urgency = "within_limit"

    return DeadlineCheckResponse(
        card_id=card.id,
        incident_date=incident_date,
        deadline_date=deadline,
        days_remaining=days_remaining,
        urgency_status=urgency,
        rule_summary=LocalizedText(en=rule_en, hi=rule_hi),
        disclaimer=disclaimer,
    )


def render_notice_draft(
    card: LegalCard,
    lang: Literal["en", "hi", "mr"],
    fields: dict[str, str],
) -> NoticeDraftResponse:
    """Fill [Placeholder] blanks in a pre-reviewed notice template (pure string substitution)."""
    if not card.notice_template:
        fallback = (
            f"Subject: Formal Written Request regarding {_pick_lang(card.title, lang)}\n\n"
            f"To [Recipient Name],\n\n"
            f"Reference: {card.source.act} ({card.source.section}).\n"
            f"Please resolve this matter within [Days, e.g. 7] days.\n\n"
            f"Sincerely,\n[Your Name]\n[Date]"
        )
        template_text = fallback
        has_template = False
    else:
        template_text = _pick_lang(card.notice_template, lang)
        has_template = True

    normalized_fields = {k.strip().lower(): v.strip() for k, v in fields.items() if v.strip()}
    unfilled: list[str] = []

    def _replace(match: re.Match[str]) -> str:
        key = match.group(1)
        val = normalized_fields.get(key.strip().lower())
        if val is not None:
            return val
        if key not in unfilled:
            unfilled.append(key)
        return match.group(0)

    draft = _PLACEHOLDER_RE.sub(_replace, template_text)
    return NoticeDraftResponse(
        card_id=card.id,
        lang=lang,
        has_template=has_template,
        draft_text=draft,
        unfilled_placeholders=unfilled,
    )


def build_action_sheet(
    card: LegalCard,
    lang: Literal["en", "hi", "mr"],
    selected_chip_id: str | None,
    incident_date: date | None,
    clarify_rules: dict,
) -> ActionSheetResponse:
    evidence = (
        card.evidence.mr
        if lang == "mr" and card.evidence.mr
        else (card.evidence.hi if lang in ("hi", "mr") else card.evidence.en)
    )
    steps = list(
        card.steps.mr
        if lang == "mr" and card.steps.mr
        else (card.steps.hi if lang in ("hi", "mr") else card.steps.en)
    )
    where_to_go = (
        card.where_to_go.mr
        if lang == "mr" and card.where_to_go.mr
        else (card.where_to_go.hi if lang in ("hi", "mr") else card.where_to_go.en)
    )

    extra_chip_note: str | None = None
    if selected_chip_id:
        _, note_obj, extra_steps_map = apply_clarification_chip(
            [card], selected_chip_id, clarify_rules
        )
        if note_obj:
            extra_chip_note = _pick_lang(note_obj, lang)
        chip_steps = extra_steps_map.get("hi" if lang in ("hi", "mr") else "en", [])
        steps.extend(chip_steps)

    deadline_res = compute_deadline(card, incident_date) if incident_date else None
    share_path = f"/card/{card.id}?lang={lang}"
    if selected_chip_id:
        share_path += f"&chip={selected_chip_id}"

    return ActionSheetResponse(
        card_id=card.id,
        category=card.category,
        jurisdiction=card.jurisdiction,
        lang=lang,
        title=_pick_lang(card.title, lang),
        plain=_pick_lang(card.plain, lang),
        limits=_pick_lang(card.limits, lang),
        source_act=card.source.act,
        source_section=card.source.section,
        source_passage=card.source.passage,
        source_url=card.source.url,
        status=card.status,
        evidence=evidence,
        steps=steps,
        where_to_go=where_to_go,
        extra_chip_note=extra_chip_note,
        deadline_check=deadline_res,
        has_notice_template=card.notice_template is not None,
        share_path=share_path,
    )
