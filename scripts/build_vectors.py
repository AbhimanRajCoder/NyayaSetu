"""Resumable, concurrent offline vector index builder for NyayaSetu.

Embeds:
1. All card situation sentences (without query instruction)
2. All card statutory passages (without query instruction)
3. Curated example queries (WITH query instruction) for post-6 PM demo survival

Checkpoints each batch into data/vectors_ckpt.npz so transient network/DNS
errors never lose completed embeddings, and runs up to 3 concurrent requests.
"""

from __future__ import annotations

import asyncio
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import httpx
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import get_settings  # noqa: E402
from app.models.card import LegalCard  # noqa: E402
from app.services.embedder import EmbedderError, Param2Embedder  # noqa: E402

BATCH_SIZE = 8
MAX_CONCURRENCY = 3
CKPT_PATH = ROOT / "data" / "vectors_ckpt.npz"


def norm_text(text: str) -> str:
    return " ".join(text.strip().lower().split())


def load_checkpoint() -> dict[str, np.ndarray]:
    if not CKPT_PATH.exists():
        return {}
    data = np.load(CKPT_PATH)
    return {key: data[key].astype(np.float32) for key in data.files}


def save_checkpoint(ckpt: dict[str, np.ndarray]) -> None:
    tmp_path = CKPT_PATH.with_name("vectors_ckpt_tmp.npz")
    np.savez_compressed(tmp_path, **ckpt)
    tmp_path.replace(CKPT_PATH)


async def embed_with_retry(
    embedder: Param2Embedder,
    batch: list[str],
    *,
    is_query: bool,
    sem: asyncio.Semaphore,
) -> np.ndarray:
    delays = (2.0, 5.0, 10.0, 15.0)
    async with sem:
        for attempt in range(len(delays) + 1):
            try:
                return await embedder.embed_texts(batch, is_query=is_query, target_dim=None)
            except EmbedderError as exc:
                if attempt == len(delays):
                    raise
                wait_s = delays[attempt]
                print(f"[retry {attempt + 1}/{len(delays)}] {exc}; sleeping {wait_s:.0f}s")
                await asyncio.sleep(wait_s)
    raise RuntimeError("unreachable")


async def embed_in_batches_resumable(
    embedder: Param2Embedder,
    texts: list[str],
    *,
    is_query: bool,
    label: str,
    ckpt: dict[str, np.ndarray],
    ckpt_lock: asyncio.Lock,
) -> np.ndarray:
    batches = [texts[i : i + BATCH_SIZE] for i in range(0, len(texts), BATCH_SIZE)]
    total = len(batches)
    sem = asyncio.Semaphore(MAX_CONCURRENCY)
    completed_count = sum(1 for idx in range(total) if f"{label}_{idx}" in ckpt)
    if completed_count:
        print(f"[{label}] resuming from checkpoint ({completed_count}/{total} batches cached)")

    async def process_one(batch_idx: int, batch: list[str]) -> None:
        key = f"{label}_{batch_idx}"
        if key in ckpt:
            return
        vecs = await embed_with_retry(embedder, batch, is_query=is_query, sem=sem)
        async with ckpt_lock:
            ckpt[key] = vecs
            save_checkpoint(ckpt)
            done = sum(1 for idx in range(total) if f"{label}_{idx}" in ckpt)
            if done % 10 == 0 or done == total:
                print(f"[{label}] completed {done}/{total} batches")

    await asyncio.gather(*(process_one(idx, b) for idx, b in enumerate(batches)))
    ordered = [ckpt[f"{label}_{idx}"] for idx in range(total)]
    return np.vstack(ordered).astype(np.float32)


async def run() -> int:
    settings = get_settings()
    if not settings.bharatgen_api_key:
        print("ERROR: BHARATGEN_API_KEY missing in .env", file=sys.stderr)
        return 1

    raw_cards = json.loads(settings.cards_path.read_text(encoding="utf-8"))
    cards = [LegalCard.model_validate(item) for item in raw_cards]
    examples = json.loads(settings.example_queries_path.read_text(encoding="utf-8"))

    sit_texts: list[str] = []
    sit_meta: list[dict] = []
    pas_texts: list[str] = []
    pas_meta: list[dict] = []

    for card in cards:
        for lang_code, items in (("en", card.situations.en), ("hi", card.situations.hi)):
            for idx, sentence in enumerate(items):
                sit_texts.append(sentence)
                sit_meta.append(
                    {
                        "card_id": card.id,
                        "jurisdiction": card.jurisdiction,
                        "lang": lang_code,
                        "idx": idx,
                        "text": sentence,
                    }
                )
        passage_doc = f"{card.source.act} | {card.source.section}: {card.source.passage}"
        pas_texts.append(passage_doc)
        pas_meta.append(
            {
                "card_id": card.id,
                "jurisdiction": card.jurisdiction,
                "act": card.source.act,
                "section": card.source.section,
            }
        )

    ex_texts = [ex["text"] for ex in examples]
    ex_meta = [
        {
            "id": ex["id"],
            "norm_text": norm_text(ex["text"]),
            "text": ex["text"],
            "lang": ex["lang"],
            "state": ex["state"],
        }
        for ex in examples
    ]

    print(
        f"Building Param 2 vectors (concurrency={MAX_CONCURRENCY}, batch={BATCH_SIZE}): "
        f"{len(sit_texts)} situations, {len(pas_texts)} passages, {len(ex_texts)} examples"
    )
    t0 = time.perf_counter()

    ckpt = load_checkpoint()
    ckpt_lock = asyncio.Lock()

    offline_settings = settings.model_copy(
        update={"embed_read_timeout_s": 45.0, "embedding_dim": 2048}
    )
    timeout = httpx.Timeout(connect=5.0, read=45.0, write=10.0, pool=10.0)
    async with httpx.AsyncClient(timeout=timeout) as client:
        embedder = Param2Embedder(offline_settings, client=client)
        sit_matrix = await embed_in_batches_resumable(
            embedder, sit_texts, is_query=False, label="sit", ckpt=ckpt, ckpt_lock=ckpt_lock
        )
        pas_matrix = await embed_in_batches_resumable(
            embedder, pas_texts, is_query=False, label="pas", ckpt=ckpt, ckpt_lock=ckpt_lock
        )
        ex_matrix = await embed_in_batches_resumable(
            embedder, ex_texts, is_query=True, label="ex", ckpt=ckpt, ckpt_lock=ckpt_lock
        )

    elapsed_s = time.perf_counter() - t0
    np.savez_compressed(
        settings.vectors_path,
        sit_vectors=sit_matrix,
        pas_vectors=pas_matrix,
        example_vectors=ex_matrix,
    )

    meta = {
        "model": settings.bharatgen_model,
        "raw_dim": int(sit_matrix.shape[1]),
        "query_instruction": settings.query_instruction,
        "built_at": datetime.now(UTC).isoformat(),
        "card_count": len(cards),
        "situation_count": len(sit_meta),
        "passage_count": len(pas_meta),
        "example_count": len(ex_meta),
        "situations": sit_meta,
        "passages": pas_meta,
        "examples": ex_meta,
    }
    settings.vector_meta_path.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    if CKPT_PATH.exists():
        CKPT_PATH.unlink()

    size_mb = settings.vectors_path.stat().st_size / (1024 * 1024)
    print(
        f"Saved {settings.vectors_path.name} ({size_mb:.2f} MB) + "
        f"{settings.vector_meta_path.name} in {elapsed_s:.1f}s "
        f"(shape sit={sit_matrix.shape}, pas={pas_matrix.shape}, ex={ex_matrix.shape})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run()))
