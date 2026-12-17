"""Build & embed Layer-2 Official Indian Central Statutes Index (26 Flagship Acts).

Sources (credited in README.md):
- `GSMS-B/indian-legal-sections-bns-bnss-bsa-2023` (Apache-2.0): BNS 2023, BNSS 2023, BSA 2023
- `kanoonhq/open-laws` (CC0-1.0): 23 active everyday Indian Central Acts
- Optional local PDFs parsed via `scripts/ingest_pdf.py` (data/pdfs/*.pdf)

Saves:
- `data/statute_chunks.json`
- `data/statute_vectors.npz` (full 2048-dim L2-normalized float32)
- `data/statute_meta.json`
"""

from __future__ import annotations

import asyncio
import gzip
import json
import re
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
from app.services.embedder import EmbedderError, Param2Embedder  # noqa: E402
from scripts.ingest_pdf import (  # noqa: E402
    MANIFEST_PATH,
    PDF_DIR,
    parse_act_sections,
    split_long_section,
)

OPEN_LAWS_PATH = ROOT / "data" / "external" / "indian_central_acts_complete.jsonl.gz"
BNS_JSON_PATH = ROOT / "data" / "external" / "bns_bnss_bsa_sections.json"

CHUNKS_PATH = ROOT / "data" / "statute_chunks.json"
STATUTE_VECTORS_PATH = ROOT / "data" / "statute_vectors.npz"
STATUTE_META_PATH = ROOT / "data" / "statute_meta.json"
STATUTE_CKPT_PATH = ROOT / "data" / "statute_ckpt.npz"

BATCH_SIZE = 8
MAX_CONCURRENCY = 4

