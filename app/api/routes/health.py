"""Health and metadata endpoints."""

from __future__ import annotations

from fastapi import APIRouter

from app.api.deps import ContainerDep
from app.services.retrieval import COVERED_TOPICS_SUMMARY
from app.services.rules import SUPPORTED_LANGUAGES

router = APIRouter(tags=["health-meta"])

SUPPORTED_STATES = [
    {"code": "IN", "name": "All India (Pan-India Central Laws)"},
    {"code": "MH", "name": "Maharashtra (includes Maharashtra Rent Control Act, 1999)"},
    {"code": "DL", "name": "Delhi"},
    {"code": "KA", "name": "Karnataka"},
    {"code": "UP", "name": "Uttar Pradesh"},
    {"code": "TN", "name": "Tamil Nadu"},
    {"code": "GJ", "name": "Gujarat"},
    {"code": "WB", "name": "West Bengal"},
    {"code": "RJ", "name": "Rajasthan"},
    {"code": "TG", "name": "Telangana"},
    {"code": "KL", "name": "Kerala"},
]


@router.get("/health")
def health(container: ContainerDep) -> dict:
    return {
        "status": "ok",
        "model": container.settings.bharatgen_model,
        "api_key_configured": bool(container.settings.bharatgen_api_key),
        "cards_loaded": len(container.store.ordered_cards),
        "situations_indexed": int(container.store.sit_vectors.shape[0]),
        "passages_indexed": int(container.store.pas_vectors.shape[0]),
        "statute_sections_indexed": (
            int(container.store.statute_vectors.shape[0])
            if container.store.statute_vectors is not None
            else 0
        ),
        "examples_cached": len(container.store.example_vectors),
        "vector_dim": container.store.active_dim,
        "raw_dim": container.store.raw_dim,
    }


@router.get("/api/v1/meta")
def metadata(container: ContainerDep) -> dict:
    return {
        "product": "NyayaSetu",
        "ai_model": container.settings.bharatgen_model,
        "languages": SUPPORTED_LANGUAGES,
        "states": SUPPORTED_STATES,
        "covered_topics": COVERED_TOPICS_SUMMARY,
        "example_queries": container.example_queries,
        "emergency_helplines": {
            "emergency": "112",
            "women": "181",
            "childline": "1098",
            "cyber_fraud": "1930",
            "consumer": "1915",
            "legal_aid": "15100",
            "senior_citizens": "14567",
        },
    }
