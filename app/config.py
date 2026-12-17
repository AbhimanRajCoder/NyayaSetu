"""Application settings loaded from environment / .env."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Central configuration for the NyayaSetu FastAPI backend."""

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # BharatGen Param 2 Embedding API (ONLY AI model allowed)
    bharatgen_api_key: str = ""
    bharatgen_base_url: str = "https://api-3cf4b59f.bharatgen.com/v1"
    bharatgen_model: str = "param2-embedding"
    query_instruction: str = "Retrieve text based on user query. "

    # Vector & retrieval parameters (calibrated in Phase 6)
    embedding_dim: int = 2048
    score_threshold: float = 0.59
    strong_threshold: float = 0.68
    statute_threshold: float = 0.60
    clarify_margin: float = 0.05
    situation_weight: float = 0.7
    passage_weight: float = 0.3

    # HTTP client timings
    embed_connect_timeout_s: float = 3.0
    embed_read_timeout_s: float = 8.0

    # Data paths
    cards_path: Path = BASE_DIR / "data" / "cards.json"
    vectors_path: Path = BASE_DIR / "data" / "vectors.npz"
    vector_meta_path: Path = BASE_DIR / "data" / "vector_meta.json"
    statute_vectors_path: Path = BASE_DIR / "data" / "statute_vectors.npz"
    statute_meta_path: Path = BASE_DIR / "data" / "statute_meta.json"
    crosswalk_path: Path = BASE_DIR / "data" / "law_crosswalk.json"
    clarify_rules_path: Path = BASE_DIR / "data" / "clarify_rules.json"
    safety_keywords_path: Path = BASE_DIR / "data" / "safety_keywords.json"
    example_queries_path: Path = BASE_DIR / "data" / "example_queries.json"
    feedback_path: Path = BASE_DIR / "data" / "feedback.jsonl"

    # Server config
    app_env: str = "development"
    allowed_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    @property
    def embeddings_endpoint(self) -> str:
        return f"{self.bharatgen_base_url.rstrip('/')}/embeddings"

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
