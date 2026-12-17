"""Tests for Layer 2 Bare-Act statutes search, PDF chunking, and law crosswalk."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pymupdf
import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.models.search import SearchRequest
from app.services.retrieval import RetrievalService
from app.services.rules import load_clarify_rules, load_safety_keywords
from app.services.vector_store import VectorStore
from scripts.ingest_pdf import parse_act_sections


class FixedEmbedder:
    def __init__(self, vec: np.ndarray) -> None:
        self._vec = vec

    async def embed_query(self, text: str) -> np.ndarray:
        return self._vec


@pytest.mark.asyncio
async def test_statute_only_mode_and_mh_isolation(synthetic_env, tmp_path: Path) -> None:
    settings, _basis = synthetic_env
    dim = 8
    # Basis e5 = Pan-India BNS section; e6 = MH Rent section
    e5 = np.eye(dim, dtype=np.float32)[5]
    e6 = np.eye(dim, dtype=np.float32)[6]

    np.savez_compressed(settings.statute_vectors_path, statute_vectors=np.array([e5, e6]))
    settings.statute_meta_path.write_text(
        json.dumps(
            {
                "chunks": [
                    {
                        "chunk_id": "bns-sec-356",
                        "act_id": "A2023-45",
                        "act_name": "Bharatiya Nyaya Sanhita, 2023",
                        "jurisdiction": "IN",
                        "section": "Section 356",
                        "heading": "Defamation",
                        "official_url": "https://www.indiacode.nic.in/",
                        "replaces": "IPC Section 499/500",
                        "effective_from": "2024-07-01",
                        "text": "Whoever by words spoken or published makes any imputation...",
                    },
                    {
                        "chunk_id": "mrc-sec-29",
                        "act_id": "MRC-1999",
                        "act_name": "Maharashtra Rent Control Act, 1999",
                        "jurisdiction": "MH",
                        "section": "Section 29",
                        "heading": "Essential supply cut-off",
                        "official_url": "https://www.indiacode.nic.in/",
                        "replaces": None,
                        "effective_from": "2000-03-31",
                        "text": "No landlord shall cut off water or electricity supply...",
                    },
                ]
            }
        ),
        encoding="utf-8",
    )

    store = VectorStore.from_settings(settings)
    safety = load_safety_keywords(settings.safety_keywords_path)
    clarify = load_clarify_rules(settings.clarify_rules_path)

    # 1. Query matching e5 (Layer 1 below T, Layer 2 above T_stat) -> statute_only
    svc_def = RetrievalService(settings, store, FixedEmbedder(e5), safety, clarify)
    res = await svc_def.search(
        SearchRequest(text="What is the defamation law under the new criminal code?")
    )
    assert res.status == "statute_only"
    assert res.results == []
    assert len(res.statute_references) == 1
    assert res.statute_references[0].section == "Section 356"
    assert res.statute_only_notice is not None

    # 2. MH statute chunk must NOT appear when state=DL
    svc_mh = RetrievalService(settings, store, FixedEmbedder(e6), safety, clarify)
    res_dl = await svc_mh.search(
        SearchRequest(text="Landlord cut water supply in my apartment", state="DL")
    )
    assert res_dl.status == "no_match"
    assert res_dl.statute_references == []


def test_pdf_ingestion_strips_toc_and_splits_sections(tmp_path: Path) -> None:
    pdf_path = tmp_path / "sample_act.pdf"
    doc = pymupdf.open()
    page1 = doc.new_page()
    page1.insert_text(
        (72, 72),
        (
            "THE GAZETTE OF INDIA\n"
            "ARRANGEMENT OF SECTIONS\n"
            "1. Short title\n"
            "2. Definitions\n"
            "1. Short title and commencement.—(1) This Act may be called the Sample Citizen Act, "
            "2025. It extends to the whole of India.\n"
            "17. Time limit for payment of wages.—Every employer shall pay monthly wages "
            "before the expiry of the seventh day of the succeeding month.\n"
        ),
    )
    doc.save(pdf_path)
    doc.close()

    chunks = parse_act_sections(
        pdf_path,
        {
            "id": "sample-act",
            "act_name": "Sample Citizen Act, 2025",
            "year": 2025,
            "jurisdiction": "IN",
            "official_url": "https://www.indiacode.nic.in/",
        },
    )
    sections = [c["section"] for c in chunks]
    assert "Section 1" in sections
    assert "Section 17" in sections
    assert all("ARRANGEMENT OF SECTIONS" not in c["text"] for c in chunks)


def test_crosswalk_endpoint(synthetic_env) -> None:
    settings, basis = synthetic_env
    app = create_app(settings, custom_embedder=FixedEmbedder(basis["wage-final-dues"]))
    with TestClient(app) as client:
        all_res = client.get("/api/v1/crosswalk")
        assert all_res.status_code == 200
        assert all_res.json()["count"] >= 20

        q_res = client.get("/api/v1/crosswalk?q=420")
        assert q_res.status_code == 200
        items = q_res.json()["items"]
        assert len(items) == 1
        assert "318" in items[0]["new_section"]
