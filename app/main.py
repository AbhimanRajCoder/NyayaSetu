"""NyayaSetu FastAPI application entrypoint."""

from __future__ import annotations

import json
import logging
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.api.deps import AppContainer
from app.api.routes import action_sheet, cards, feedback, health, search
from app.config import Settings, get_settings
from app.services.embedder import Param2Embedder
from app.services.feedback_store import FeedbackStore
from app.services.retrieval import RetrievalService
from app.services.rules import load_clarify_rules, load_safety_keywords
from app.services.vector_store import VectorStore

logger = logging.getLogger("nyayasetu.api")


def create_app(
    settings: Settings | None = None,
    *,
    custom_embedder: Param2Embedder | None = None,
) -> FastAPI:
    cfg = settings or get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        store = VectorStore.from_settings(cfg)
        safety_config = load_safety_keywords(cfg.safety_keywords_path)
        clarify_rules = load_clarify_rules(cfg.clarify_rules_path)
        example_queries = (
            json.loads(cfg.example_queries_path.read_text(encoding="utf-8"))
            if cfg.example_queries_path.exists()
            else []
        )
        crosswalk_entries = (
            json.loads(cfg.crosswalk_path.read_text(encoding="utf-8"))
            if cfg.crosswalk_path.exists()
            else []
        )

        http_client: httpx.AsyncClient | None = None
        if custom_embedder is None:
            http_client = httpx.AsyncClient(
                timeout=httpx.Timeout(
                    connect=cfg.embed_connect_timeout_s,
                    read=cfg.embed_read_timeout_s,
                    write=5.0,
                    pool=5.0,
                )
            )
            embedder = Param2Embedder(cfg, client=http_client)
        else:
            embedder = custom_embedder

        retrieval = RetrievalService(
            settings=cfg,
            store=store,
            embedder=embedder,
            safety_config=safety_config,
            clarify_rules=clarify_rules,
        )
        feedback_store = FeedbackStore(cfg.feedback_path)

        app.state.container = AppContainer(
            settings=cfg,
            store=store,
            retrieval=retrieval,
            feedback_store=feedback_store,
            clarify_rules=clarify_rules,
            safety_config=safety_config,
            example_queries=example_queries,
            crosswalk_entries=crosswalk_entries,
        )
        logger.info(
            "nyayasetu_started cards=%d dim=%d",
            len(store.ordered_cards),
            store.active_dim,
        )
        try:
            yield
        finally:
            if http_client is not None:
                await http_client.aclose()

    app = FastAPI(
        title="NyayaSetu API",
        version="0.1.0",
        description=(
            "Multilingual Indian legal information and action-sheet backend powered solely by "
            "BharatGen Param 2 Embedding."
        ),
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=cfg.cors_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type"],
    )

    @app.middleware("http")
    async def privacy_safe_request_logger(request: Request, call_next):
        """Log only method, path, status, and latency — NEVER log request bodies or query text."""
        t0 = time.perf_counter()
        response = await call_next(request)
        latency_ms = (time.perf_counter() - t0) * 1000.0
        logger.info(
            "http_request method=%s path=%s status=%d latency_ms=%.1f",
            request.method,
            request.url.path,
            response.status_code,
            latency_ms,
        )
        return response

    app.include_router(health.router)
    app.include_router(search.router)
    app.include_router(cards.router)
    app.include_router(action_sheet.router)
    app.include_router(feedback.router)
    return app


app = create_app()
