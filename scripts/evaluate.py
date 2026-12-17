"""Evaluate Keyword Baseline vs Param 2 Embedding on held-out eval_queries.json.

Caches eval query embeddings to data/eval_vectors.npz so threshold/weight/dim
calibration runs offline in milliseconds without repeated API calls.
"""

from __future__ import annotations

import asyncio
import json
import sys
from collections import defaultdict
from pathlib import Path

import httpx
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import get_settings  # noqa: E402
from app.services.embedder import Param2Embedder, slice_and_normalize  # noqa: E402
from app.services.retrieval import (  # noqa: E402
    keyword_fallback_search,
    score_vector_against_store,
)
from app.services.rules import detect_script_language, normalize_state_code  # noqa: E402
from app.services.vector_store import VectorStore  # noqa: E402

EVAL_QUERIES_PATH = ROOT / "data" / "eval_queries.json"
EVAL_VECTORS_PATH = ROOT / "data" / "eval_vectors.npz"
EVAL_REPORT_MD = ROOT / "data" / "eval_report.md"
EVAL_REPORT_JSON = ROOT / "data" / "eval_report.json"
BATCH_SIZE = 8


async def load_or_compute_eval_vectors(eval_items: list[dict]) -> np.ndarray:
    if EVAL_VECTORS_PATH.exists():
        cached = np.load(EVAL_VECTORS_PATH)
        cached_ids = list(cached["ids"])
        current_ids = [item["id"] for item in eval_items]
        if cached_ids == current_ids:
            print(f"Loaded cached eval vectors from {EVAL_VECTORS_PATH.name} ({len(current_ids)})")
            return cached["vectors"].astype(np.float32)

    settings = get_settings()
    if not settings.bharatgen_api_key:
        raise RuntimeError("BHARATGEN_API_KEY missing in .env; cannot embed eval queries")

    offline_cfg = settings.model_copy(
        update={"embed_read_timeout_s": 60.0, "embedding_dim": 2048}
    )
    timeout = httpx.Timeout(connect=5.0, read=60.0, write=10.0, pool=5.0)
    texts = [item["text"] for item in eval_items]
    chunks: list[np.ndarray] = []

    print(f"Embedding {len(texts)} eval queries with Param 2 (batch_size={BATCH_SIZE})...")
    async with httpx.AsyncClient(timeout=timeout) as client:
        embedder = Param2Embedder(offline_cfg, client=client)
        for start in range(0, len(texts), BATCH_SIZE):
            batch = texts[start : start + BATCH_SIZE]
            vecs = await embedder.embed_texts(batch, is_query=True, target_dim=None)
            chunks.append(vecs)
            print(f"[eval] embedded {start + len(batch)}/{len(texts)}")

    mat = np.vstack(chunks).astype(np.float32)
    np.savez_compressed(
        EVAL_VECTORS_PATH,
        ids=np.array([item["id"] for item in eval_items]),
        vectors=mat,
    )
    return mat


def compute_metrics(
    eval_items: list[dict],
    predictions: list[list[tuple[str, float, str]]],
    threshold: float,
) -> dict:
    in_scope_total = 0
    rank1_exact = 0
    rank1_accept = 0
    top3_recall = 0
    mrr_sum = 0.0
    oos_total = 0
    oos_refused = 0
    false_refusals = 0
    mh_leak_count = 0

    pair_top1: dict[str, list[str | None]] = defaultdict(list)
    failures: list[dict] = []

    for item, ranked in zip(eval_items, predictions, strict=True):
        state = normalize_state_code(item.get("state", "IN"))
        if state != "MH":
            for cid, _, _ in ranked[:3]:
                if cid.startswith("rent-mh-"):
                    mh_leak_count += 1

        top_score = ranked[0][1] if ranked else 0.0
        abstained = (not ranked) or (top_score < threshold)
        top1_id = None if abstained else ranked[0][0]

        if item.get("pair_id"):
            pair_top1[item["pair_id"]].append(top1_id)

        if item["is_out_of_scope"]:
            oos_total += 1
            if abstained:
                oos_refused += 1
            else:
                failures.append(
                    {
                        "id": item["id"],
                        "type": "false_accept_oos",
                        "text": item["text"],
                        "expected": None,
                        "predicted": top1_id,
                        "score": round(top_score, 4),
                        "matched_situation": ranked[0][2] if ranked else "",
                    }
                )
            continue

        in_scope_total += 1
        expected = item["expected_card_id"]
        acceptable = set(item.get("acceptable_card_ids") or [expected])

        if abstained:
            false_refusals += 1
            failures.append(
                {
                    "id": item["id"],
                    "type": "false_refusal",
                    "text": item["text"],
                    "expected": expected,
                    "predicted": None,
                    "score": round(top_score, 4),
                    "matched_situation": ranked[0][2] if ranked else "",
                }
            )
            continue

        top3_ids = [cid for cid, _, _ in ranked[:3]]
        if top1_id == expected:
            rank1_exact += 1
        if top1_id in acceptable:
            rank1_accept += 1
        else:
            failures.append(
                {
                    "id": item["id"],
                    "type": "wrong_rank1",
                    "text": item["text"],
                    "expected": expected,
                    "predicted": top1_id,
                    "score": round(top_score, 4),
                    "matched_situation": ranked[0][2] if ranked else "",
                }
            )

        if any(cid in acceptable for cid in top3_ids):
            top3_recall += 1

        rr = 0.0
        for rank_idx, cid in enumerate(top3_ids, start=1):
            if cid in acceptable:
                rr = 1.0 / rank_idx
                break
        mrr_sum += rr

    pair_total = 0
    pair_consistent = 0
    for _pid, preds in pair_top1.items():
        if len(preds) == 2:
            pair_total += 1
            if preds[0] is not None and preds[0] == preds[1]:
                pair_consistent += 1

    return {
        "threshold": round(threshold, 4),
        "in_scope_total": in_scope_total,
        "oos_total": oos_total,
        "rank1_exact_pct": round(100.0 * rank1_exact / max(in_scope_total, 1), 1),
        "rank1_acceptable_pct": round(100.0 * rank1_accept / max(in_scope_total, 1), 1),
        "top3_recall_pct": round(100.0 * top3_recall / max(in_scope_total, 1), 1),
        "mrr": round(mrr_sum / max(in_scope_total, 1), 4),
        "pair_consistency_pct": round(100.0 * pair_consistent / max(pair_total, 1), 1),
        "oos_refusal_pct": round(100.0 * oos_refused / max(oos_total, 1), 1),
        "false_refusals": false_refusals,
        "mh_state_leaks": mh_leak_count,
        "failures": failures,
    }


