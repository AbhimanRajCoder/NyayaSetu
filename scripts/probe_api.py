"""Phase 0 probe script for BharatGen Param 2 Embedding API.

Verifies:
1. Cold vs warm single-string embedding latency, vector dimension, L2 normalization
2. Batch `input: list[str]` support (batch-5 and batch-8) & round-trip latency
3. Query instruction prefix behavior on EN / HI / Hinglish / OOS queries
4. Full-dim (2048) vs 1024-dim truncated+renormalized cosine similarity comparison
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

import httpx
import numpy as np
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

API_KEY = os.getenv("BHARATGEN_API_KEY", "").strip()
BASE_URL = os.getenv("BHARATGEN_BASE_URL", "https://api-3cf4b59f.bharatgen.com/v1").rstrip("/")
MODEL = os.getenv("BHARATGEN_MODEL", "param2-embedding")
ENDPOINT = f"{BASE_URL}/embeddings"

QUERY_INSTRUCTION = "Retrieve text based on user query. "


def call_embeddings(
    client: httpx.Client, inputs: str | list[str]
) -> tuple[np.ndarray, float, dict]:
    t0 = time.perf_counter()
    resp = client.post(
        ENDPOINT,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json={"model": MODEL, "input": inputs},
    )
    latency_ms = (time.perf_counter() - t0) * 1000.0
    if resp.status_code != 200:
        raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:500]}")
    payload = resp.json()
    data = sorted(payload["data"], key=lambda item: item["index"])
    vectors = np.array([item["embedding"] for item in data], dtype=np.float32)
    return vectors, latency_ms, {k: v for k, v in payload.items() if k != "data"}


def l2_normalize(vecs: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(vecs, axis=-1, keepdims=True)
    return vecs / np.maximum(norms, 1e-12)


def main() -> int:
    if not API_KEY:
        print("ERROR: BHARATGEN_API_KEY is not set in .env", file=sys.stderr)
        return 1

    timeout = httpx.Timeout(connect=5.0, read=60.0, write=10.0, pool=5.0)
    with httpx.Client(timeout=timeout) as client:
        print(f"Probing endpoint: {ENDPOINT} (model={MODEL})")

        # 1. Single-string probe (call 1 + warm call 2)
        v1, lat1, meta1 = call_embeddings(client, "Namaste from Param Embedding")
        raw_norm = float(np.linalg.norm(v1[0]))
        full_dim = v1.shape[1]
        print(
            f"[Single #1] status=200 latency={lat1:.1f}ms shape={v1.shape} "
            f"raw_L2_norm={raw_norm:.6f} meta={meta1}"
        )

        v2, lat2, _ = call_embeddings(client, "My employer has not paid my salary for two months")
        print(f"[Single #2 warm] status=200 latency={lat2:.1f}ms shape={v2.shape}")

        # 2. Batch probes (5 and 8 items)
        for batch_n in (5, 8):
            batch_items = [
                f"Sample Indian legal problem sentence number {i}" for i in range(batch_n)
            ]
            try:
                vb, lat_b, _ = call_embeddings(client, batch_items)
                print(f"[Batch-{batch_n}] status=200 latency={lat_b:.1f}ms shape={vb.shape}")
            except Exception as exc:
                print(f"[Batch-{batch_n}] FAILED: {exc}")

        # 3. Cross-lingual + instruction prefix probe
        docs = {
            "wage_final_dues": (
                "Under Section 17(2) of the Code on Wages, 2019, where an employee has been "
                "removed or dismissed or has resigned, the wages payable shall be paid within "
                "two working days."
            ),
            "consumer_defect": (
                "Under the Consumer Protection Act, 2019, a consumer may file a complaint "
                "regarding defective goods or deficiency in service within two years."
            ),
            "rent_deposit_mh": (
                "Under the Maharashtra Rent Control Act, 1999, disputes on rent, security "
                "deposit, and essential supplies like water and electricity are covered."
            ),
        }
        queries = {
            "en_wage": "I resigned two weeks ago and my company still hasn't paid my last salary.",
            "hi_wage": "मैंने नौकरी छोड़ दी है लेकिन कंपनी ने अभी तक अंतिम वेतन नहीं दिया।",
            "hinglish_wage": "Mere employer ne 3 mahine se salary nahi di",
            "en_consumer": "I bought a phone online and it arrived broken, seller refuses refund.",
            "oos_cricket": "India vs Australia cricket match score today",
        }

        doc_keys = list(docs.keys())
        doc_vecs_raw, lat_docs, _ = call_embeddings(client, [docs[k] for k in doc_keys])
        print(f"[Docs-3] latency={lat_docs:.1f}ms")

        q_keys = list(queries.keys())
        q_raw_no_inst, lat_q_plain, _ = call_embeddings(client, [queries[k] for k in q_keys])
        q_raw_with_inst, lat_q_inst, _ = call_embeddings(
            client, [QUERY_INSTRUCTION + queries[k] for k in q_keys]
        )
        print(
            f"[Queries-5 plain] latency={lat_q_plain:.1f}ms | "
            f"[with instruction] latency={lat_q_inst:.1f}ms"
        )

        dims = [(f"full-{full_dim}", full_dim), ("trunc-1024", min(1024, full_dim))]
        modes = [("no_inst", q_raw_no_inst), ("with_inst", q_raw_with_inst)]
        for dim_label, slice_dim in dims:
            d_norm = l2_normalize(doc_vecs_raw[:, :slice_dim])
            for mode_label, q_mat_raw in modes:
                q_norm = l2_normalize(q_mat_raw[:, :slice_dim])
                sims = q_norm @ d_norm.T
                print(f"\n--- Cosine Similarity ({dim_label} | {mode_label}) ---")
                header = f"{'Query':<15} " + " ".join(f"{dk:>16}" for dk in doc_keys)
                print(header)
                for qi, qk in enumerate(q_keys):
                    row = " ".join(f"{sims[qi, di]:16.4f}" for di in range(len(doc_keys)))
                    print(f"{qk:<15} {row}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