# Target everyday active Central Acts from kanoonhq/open-laws (excludes repealed IPC/CrPC/1936/1986)
OPEN_LAWS_ACT_CONFIG: dict[str, dict] = {
    "A2019-35": {
        "act_name": "Consumer Protection Act, 2019",
        "replaces": "Consumer Protection Act, 1986",
        "effective_from": "2020-07-20",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2000-21": {
        "act_name": "Information Technology Act, 2000",
        "replaces": None,
        "effective_from": "2000-10-17",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2005-22": {
        "act_name": "Right to Information Act, 2005",
        "replaces": None,
        "effective_from": "2005-10-12",
        "url": "https://rtionline.gov.in/",
    },
    "A1881-26": {
        "act_name": "Negotiable Instruments Act, 1881",
        "replaces": None,
        "effective_from": "1882-03-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2005-43": {
        "act_name": "Protection of Women from Domestic Violence Act, 2005",
        "replaces": None,
        "effective_from": "2006-10-26",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2007-56": {
        "act_name": "Maintenance and Welfare of Parents and Senior Citizens Act, 2007",
        "replaces": None,
        "effective_from": "2007-12-31",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2013-14": {
        "act_name": "POSH Act, 2013",
        "replaces": None,
        "effective_from": "2013-12-09",
        "url": "https://shebox.wcd.gov.in/",
    },
    "A1872-9": {
        "act_name": "Indian Contract Act, 1872",
        "replaces": None,
        "effective_from": "1872-09-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1963-36": {
        "act_name": "Limitation Act, 1963",
        "replaces": None,
        "effective_from": "1964-01-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1988-59": {
        "act_name": "Motor Vehicles Act, 1988",
        "replaces": None,
        "effective_from": "1989-07-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2016-16": {
        "act_name": "Real Estate (Regulation and Development) Act, 2016 (RERA)",
        "replaces": None,
        "effective_from": "2016-05-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1955-25": {
        "act_name": "Hindu Marriage Act, 1955",
        "replaces": None,
        "effective_from": "1955-05-18",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1954-43": {
        "act_name": "Special Marriage Act, 1954",
        "replaces": None,
        "effective_from": "1955-01-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1961-28": {
        "act_name": "Dowry Prohibition Act, 1961",
        "replaces": None,
        "effective_from": "1961-07-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2012-32": {
        "act_name": "Protection of Children from Sexual Offences (POCSO) Act, 2012",
        "replaces": None,
        "effective_from": "2012-11-14",
        "url": "https://www.indiacode.nic.in/",
    },
    "A2016-2": {
        "act_name": "Juvenile Justice (Care and Protection of Children) Act, 2015",
        "replaces": None,
        "effective_from": "2016-01-15",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1961-53": {
        "act_name": "Maternity Benefit Act, 1961",
        "replaces": None,
        "effective_from": "1961-12-12",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1972-39": {
        "act_name": "Payment of Gratuity Act, 1972",
        "replaces": None,
        "effective_from": "1972-09-16",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1952-19": {
        "act_name": "Employees' Provident Funds and Miscellaneous Provisions Act, 1952",
        "replaces": None,
        "effective_from": "1952-03-04",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1987-39": {
        "act_name": "Legal Services Authorities Act, 1987",
        "replaces": None,
        "effective_from": "1995-11-09",
        "url": "https://nalsa.gov.in/",
    },
    "A2019-21": {
        "act_name": "Banning of Unregulated Deposit Schemes Act, 2019",
        "replaces": None,
        "effective_from": "2019-02-21",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1882-4": {
        "act_name": "Transfer of Property Act, 1882",
        "replaces": None,
        "effective_from": "1882-07-01",
        "url": "https://www.indiacode.nic.in/",
    },
    "A1996-26": {
        "act_name": "Arbitration and Conciliation Act, 1996",
        "replaces": None,
        "effective_from": "1996-08-22",
        "url": "https://www.indiacode.nic.in/",
    },
}

_BNS_ACT_META = {
    "BNS 2023": {
        "act_id": "A2023-45",
        "act_name": "Bharatiya Nyaya Sanhita, 2023 (BNS)",
        "replaces": "Indian Penal Code, 1860 (IPC)",
        "effective_from": "2024-07-01",
    },
    "BNSS 2023": {
        "act_id": "A2023-46",
        "act_name": "Bharatiya Nagarik Suraksha Sanhita, 2023 (BNSS)",
        "replaces": "Code of Criminal Procedure, 1973 (CrPC)",
        "effective_from": "2024-07-01",
    },
    "BSA 2023": {
        "act_id": "A2023-47",
        "act_name": "Bharatiya Sakshya Adhiniyam, 2023 (BSA)",
        "replaces": "Indian Evidence Act, 1872",
        "effective_from": "2024-07-01",
    },
}

_CONTEXT_PREFIX_RE = re.compile(r"^\[Context:.*?\]\s*", re.DOTALL)


def collect_bns_bnss_bsa_chunks(seen_ids: set[str]) -> list[dict]:
    if not BNS_JSON_PATH.exists():
        return []
    raw = json.loads(BNS_JSON_PATH.read_text(encoding="utf-8"))
    chunks: list[dict] = []

    for row in raw:
        meta = _BNS_ACT_META.get(row["act"])
        if not meta:
            continue
        sec_num = str(row["section_number"]).strip()
        heading = str(row.get("section_title") or f"Section {sec_num}").strip()
        clean_text = _CONTEXT_PREFIX_RE.sub("", row["text"]).strip()
        clean_text = " ".join(clean_text.split())
        if len(clean_text) < 35:
            continue

        parts = split_long_section(clean_text, max_chars=1400)
        for p_idx, part_text in enumerate(parts, start=1):
            suffix = f"-p{p_idx}" if len(parts) > 1 else ""
            cid = f"{meta['act_id'].lower()}-sec-{sec_num.lower()}{suffix}"
            if cid in seen_ids:
                cid = f"{cid}-{len(seen_ids)}"
            seen_ids.add(cid)

            embed_text = f"{meta['act_name']} | Section {sec_num} ({heading}): {part_text}"
            chunks.append(
                {
                    "chunk_id": cid,
                    "act_id": meta["act_id"],
                    "act_name": meta["act_name"],
                    "jurisdiction": "IN",
                    "section": f"Section {sec_num}",
                    "heading": heading[:140],
                    "text": part_text,
                    "embed_text": embed_text,
                    "official_url": "https://www.indiacode.nic.in/",
                    "replaces": meta["replaces"],
                    "effective_from": meta["effective_from"],
                }
            )
    return chunks


def collect_open_laws_chunks(seen_ids: set[str]) -> list[dict]:
    if not OPEN_LAWS_PATH.exists():
        return []
    chunks: list[dict] = []
    with gzip.open(OPEN_LAWS_PATH, "rt", encoding="utf-8") as fh:
        for line in fh:
            act = json.loads(line)
            act_id = act["act_id"]
            cfg = OPEN_LAWS_ACT_CONFIG.get(act_id)
            if not cfg:
                continue
            for sec in act.get("sections", []):
                sec_raw = str(sec.get("section_number") or "").strip().rstrip(".")
                sec_clean = re.sub(r"^Section\s+", "", sec_raw, flags=re.IGNORECASE).strip()
                if not sec_clean:
                    continue
                heading = " ".join(str(sec.get("heading") or f"Section {sec_clean}").split())
                full_text = " ".join(str(sec.get("full_text") or "").split())
                if len(full_text) < 35:
                    continue

                parts = split_long_section(full_text, max_chars=1400)
                for p_idx, part_text in enumerate(parts, start=1):
                    suffix = f"-p{p_idx}" if len(parts) > 1 else ""
                    slug_sec = re.sub(r"[^a-z0-9]+", "-", sec_clean.lower()).strip("-")
                    cid = f"{act_id.lower()}-sec-{slug_sec}{suffix}"
                    if cid in seen_ids:
                        cid = f"{cid}-{len(seen_ids)}"
                    seen_ids.add(cid)

                    embed_text = f"{cfg['act_name']} | Section {sec_clean} ({heading}): {part_text}"
                    chunks.append(
                        {
                            "chunk_id": cid,
                            "act_id": act_id,
                            "act_name": cfg["act_name"],
                            "jurisdiction": "IN",
                            "section": f"Section {sec_clean}",
                            "heading": heading[:140],
                            "text": part_text,
                            "embed_text": embed_text,
                            "official_url": cfg["url"],
                            "replaces": cfg["replaces"],
                            "effective_from": cfg["effective_from"],
                        }
                    )
    return chunks


def collect_local_pdf_chunks(seen_ids: set[str]) -> list[dict]:
    if not MANIFEST_PATH.exists() or not PDF_DIR.exists():
        return []
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    chunks: list[dict] = []
    for entry in manifest:
        pdf_path = PDF_DIR / entry["filename"]
        if not pdf_path.exists():
            continue
        parsed = parse_act_sections(pdf_path, entry)
        for c in parsed:
            if c["chunk_id"] in seen_ids:
                continue
            seen_ids.add(c["chunk_id"])
            chunks.append(c)
    return chunks


def load_ckpt() -> dict[str, np.ndarray]:
    if not STATUTE_CKPT_PATH.exists():
        return {}
    data = np.load(STATUTE_CKPT_PATH)
    return {k: data[k].astype(np.float32) for k in data.files}


def save_ckpt(ckpt: dict[str, np.ndarray]) -> None:
    tmp = STATUTE_CKPT_PATH.with_name("statute_ckpt_tmp.npz")
    np.savez_compressed(tmp, **ckpt)
    tmp.replace(STATUTE_CKPT_PATH)


async def embed_with_retry(
    embedder: Param2Embedder,
    batch: list[str],
    sem: asyncio.Semaphore,
) -> np.ndarray:
    delays = (2.0, 5.0, 10.0, 15.0)
    async with sem:
        for attempt in range(len(delays) + 1):
            try:
                return await embedder.embed_texts(batch, is_query=False, target_dim=None)
            except EmbedderError as exc:
                if attempt == len(delays):
                    raise
                wait_s = delays[attempt]
                print(f"[statute retry {attempt + 1}/{len(delays)}] {exc}; sleeping {wait_s:.0f}s")
                await asyncio.sleep(wait_s)
    raise RuntimeError("unreachable")


async def run() -> int:
    seen_ids: set[str] = set()
    bns_chunks = collect_bns_bnss_bsa_chunks(seen_ids)
    open_chunks = collect_open_laws_chunks(seen_ids)
    pdf_chunks = collect_local_pdf_chunks(seen_ids)

    all_chunks = bns_chunks + open_chunks + pdf_chunks
    print(
        f"Collected statutory chunks: BNS/BNSS/BSA={len(bns_chunks)}, "
        f"Open-Laws={len(open_chunks)}, Local-PDFs={len(pdf_chunks)}, "
        f"Total={len(all_chunks)}"
    )
    if not all_chunks:
        print("ERROR: No statutory chunks found", file=sys.stderr)
        return 1

    CHUNKS_PATH.write_text(
        json.dumps(all_chunks, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    settings = get_settings()
    if not settings.bharatgen_api_key:
        print("ERROR: BHARATGEN_API_KEY missing in .env", file=sys.stderr)
        return 1

    texts = [c["embed_text"] for c in all_chunks]
    batches = [texts[i : i + BATCH_SIZE] for i in range(0, len(texts), BATCH_SIZE)]
    total = len(batches)
    ckpt = load_ckpt()
    ckpt_lock = asyncio.Lock()
    sem = asyncio.Semaphore(MAX_CONCURRENCY)

    done_init = sum(1 for i in range(total) if f"st_{i}" in ckpt)
    print(
        f"Embedding {len(texts)} statute chunks ({total} batches, concurrency={MAX_CONCURRENCY}); "
        f"resuming {done_init}/{total}"
    )

    t0 = time.perf_counter()
    offline_cfg = settings.model_copy(update={"embed_read_timeout_s": 45.0, "embedding_dim": 2048})
    timeout = httpx.Timeout(connect=5.0, read=45.0, write=10.0, pool=10.0)
    async with httpx.AsyncClient(timeout=timeout) as client:
        embedder = Param2Embedder(offline_cfg, client=client)

        async def run_one(idx: int, batch: list[str]) -> None:
            key = f"st_{idx}"
            if key in ckpt:
                return
            vecs = await embed_with_retry(embedder, batch, sem)
            async with ckpt_lock:
                ckpt[key] = vecs
                if len(ckpt) % 10 == 0 or len(ckpt) == total:
                    save_ckpt(ckpt)
                done = sum(1 for j in range(total) if f"st_{j}" in ckpt)
                if done % 25 == 0 or done == total:
                    print(f"[statutes] completed {done}/{total} batches")

        await asyncio.gather(*(run_one(i, b) for i, b in enumerate(batches)))

    matrix = np.vstack([ckpt[f"st_{i}"] for i in range(total)]).astype(np.float32)
    np.savez_compressed(STATUTE_VECTORS_PATH, statute_vectors=matrix)

    meta = {
        "model": settings.bharatgen_model,
        "raw_dim": int(matrix.shape[1]),
        "built_at": datetime.now(UTC).isoformat(),
        "chunk_count": len(all_chunks),
        "chunks": [
            {
                "chunk_id": c["chunk_id"],
                "act_id": c["act_id"],
                "act_name": c["act_name"],
                "jurisdiction": c["jurisdiction"],
                "section": c["section"],
                "heading": c["heading"],
                "official_url": c["official_url"],
                "replaces": c.get("replaces"),
                "effective_from": c.get("effective_from"),
                "text": c["text"],
            }
            for c in all_chunks
        ],
    }
    STATUTE_META_PATH.write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    if STATUTE_CKPT_PATH.exists():
        STATUTE_CKPT_PATH.unlink()

    elapsed = time.perf_counter() - t0
    size_mb = STATUTE_VECTORS_PATH.stat().st_size / (1024 * 1024)
    print(
        f"Saved {STATUTE_VECTORS_PATH.name} ({size_mb:.2f} MB, shape={matrix.shape}) "
        f"in {elapsed:.1f}s"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run()))