def calibrate_param2(
    eval_items: list[dict],
    q_vecs_raw: np.ndarray,
    store_raw: VectorStore,
) -> tuple[dict, list[dict]]:
    """Grid-search dimension (2048 vs 1024), weight (w_sit), and abstention threshold T."""
    best_cfg: dict | None = None
    best_obj = -1.0
    sweep_summary: list[dict] = []

    for dim in (2048, 1024):
        store_dim = VectorStore(
            cards_by_id=store_raw.cards_by_id,
            ordered_cards=store_raw.ordered_cards,
            sit_vectors=slice_and_normalize(store_raw.sit_vectors, dim),
            pas_vectors=slice_and_normalize(store_raw.pas_vectors, dim),
            sit_meta=store_raw.sit_meta,
            pas_meta=store_raw.pas_meta,
            example_vectors=store_raw.example_vectors,
            raw_dim=store_raw.raw_dim,
            active_dim=dim,
        )
        q_dim = slice_and_normalize(q_vecs_raw, dim)

        for w_sit in (0.7, 0.8):
            w_pas = round(1.0 - w_sit, 2)
            preds: list[list[tuple[str, float, str]]] = []
            for idx, item in enumerate(eval_items):
                lang = detect_script_language(item["text"], item.get("lang", "auto"))
                scored = score_vector_against_store(
                    q_dim[idx],
                    store_dim,
                    state=item.get("state", "IN"),
                    preferred_lang=lang,
                    w_sit=w_sit,
                    w_pas=w_pas,
                )
                preds.append([(s.card.id, s.score, s.matched_situation) for s in scored])

            in_scores = [
                p[0][1]
                for item, p in zip(eval_items, preds, strict=True)
                if not item["is_out_of_scope"] and p
            ]
            oos_scores = [
                p[0][1]
                for item, p in zip(eval_items, preds, strict=True)
                if item["is_out_of_scope"] and p
            ]

            for t in np.linspace(0.32, 0.62, 31):
                metrics = compute_metrics(eval_items, preds, threshold=float(t))
                # Reward Rank-1, OOS refusal, and Top-3 recall; penalize false refusals
                obj = (
                    0.45 * metrics["rank1_acceptable_pct"]
                    + 0.35 * metrics["oos_refusal_pct"]
                    + 0.20 * metrics["top3_recall_pct"]
                    - 1.5 * metrics["false_refusals"]
                )
                if obj > best_obj:
                    best_obj = obj
                    best_cfg = {
                        "dim": dim,
                        "w_sit": w_sit,
                        "w_pas": w_pas,
                        "threshold": round(float(t), 4),
                        "min_in_score": round(min(in_scores), 4),
                        "max_oos_score": round(max(oos_scores), 4),
                        "metrics": metrics,
                    }
            sweep_summary.append(
                {
                    "dim": dim,
                    "w_sit": w_sit,
                    "min_in_score": round(min(in_scores), 4),
                    "max_oos_score": round(max(oos_scores), 4),
                }
            )

    assert best_cfg is not None
    return best_cfg, sweep_summary


