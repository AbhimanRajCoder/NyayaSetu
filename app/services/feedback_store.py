"""Anonymous append-only feedback store (Requirement F10: zero query text stored)."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from threading import Lock

from app.models.feedback import FeedbackRequest, FeedbackResponse


class FeedbackStore:
    def __init__(self, path: Path) -> None:
        self._path = path
        self._lock = Lock()

    def record(self, req: FeedbackRequest) -> FeedbackResponse:
        now = datetime.now(UTC)
        entry = {
            "card_id": req.card_id,
            "helpful": req.helpful,
            "lang": req.lang,
            "recorded_at": now.isoformat(),
        }
        line = json.dumps(entry, ensure_ascii=False) + "\n"
        with self._lock:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            with self._path.open("a", encoding="utf-8") as fh:
                fh.write(line)
        return FeedbackResponse(
            recorded=True,
            card_id=req.card_id,
            helpful=req.helpful,
            recorded_at=now,
        )
