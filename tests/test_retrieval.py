"""Unit tests for weighted scoring, abstention, clarification margin, and fallback."""

from __future__ import annotations

import numpy as np
import pytest

from app.models.search import SearchRequest
from app.services.embedder import EmbedderError
from app.services.retrieval import RetrievalService, score_vector_against_store
from app.services.rules import load_clarify_rules, load_safety_keywords
from app.services.vector_store import VectorStore


class StubEmbedder:
    def __init__(self, vec: np.ndarray | None = None, *, fail: bool = False) -> None:
        self._vec = vec
        self._fail = fail

    async def embed_query(self, text: str) -> np.ndarray:
        if self._fail:
            raise EmbedderError("simulated upstream outage")
        assert self._vec is not None
        return self._vec


@pytest.mark.asyncio
async def test_scoring_abstention_and_state_filtering(synthetic_env) -> None:
    settings, basis = synthetic_env
    store = VectorStore.from_settings(settings)
    safety = load_safety_keywords(settings.safety_keywords_path)
    clarify = load_clarify_rules(settings.clarify_rules_path)

    # 1. Exact vector for rent-mh-deposit-not-returned: visible in MH, NEVER visible in DL
    mh_scored = score_vector_against_store(basis["rent-mh-deposit-not-returned"], store, state="MH")
    assert mh_scored[0].card.id == "rent-mh-deposit-not-returned"

    dl_scored = score_vector_against_store(basis["rent-mh-deposit-not-returned"], store, state="DL")
    assert all(item.card.jurisdiction != "MH" for item in dl_scored)
    assert dl_scored[0].score == pytest.approx(0.0)

    # 2. Out-of-scope orthogonal vector e7 triggers abstention (no_match + 15100)
    oos_vec = np.zeros(8, dtype=np.float32)
    oos_vec[7] = 1.0
    service_oos = RetrievalService(settings, store, StubEmbedder(oos_vec), safety, clarify)
    res_oos = await service_oos.search(SearchRequest(text="India vs Australia cricket score today"))
    assert res_oos.status == "no_match"
    assert res_oos.results == []
    assert res_oos.no_match is not None
    assert res_oos.no_match.legal_aid_helpline == "15100"


@pytest.mark.asyncio
async def test_clarification_margin_saved_example_and_keyword_fallback(synthetic_env) -> None:
    settings, basis = synthetic_env
    store = VectorStore.from_settings(settings)
    safety = load_safety_keywords(settings.safety_keywords_path)
    clarify = load_clarify_rules(settings.clarify_rules_path)

    # 1. Tie vector between wage-delayed-salary (e0) and wage-final-dues (e1) -> needs_clarification
    tie_vec = (basis["wage-delayed-salary"] + 0.98 * basis["wage-final-dues"]).astype(np.float32)
    tie_vec /= np.linalg.norm(tie_vec)
    svc_tie = RetrievalService(settings, store, StubEmbedder(tie_vec), safety, clarify)
    res_tie = await svc_tie.search(SearchRequest(text="Salary problem at my company right now"))
    assert res_tie.status == "needs_clarification"
    chip_ids = {opt.chip_id for opt in res_tie.clarify_options}
    assert {"still_employed", "left_or_removed"} <= chip_ids

    # 2. Saved example query bypasses live embedder even if embedder fails
    svc_fail = RetrievalService(settings, store, StubEmbedder(fail=True), safety, clarify)
    res_saved = await svc_fail.search(
        SearchRequest(text="My employer has not paid my salary for two months")
    )
    assert res_saved.retrieval_mode == "saved_example"
    assert res_saved.is_saved_result is True
    assert res_saved.results[0].card_id == "wage-delayed-salary"

    # 3. Novel query when Param 2 API fails -> deterministic keyword_fallback
    res_kw = await svc_fail.search(
        SearchRequest(text="Purchased defective washing machine and seller refuses replacement")
    )
    assert res_kw.retrieval_mode == "keyword_fallback"
    assert res_kw.status in ("matched", "needs_clarification")
    assert res_kw.results[0].card_id == "consumer-defective-goods"
