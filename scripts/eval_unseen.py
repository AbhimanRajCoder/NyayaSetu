"""Evaluate frozen production thresholds (no retuning) on 25 completely unseen test queries."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import get_settings  # noqa: E402
from app.services.embedder import Param2Embedder  # noqa: E402
from app.services.retrieval import (  # noqa: E402
    keyword_fallback_search,
    score_vector_against_store,
)
from app.services.rules import detect_script_language, preferred_card_lang  # noqa: E402
from app.services.vector_store import VectorStore  # noqa: E402


async def main() -> int:
    settings = get_settings()
    store = VectorStore.from_settings(settings)
    items = json.loads(
        (ROOT / "evaluation" / "unseen_test_queries.json").read_text(encoding="utf-8")
    )

    cfg = settings.model_copy(update={"embed_read_timeout_s": 60.0})
    async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
        embedder = Param2Embedder(cfg, client=client)
        vecs = await embedder.embed_texts(
            [q["text"] for q in items],
            is_query=True,
            target_dim=settings.embedding_dim,
        )

    in_scope = [q for q in items if not q["is_out_of_scope"]]
    oos = [q for q in items if q["is_out_of_scope"]]

    strict_r1 = 0
    accept_r1 = 0
    top3_hits = 0
    oos_refused = 0
    mh_leaks = 0
    kw_accept_r1 = 0
    kw_oos_refused = 0
    cases: list[dict] = []

    for idx, q in enumerate(items):
        det = detect_script_language(q["text"], "auto")
        scored = score_vector_against_store(
            vecs[idx],
            store,
            state=q["state"],
            preferred_lang=preferred_card_lang(det),
            w_sit=settings.situation_weight,
            w_pas=settings.passage_weight,
        )
        top1_id = scored[0].card.id if scored else None
        top1_score = round(scored[0].score, 4) if scored else 0.0
        top3_ids = [s.card.id for s in scored[:3]]
        accepted = bool(scored and scored[0].score >= settings.score_threshold)

        if q["state"] != "MH" and any(s.card.jurisdiction == "MH" for s in scored[:3]):
            mh_leaks += 1

        kw = keyword_fallback_search(q["text"], store, state=q["state"])
        kw_accepted = bool(kw and kw[0].score >= 0.14)

        if q["is_out_of_scope"]:
            oos_refused += int(not accepted)
            kw_oos_refused += int(not kw_accepted)
            ok = not accepted
        else:
            s_hit = accepted and top1_id == q["expected_card_id"]
            a_hit = accepted and top1_id in q["acceptable_card_ids"]
            t3_hit = accepted and any(c in q["acceptable_card_ids"] for c in top3_ids)
            strict_r1 += int(s_hit)
            accept_r1 += int(a_hit)
            top3_hits += int(t3_hit)
            kw_accept_r1 += int(
                kw_accepted and kw[0].card.id in q["acceptable_card_ids"]
            )
            ok = a_hit

        cases.append(
            {
                "id": q["id"],
                "state": q["state"],
                "is_out_of_scope": q["is_out_of_scope"],
                "expected": q["expected_card_id"],
                "predicted": top1_id if accepted else None,
                "score": top1_score,
                "passed": ok,
            }
        )
        print(
            f"{q['id']}: exp={q['expected_card_id']} got={top1_id if accepted else None} "
            f"({top1_score}) pass={ok}"
        )

    summary = {
        "total": len(items),
        "in_scope": len(in_scope),
        "out_of_scope": len(oos),
        "frozen_threshold": settings.score_threshold,
        "strict_rank1_pct": round(100.0 * strict_r1 / len(in_scope), 1),
        "acceptable_rank1_pct": round(100.0 * accept_r1 / len(in_scope), 1),
        "top3_recall_pct": round(100.0 * top3_hits / len(in_scope), 1),
        "oos_refusal_pct": round(100.0 * oos_refused / len(oos), 1),
        "mh_leaks": mh_leaks,
        "keyword_acceptable_rank1_pct": round(100.0 * kw_accept_r1 / len(in_scope), 1),
        "keyword_oos_refusal_pct": round(100.0 * kw_oos_refused / len(oos), 1),
        "cases": cases,
    }
    (ROOT / "evaluation" / "unseen_test_results.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(
        f"Unseen Frozen Held-Out Summary (T={settings.score_threshold}): "
        f"strict={strict_r1}/{len(in_scope)} ({summary['strict_rank1_pct']}%), "
        f"acceptable={accept_r1}/{len(in_scope)} ({summary['acceptable_rank1_pct']}%), "
        f"top3={top3_hits}/{len(in_scope)} ({summary['top3_recall_pct']}%), "
        f"oos={oos_refused}/{len(oos)} ({summary['oos_refusal_pct']}%), mh_leaks={mh_leaks}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
