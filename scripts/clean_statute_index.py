"""Clean repealed statutory sections from Layer-2 index (zero AI/API calls).

Removes:
1. Indian Contract Act, 1872 Sections 76-123 (repealed by Sale of Goods Act, 1930).
2. Repealed standalone Labour Acts subsumed on 2025-11-21 by Code on Social Security, 2020:
   - Employees' Provident Funds and Miscellaneous Provisions Act, 1952
   - Payment of Gratuity Act, 1972
   - Maternity Benefit Act, 1961
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CHUNKS_PATH = ROOT / "data" / "statute_chunks.json"
META_PATH = ROOT / "data" / "statute_meta.json"
VECTORS_PATH = ROOT / "data" / "statute_vectors.npz"

REPEALED_ACTS = {
    "Employees' Provident Funds and Miscellaneous Provisions Act, 1952",
    "Payment of Gratuity Act, 1972",
    "Maternity Benefit Act, 1961",
}

_SEC_NUM_RE = re.compile(r"(\d+)")


def is_repealed_contract_section(act_name: str, section: str) -> bool:
    if act_name != "Indian Contract Act, 1872":
        return False
    m = _SEC_NUM_RE.search(section)
    if not m:
        return False
    num = int(m.group(1))
    return 76 <= num <= 123


def main() -> int:
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    chunks = meta["chunks"]
    vecs = np.load(VECTORS_PATH)["statute_vectors"].astype(np.float32)
    assert len(chunks) == vecs.shape[0], "Mismatch between statute_meta and statute_vectors"

    keep_indices: list[int] = []
    removed_counts: Counter[str] = Counter()
    for i, c in enumerate(chunks):
        act = c["act_name"]
        sec = c["section"]
        if act in REPEALED_ACTS:
            removed_counts[f"repealed_act:{act}"] += 1
            continue
        if is_repealed_contract_section(act, sec):
            removed_counts["contract_sec_76_123"] += 1
            continue
        keep_indices.append(i)

    new_chunks = [chunks[i] for i in keep_indices]
    new_vecs = vecs[keep_indices]

    meta["chunk_count"] = len(new_chunks)
    meta["chunks"] = new_chunks
    META_PATH.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if CHUNKS_PATH.exists():
        raw_chunks = json.loads(CHUNKS_PATH.read_text(encoding="utf-8"))
        if len(raw_chunks) == len(chunks):
            new_raw = [raw_chunks[i] for i in keep_indices]
            CHUNKS_PATH.write_text(
                json.dumps(new_raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
            )

    np.savez_compressed(VECTORS_PATH, statute_vectors=new_vecs)

    unique_secs_by_act: dict[str, set[str]] = {}
    chunks_by_act: Counter[str] = Counter()
    for c in new_chunks:
        chunks_by_act[c["act_name"]] += 1
        unique_secs_by_act.setdefault(c["act_name"], set()).add(c["section"])

    print("Removed:", dict(removed_counts))
    print(
        f"Remaining: {len(new_chunks)} chunks across "
        f"{sum(len(v) for v in unique_secs_by_act.values())} unique sections "
        f"and {len(chunks_by_act)} active Central Acts"
    )
    for act, cnt in chunks_by_act.most_common():
        print(f"  {act}: {len(unique_secs_by_act[act])} sections ({cnt} chunks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
