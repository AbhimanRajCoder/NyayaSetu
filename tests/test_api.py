"""End-to-end FastAPI TestClient contract & privacy tests."""

from __future__ import annotations

import logging

import numpy as np
from fastapi.testclient import TestClient

from app.main import create_app


class MockParam2Embedder:
    def __init__(self, vec: np.ndarray) -> None:
        self._vec = vec

    async def embed_query(self, text: str) -> np.ndarray:
        return self._vec


def test_api_end_to_end_and_privacy(synthetic_env, caplog) -> None:
    settings, basis = synthetic_env
    app = create_app(settings, custom_embedder=MockParam2Embedder(basis["wage-final-dues"]))
    sentinel = "UNIQUE_PRIVATE_USER_TEXT_987654"

    with caplog.at_level(logging.INFO):
        with TestClient(app) as client:
            health = client.get("/health")
            assert health.status_code == 200
            assert health.json()["cards_loaded"] == 4

            meta = client.get("/api/v1/meta")
            assert meta.status_code == 200
            assert len(meta.json()["states"]) >= 2

            # Search with sentinel query
            resp = client.post(
                "/api/v1/search",
                json={
                    "text": f"{sentinel} I resigned and company withheld final dues under IPC 420",
                    "lang": "auto",
                    "state": "DL",
                },
            )
            assert resp.status_code == 200
            body = resp.json()
            assert body["status"] in ("matched", "needs_clarification")
            assert body["results"][0]["card_id"] == "wage-final-dues"
            assert body["results"][0]["is_replaced_law_alert"] is True
            assert len(body["old_law_translations"]) == 1

            # Validation error on short text
            bad = client.post("/api/v1/search", json={"text": "short"})
            assert bad.status_code == 422
            assert bad.json()["detail"]["code"] == "QUERY_TOO_SHORT"

            # Clarify endpoint re-orders deterministically without AI
            clar = client.post(
                "/api/v1/clarify",
                json={
                    "candidate_card_ids": ["wage-delayed-salary", "wage-final-dues"],
                    "selected_chip_id": "left_or_removed",
                    "lang": "en",
                    "state": "IN",
                },
            )
            assert clar.status_code == 200
            assert clar.json()["ordered_card_ids"][0] == "wage-final-dues"

            # Action sheet, deadline check, notice draft
            sheet = client.post(
                "/api/v1/action-sheet",
                json={
                    "card_id": "wage-final-dues",
                    "lang": "en",
                    "selected_chip_id": "left_or_removed",
                    "incident_date": "2026-01-01",
                },
            )
            assert sheet.status_code == 200
            assert sheet.json()["deadline_check"]["urgency_status"] == "within_limit"

            # Feedback must forbid extra fields like `text` (Requirement F10)
            fb_bad = client.post(
                "/api/v1/feedback",
                json={"card_id": "wage-final-dues", "helpful": True, "text": sentinel},
            )
            assert fb_bad.status_code == 422

            fb_ok = client.post(
                "/api/v1/feedback",
                json={"card_id": "wage-final-dues", "helpful": True, "lang": "en"},
            )
            assert fb_ok.status_code == 200
            assert fb_ok.json()["recorded"] is True

    # Privacy assertion: sentinel never appeared in logs or feedback file
    assert sentinel not in caplog.text
    if settings.feedback_path.exists():
        assert sentinel not in settings.feedback_path.read_text(encoding="utf-8")
