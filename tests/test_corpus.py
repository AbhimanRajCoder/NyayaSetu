"""Corpus integrity & train/eval separation tests against real repository data."""

from __future__ import annotations

import json
from pathlib import Path

from app.models.card import LegalCard

ROOT = Path(__file__).resolve().parent.parent


def norm_text(text: str) -> str:
    return " ".join(text.strip().lower().split())


def test_real_corpus_passes_strict_schema() -> None:
    raw = json.loads((ROOT / "data" / "cards.json").read_text(encoding="utf-8"))
    assert len(raw) == 90
    cards = [LegalCard.model_validate(item) for item in raw]
    assert len({c.id for c in cards}) == 90
    assert sum(1 for c in cards if c.jurisdiction == "MH") == 10
    assert sum(1 for c in cards if c.jurisdiction == "IN") == 80


def test_all_card_chips_exist_in_clarify_rules() -> None:
    cards = json.loads((ROOT / "data" / "cards.json").read_text(encoding="utf-8"))
    rules = json.loads((ROOT / "data" / "clarify_rules.json").read_text(encoding="utf-8"))["chips"]
    for card in cards:
        for chip_id in card.get("clarify_chips", []):
            assert chip_id in rules, f"{card['id']} references unknown chip {chip_id}"


def test_eval_queries_zero_overlap_with_situations() -> None:
    cards = json.loads((ROOT / "data" / "cards.json").read_text(encoding="utf-8"))
    eval_items = json.loads((ROOT / "data" / "eval_queries.json").read_text(encoding="utf-8"))
    assert len(eval_items) >= 60

    situations = {
        norm_text(s)
        for card in cards
        for s in card["situations"]["en"] + card["situations"]["hi"]
    }
    for item in eval_items:
        assert norm_text(item["text"]) not in situations, (
            f"Eval query {item['id']} overlaps with training situations"
        )
