"""Async Param 2 Embedding API client (ONLY AI model in NyayaSetu)."""

from __future__ import annotations

import logging
import time

import httpx
import numpy as np

from app.config import Settings

logger = logging.getLogger("nyayasetu.embedder")


class EmbedderError(RuntimeError):
    """Raised when the Param 2 Embedding API fails or returns invalid data."""


def slice_and_normalize(vecs: np.ndarray, target_dim: int | None = None) -> np.ndarray:
    """Optionally slice Matryoshka dimensions and L2-normalize float32 vectors."""
    arr = np.asarray(vecs, dtype=np.float32)
    if arr.ndim == 1:
        arr = arr[np.newaxis, :]
    if target_dim is not None and 0 < target_dim < arr.shape[1]:
        arr = arr[:, :target_dim]
    norms = np.linalg.norm(arr, axis=-1, keepdims=True)
    return (arr / np.maximum(norms, 1e-12)).astype(np.float32)


class Param2Embedder:
    """Thin async client for BharatGen Param 2 Embedding (/v1/embeddings).

    Privacy guarantee: never logs input strings or query text.
    """

    def __init__(self, settings: Settings, client: httpx.AsyncClient | None = None) -> None:
        self._settings = settings
        self._owns_client = client is None
        self._client = client or httpx.AsyncClient(
            timeout=httpx.Timeout(
                connect=settings.embed_connect_timeout_s,
                read=settings.embed_read_timeout_s,
                write=5.0,
                pool=5.0,
            )
        )

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()

    def _prepare_input(self, text: str, *, is_query: bool) -> str:
        if is_query and self._settings.query_instruction:
            return f"{self._settings.query_instruction}{text}"
        return text

    async def embed_texts(
        self,
        texts: list[str],
        *,
        is_query: bool,
        target_dim: int | None = None,
    ) -> np.ndarray:
        if not self._settings.bharatgen_api_key:
            raise EmbedderError("BHARATGEN_API_KEY is not configured")
        if not texts:
            raise ValueError("texts must be non-empty")

        payload_inputs = [self._prepare_input(t, is_query=is_query) for t in texts]
        dim = target_dim if target_dim is not None else self._settings.embedding_dim

        last_exc: Exception | None = None
        for attempt in range(2):
            t0 = time.perf_counter()
            try:
                resp = await self._client.post(
                    self._settings.embeddings_endpoint,
                    headers={
                        "Authorization": f"Bearer {self._settings.bharatgen_api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": self._settings.bharatgen_model,
                        "input": payload_inputs,
                    },
                )
                latency_ms = (time.perf_counter() - t0) * 1000.0
                if resp.status_code == 200:
                    body = resp.json()
                    data = sorted(body["data"], key=lambda item: item["index"])
                    raw = np.array([item["embedding"] for item in data], dtype=np.float32)
                    logger.info(
                        "param2_embed_ok count=%d dim=%d latency_ms=%.1f",
                        len(texts),
                        raw.shape[1],
                        latency_ms,
                    )
                    return slice_and_normalize(raw, target_dim=dim)

                if resp.status_code >= 500 and attempt == 0:
                    logger.warning("param2_embed_retry status=%d", resp.status_code)
                    continue
                raise EmbedderError(f"Param 2 API HTTP {resp.status_code}")
            except (httpx.TimeoutException, httpx.TransportError) as exc:
                last_exc = exc
                if attempt == 0:
                    logger.warning("param2_embed_retry exc=%s", type(exc).__name__)
                    continue
                raise EmbedderError(f"Param 2 API transport error: {type(exc).__name__}") from exc

        raise EmbedderError(f"Param 2 API failed: {last_exc}")

    async def embed_query(self, text: str) -> np.ndarray:
        """Embed a single user query (returns 1D L2-normalized float32 vector)."""
        mat = await self.embed_texts([text], is_query=True)
        return mat[0]
