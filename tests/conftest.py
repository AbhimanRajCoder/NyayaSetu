"""Shared fixtures for deterministic offline unit & API tests."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from app.config import Settings

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture()
def synthetic_env(tmp_path: Path) -> tuple[Settings, dict[str, np.ndarray]]:
    """Build a small 4-card hermetic corpus (including 1 MH card) + deterministic unit vectors."""
    real_cards = json.loads((ROOT / "data" / "cards.json").read_text(encoding="utf-8"))
    by_id = {c["id"]: c for c in real_cards}
    selected_ids = [
        "wage-delayed-salary",
        "wage-final-dues",
        "consumer-defective-goods",
        "rent-mh-deposit-not-returned",
    ]
    cards = [by_id[cid] for cid in selected_ids]

    cards_path = tmp_path / "cards.json"
    cards_path.write_text(json.dumps(cards, ensure_ascii=False), encoding="utf-8")

    # Orthogonal 8-dim basis vectors: card 0 -> e0, card 1 -> e1, card 2 -> e2, card 3 -> e3
    dim = 8
    basis = {cid: np.eye(dim, dtype=np.float32)[idx] for idx, cid in enumerate(selected_ids)}

    sit_vecs: list[np.ndarray] = []
    sit_meta: list[dict] = []
    pas_vecs: list[np.ndarray] = []
    pas_meta: list[dict] = []

    for card in cards:
        vec = basis[card["id"]]
        lang_groups = (("en", card["situations"]["en"]), ("hi", card["situations"]["hi"]))
        for lang_code, items in lang_groups:
            for idx, sentence in enumerate(items):
                sit_vecs.append(vec)
                sit_meta.append(
                    {
                        "card_id": card["id"],
                        "jurisdiction": card["jurisdiction"],
                        "lang": lang_code,
                        "idx": idx,
                        "text": sentence,
                    }
                )
        pas_vecs.append(vec)
        pas_meta.append(
            {
                "card_id": card["id"],
                "jurisdiction": card["jurisdiction"],
                "act": card["source"]["act"],
                "section": card["source"]["section"],
            }
        )

    ex_text = "My employer has not paid my salary for two months"
    ex_vecs = np.array([basis["wage-delayed-salary"]], dtype=np.float32)

    vectors_path = tmp_path / "vectors.npz"
    np.savez_compressed(
        vectors_path,
        sit_vectors=np.array(sit_vecs, dtype=np.float32),
        pas_vectors=np.array(pas_vecs, dtype=np.float32),
        example_vectors=ex_vecs,
    )

    meta_path = tmp_path / "vector_meta.json"
    meta_path.write_text(
        json.dumps(
            {
                "model": "param2-embedding",
                "raw_dim": dim,
                "situations": sit_meta,
                "passages": pas_meta,
                "examples": [
                    {
                        "id": "ex-1",
                        "norm_text": " ".join(ex_text.lower().split()),
                        "text": ex_text,
                        "lang": "en",
                        "state": "IN",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    settings = Settings(
        bharatgen_api_key="test-key-not-used",
        embedding_dim=dim,
        score_threshold=0.59,
        strong_threshold=0.70,
        statute_threshold=0.56,
        clarify_margin=0.05,
        cards_path=cards_path,
        vectors_path=vectors_path,
        vector_meta_path=meta_path,
        statute_vectors_path=tmp_path / "statute_vectors.npz",
        statute_meta_path=tmp_path / "statute_meta.json",
        crosswalk_path=ROOT / "data" / "law_crosswalk.json",
        clarify_rules_path=ROOT / "data" / "clarify_rules.json",
        safety_keywords_path=ROOT / "data" / "safety_keywords.json",
        example_queries_path=ROOT / "data" / "example_queries.json",
        feedback_path=tmp_path / "feedback.jsonl",
    )
    return settings, basis