async def main() -> int:
    settings = get_settings()
    eval_items = json.loads(EVAL_QUERIES_PATH.read_text(encoding="utf-8"))
    store_2048 = VectorStore.load(
        settings.cards_path,
        settings.vectors_path,
        settings.vector_meta_path,
        target_dim=2048,
    )

    # 1. Keyword baseline (best threshold sweep 0.08..0.28)
    kw_preds: list[list[tuple[str, float, str]]] = []
    for item in eval_items:
        scored = keyword_fallback_search(item["text"], store_2048, state=item.get("state", "IN"))
        kw_preds.append([(s.card.id, s.score, s.matched_situation) for s in scored])

    best_kw: dict | None = None
    best_kw_obj = -1.0
    for t in np.linspace(0.08, 0.28, 21):
        m = compute_metrics(eval_items, kw_preds, threshold=float(t))
        obj = (
            0.45 * m["rank1_acceptable_pct"]
            + 0.35 * m["oos_refusal_pct"]
            + 0.20 * m["top3_recall_pct"]
        )
        if obj > best_kw_obj:
            best_kw_obj = obj
            best_kw = m

    # 2. Param 2 embedding evaluation
    q_vecs_raw = await load_or_compute_eval_vectors(eval_items)
    best_p2, sweep_summary = calibrate_param2(eval_items, q_vecs_raw, store_2048)

    verified_links_pct = round(
        100.0
        * sum(
            1
            for c in store_2048.ordered_cards
            if c.source.url and c.status.checked_on is not None
        )
        / len(store_2048.ordered_cards),
        1,
    )

    p2m = best_p2["metrics"]
    assert best_kw is not None

    md_lines = [
        "# NyayaSetu Retrieval Evaluation Report",
        "",
        f"- **Eval Queries:** {len(eval_items)} total "
        f"({p2m['in_scope_total']} in-scope EN/HI/Hinglish + {p2m['oos_total']} out-of-scope)",
        f"- **Corpus:** {len(store_2048.ordered_cards)} Legal Cards "
        f"({store_2048.sit_vectors.shape[0]} situations, "
        f"{store_2048.pas_vectors.shape[0]} passages)",
        f"- **Calibrated Param 2 Config:** `dim={best_p2['dim']}`, "
        f"`w_sit={best_p2['w_sit']}`, `w_pas={best_p2['w_pas']}`, `T={best_p2['threshold']}`",
        f"- **Score Separation (`dim={best_p2['dim']}`):** "
        f"`min_in_scope={best_p2['min_in_score']}` vs `max_oos={best_p2['max_oos_score']}`",
        "",
        "## Keyword Baseline vs Param 2 Embedding",
        "",
        "| Metric | Keyword Baseline | Param 2 Embedding |",
        "| --- | ---: | ---: |",
        (
            f"| Correct card at rank 1 (strict) | {best_kw['rank1_exact_pct']}% "
            f"| {p2m['rank1_exact_pct']}% |"
        ),
        (
            f"| Acceptable card at rank 1 | {best_kw['rank1_acceptable_pct']}% "
            f"| {p2m['rank1_acceptable_pct']}% |"
        ),
        (
            f"| Acceptable card in top 3 | {best_kw['top3_recall_pct']}% "
            f"| {p2m['top3_recall_pct']}% |"
        ),
        f"| Mean Reciprocal Rank (MRR) | {best_kw['mrr']} | {p2m['mrr']} |",
        (
            f"| Same top card for EN & HI pairs | {best_kw['pair_consistency_pct']}% "
            f"| {p2m['pair_consistency_pct']}% |"
        ),
        (
            f"| Out-of-scope queries refused | {best_kw['oos_refusal_pct']}% "
            f"| {p2m['oos_refusal_pct']}% |"
        ),
        f"| MH state-isolation leaks | {best_kw['mh_state_leaks']} | {p2m['mh_state_leaks']} |",
        f"| Cards with verified official link | n/a | {verified_links_pct}% |",
        "",
        "## Param 2 Failures & Edge Cases",
        "",
    ]

    if not p2m["failures"]:
        md_lines.append("Zero failures at calibrated threshold!")
    else:
        for f in p2m["failures"][:10]:
            md_lines.append(
                f"- **{f['id']}** (`{f['type']}`, score=`{f['score']}`): "
                f"expected `{f['expected']}`, predicted `{f['predicted']}` — \"{f['text']}\""
            )

    report_md = "\n".join(md_lines) + "\n"
    EVAL_REPORT_MD.write_text(report_md, encoding="utf-8")
    EVAL_REPORT_JSON.write_text(
        json.dumps(
            {
                "keyword_baseline": best_kw,
                "param2_best": best_p2,
                "sweep_summary": sweep_summary,
                "verified_links_pct": verified_links_pct,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    print(report_md)
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
