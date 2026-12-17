"""In-memory NumPy vector store loaded once at FastAPI startup (Layer 1 + Layer 2)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from app.config import Settings
from app.models.card import LegalCard
from app.services.embedder import slice_and_normalize


def norm_query_text(text: str) -> str:
    return " ".join(text.strip().lower().split())


@dataclass
class VectorStore:
    cards_by_id: dict[str, LegalCard]
    ordered_cards: list[LegalCard]
    sit_vectors: np.ndarray
    pas_vectors: np.ndarray
    sit_meta: list[dict]
    pas_meta: list[dict]
    example_vectors: dict[str, np.ndarray]
    raw_dim: int
    active_dim: int
    statute_vectors: np.ndarray | None = None
    statute_meta: list[dict] = field(default_factory=list)

    @classmethod
    def load(
        cls,
        cards_path: Path,
        vectors_path: Path,
        vector_meta_path: Path,
        target_dim: int | None = None,
        statute_vectors_path: Path | None = None,
        statute_meta_path: Path | None = None,
    ) -> VectorStore:
        raw_cards = json.loads(cards_path.read_text(encoding="utf-8"))
        ordered_cards = [LegalCard.model_validate(item) for item in raw_cards]
        cards_by_id = {card.id: card for card in ordered_cards}

        meta = json.loads(vector_meta_path.read_text(encoding="utf-8"))
        npz = np.load(vectors_path)

        sit_raw = npz["sit_vectors"].astype(np.float32)
        pas_raw = npz["pas_vectors"].astype(np.float32)
        ex_raw = npz["example_vectors"].astype(np.float32) if "example_vectors" in npz else None

        raw_dim = int(sit_raw.shape[1])
        sit_vectors = slice_and_normalize(sit_raw, target_dim=target_dim)
        pas_vectors = slice_and_normalize(pas_raw, target_dim=target_dim)

        example_vectors: dict[str, np.ndarray] = {}
        if ex_raw is not None and len(ex_raw) > 0:
            ex_norm = slice_and_normalize(ex_raw, target_dim=target_dim)
            for idx, ex_info in enumerate(meta.get("examples", [])):
                example_vectors[norm_query_text(ex_info["text"])] = ex_norm[idx]

        statute_vectors: np.ndarray | None = None
        statute_meta: list[dict] = []
        if (
            statute_vectors_path is not None
            and statute_meta_path is not None
            and statute_vectors_path.exists()
            and statute_meta_path.exists()
        ):
            st_npz = np.load(statute_vectors_path)
            st_raw = st_npz["statute_vectors"].astype(np.float32)
            statute_vectors = slice_and_normalize(st_raw, target_dim=target_dim)
            statute_meta = json.loads(statute_meta_path.read_text(encoding="utf-8"))["chunks"]

        return cls(
            cards_by_id=cards_by_id,
            ordered_cards=ordered_cards,
            sit_vectors=sit_vectors,
            pas_vectors=pas_vectors,
            sit_meta=meta["situations"],
            pas_meta=meta["passages"],
            example_vectors=example_vectors,
            raw_dim=raw_dim,
            active_dim=int(sit_vectors.shape[1]),
            statute_vectors=statute_vectors,
            statute_meta=statute_meta,
        )

    @classmethod
    def from_settings(cls, settings: Settings) -> VectorStore:
        return cls.load(
            cards_path=settings.cards_path,
            vectors_path=settings.vectors_path,
            vector_meta_path=settings.vector_meta_path,
            target_dim=settings.embedding_dim,
            statute_vectors_path=settings.statute_vectors_path,
            statute_meta_path=settings.statute_meta_path,
        )
