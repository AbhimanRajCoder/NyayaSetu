"""FastAPI dependency injection helpers for loaded app state."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request

from app.config import Settings
from app.services.feedback_store import FeedbackStore
from app.services.retrieval import RetrievalService
from app.services.vector_store import VectorStore


@dataclass
class AppContainer:
    settings: Settings
    store: VectorStore
    retrieval: RetrievalService
    feedback_store: FeedbackStore
    clarify_rules: dict
    safety_config: dict
    example_queries: list[dict]
    crosswalk_entries: list[dict]


def get_container(request: Request) -> AppContainer:
    return request.app.state.container


ContainerDep = Annotated[AppContainer, Depends(get_container)]
