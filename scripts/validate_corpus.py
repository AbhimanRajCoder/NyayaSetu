"""Validate domain Legal Card files, check invariants, and compile data/cards.json."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.models.card import LegalCard  # noqa: E402

DOMAINS_DIR = ROOT / "data" / "domains"
CARDS_OUT = ROOT / "data" / "cards.json"
EVAL_PATH = ROOT / "data" / "eval_queries.json"
EXAMPLES_PATH = ROOT / "data" / "example_queries.json"


def norm_text(text: str) -> str:
    return " ".join(text.strip().lower().split())


def main() -> int:
    domain_files = sorted(DOMAINS_DIR.glob("*.json"))
    if not domain_files:
        print(f"ERROR: No domain files found in {DOMAINS_DIR}", file=sys.stderr)
        return 1

    cards: list[LegalCard] = []
    seen_ids: set[str] = set()
    situation_to_card: dict[str, str] = {}
    errors: list[str] = []

    for path in domain_files:
        raw_items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw_items, list):
            errors.append(f"{path.name}: expected a JSON list")
            continue
        for idx, raw_card in enumerate(raw_items):
            try:
                card = LegalCard.model_validate(raw_card)
            except Exception as exc:
                errors.append(f"{path.name}[{idx}] ({raw_card.get('id', '?')}): {exc}")
                continue

            if card.id in seen_ids:
                errors.append(f"Duplicate card id: {card.id}")
            seen_ids.add(card.id)

            for lang_items in (card.situations.en, card.situations.hi):
                for s in lang_items:
                    ns = norm_text(s)
                    if ns in situation_to_card:
                        errors.append(
                            f"Duplicate situation between {situation_to_card[ns]} "
                            f"and {card.id}: {s!r}"
                        )
                    situation_to_card[ns] = card.id

            cards.append(card)

    if EXAMPLES_PATH.exists():
        examples = json.loads(EXAMPLES_PATH.read_text(encoding="utf-8"))
        for ex in examples:
            if norm_text(ex["text"]) in situation_to_card:
                print(
                    f"NOTE: example query {ex['id']} matches a situation in "
                    f"{situation_to_card[norm_text(ex['text'])]}"
                )

    if EVAL_PATH.exists():
        eval_items = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
        for item in eval_items:
            nt = norm_text(item["text"])
            if nt in situation_to_card:
                errors.append(
                    f"Eval leak! Query {item.get('id', '?')} duplicates situation in "
                    f"{situation_to_card[nt]}: {item['text']!r}"
                )

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    # Write compiled canonical cards.json
    compiled = [card.model_dump(mode="json") for card in cards]
    CARDS_OUT.write_text(
        json.dumps(compiled, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    cat_counts = Counter(card.category.value for card in cards)
    jur_counts = Counter(card.jurisdiction for card in cards)
    total_en_sit = sum(len(c.situations.en) for c in cards)
    total_hi_sit = sum(len(c.situations.hi) for c in cards)
    replaced_count = sum(1 for c in cards if c.status.is_replaced_law_alert)

    print(f"Compiled {len(cards)} validated Legal Cards -> {CARDS_OUT.relative_to(ROOT)}")
    print(f"Categories ({len(cat_counts)}): {dict(cat_counts)}")
    print(f"Jurisdictions: {dict(jur_counts)}")
    print(
        f"Situations: {total_en_sit} EN + {total_hi_sit} HI/Hinglish = "
        f"{total_en_sit + total_hi_sit} total"
    )
    print(f"Passages: {len(cards)} | Replaced-law alerts: {replaced_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
