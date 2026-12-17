"""Legal-aware Bare Act PDF chunker & resumable Param 2 embedder (Layer 2).

Reads official Bare Act PDFs listed in data/pdf_manifest.json from data/pdfs/,
strips IndiaCode/Gazette headers and the opening Arrangement of Sections (TOC),
splits cleanly along statutory Section boundaries, writes data/statute_chunks.json,
and embeds them with Param 2 (resumable, Semaphore(3)) into data/statute_vectors.npz.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import httpx
import numpy as np
import pymupdf as fitz

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import get_settings  # noqa: E402
from app.services.embedder import EmbedderError, Param2Embedder  # noqa: E402

PDF_DIR = ROOT / "data" / "pdfs"
MANIFEST_PATH = ROOT / "data" / "pdf_manifest.json"
CHUNKS_PATH = ROOT / "data" / "statute_chunks.json"
STATUTE_VECTORS_PATH = ROOT / "data" / "statute_vectors.npz"
STATUTE_META_PATH = ROOT / "data" / "statute_meta.json"
STATUTE_CKPT_PATH = ROOT / "data" / "statute_ckpt.npz"

BATCH_SIZE = 8
MAX_CONCURRENCY = 3
MAX_CHUNK_CHARS = 1400

_NOISE_LINE_RE = re.compile(
    r"^(?:"
    r"\d{1,4}"
    r"|_+"
    r"|THE\s+GAZETTE\s+OF\s+INDIA.*"
    r"|EXTRAORDINARY"
    r"|PART\s+II[—\-–\s]*SECTION.*"
    r"|SEC\.\s*\d+\]"
    r"|MINISTRY\s+OF\s+LAW.*"
    r"|PUBLISHED\s+BY\s+AUTHORITY"
    r"|New\s+Delhi,.*"
    r")$",
    re.IGNORECASE,
)

# Matches statutory section starts like "17. Time limit..." or "318. (1) Whoever..."
_SECTION_START_RE = re.compile(
    r"(?m)^(?P<sec>\d{1,3}[A-Z]?)\.\s+(?=(?:\(\d+\)|[A-Z“\"']))"
)

_SUBSEC_SPLIT_RE = re.compile(r"(?m)(?=^\(\d+[A-Za-z]?\)\s+)")


def extract_clean_pdf_text(pdf_path: Path) -> str:
    doc = fitz.open(pdf_path)
    pages_text: list[str] = []
    for page in doc:
        raw = page.get_text("text")
        lines = []
        for line in raw.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            if _NOISE_LINE_RE.match(stripped):
                continue
            lines.append(stripped)
        if lines:
            pages_text.append("\n".join(lines))
    full = "\n".join(pages_text)

    # Strip opening Arrangement of Sections (Table of Contents) if present
    toc_idx = full.find("ARRANGEMENT OF SECTIONS")
    if toc_idx != -1 and toc_idx < 15000:
        # Enacting body typically begins with "BE it enacted" or "1. Short title" / "1. (1)"
        body_match = re.search(
            r"(?im)(?:BE\s+it\s+enacted\s+by\s+Parliament|^\s*1\.\s*(?:\(\s*1\s*\)|Short\s+title))",
            full[toc_idx:],
        )
        if body_match:
            full = full[toc_idx + body_match.start() :]

    # Fix hyphenated line breaks across PDF lines
    full = re.sub(r"(\w)-\n(\w)", r"\1\2", full)
    return full


def split_long_section(text: str, max_chars: int = MAX_CHUNK_CHARS) -> list[str]:
    if len(text) <= max_chars:
        return [text]

    parts: list[str] = []
    sub_blocks = [b.strip() for b in _SUBSEC_SPLIT_RE.split(text) if b.strip()]
    if len(sub_blocks) <= 1:
        # Sentence-aware split fallback
        words = text.split()
        buf: list[str] = []
        cur_len = 0
        for w in words:
            if cur_len + len(w) + 1 > max_chars and buf:
                parts.append(" ".join(buf))
                buf = [w]
                cur_len = len(w)
            else:
                buf.append(w)
                cur_len += len(w) + 1
        if buf:
            parts.append(" ".join(buf))
        return parts

    cur = ""
    for block in sub_blocks:
        if len(cur) + len(block) + 1 <= max_chars:
            cur = f"{cur}\n{block}".strip()
        else:
            if cur:
                parts.append(cur)
            if len(block) > max_chars:
                parts.extend(split_long_section(block, max_chars=max_chars))
                cur = ""
            else:
                cur = block
    if cur:
        parts.append(cur)
    return parts


def parse_act_sections(pdf_path: Path, entry: dict) -> list[dict]:
    full_text = extract_clean_pdf_text(pdf_path)
    matches = list(_SECTION_START_RE.finditer(full_text))
    if not matches:
        return []

    chunks: list[dict] = []
    seen_chunk_ids: set[str] = set()

    for idx, m in enumerate(matches):
        sec_num = m.group("sec")
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(full_text)
        raw_sec = " ".join(full_text[start:end].split())
        if len(raw_sec) < 45:
            continue

        # Extract short heading snippet from first sentence/line if short
        first_period = raw_sec.find(". ", len(sec_num) + 2)
        heading = (
            raw_sec[len(sec_num) + 2 : first_period].strip()[:120]
            if 0 < first_period < 120
            else f"Section {sec_num}"
        )

        sub_parts = split_long_section(raw_sec)
        for part_idx, part_text in enumerate(sub_parts, start=1):
            suffix = f"-p{part_idx}" if len(sub_parts) > 1 else ""
            chunk_id = f"{entry['id']}-sec-{sec_num.lower()}{suffix}"
            if chunk_id in seen_chunk_ids:
                # Handle duplicate section numbers (e.g., amendments/schedules) safely
                chunk_id = f"{chunk_id}-{idx}"
            seen_chunk_ids.add(chunk_id)

            embed_text = f"{entry['act_name']} | Section {sec_num}: {part_text}"
            chunks.append(
                {
                    "chunk_id": chunk_id,
                    "act_id": entry["id"],
                    "act_name": entry["act_name"],
                    "year": entry["year"],
                    "jurisdiction": entry["jurisdiction"],
                    "section": f"Section {sec_num}",
                    "heading": heading,
                    "text": part_text,
                    "embed_text": embed_text,
                    "official_url": entry["official_url"],
                    "replaces": entry.get("replaces"),
                    "effective_from": entry.get("effective_from"),
                }
            )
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


async def embed_chunks(chunks: list[dict]) -> None:
    settings = get_settings()
    if not settings.bharatgen_api_key:
        raise RuntimeError("BHARATGEN_API_KEY missing in .env")

    texts = [c["embed_text"] for c in chunks]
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
    offline_cfg = settings.model_copy(
        update={"embed_read_timeout_s": 45.0, "embedding_dim": 2048}
    )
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
                save_ckpt(ckpt)
                done = sum(1 for j in range(total) if f"st_{j}" in ckpt)
                if done % 10 == 0 or done == total:
                    print(f"[statutes] completed {done}/{total} batches")

        await asyncio.gather(*(run_one(i, b) for i, b in enumerate(batches)))

    matrix = np.vstack([ckpt[f"st_{i}"] for i in range(total)]).astype(np.float32)
    np.savez_compressed(STATUTE_VECTORS_PATH, statute_vectors=matrix)

    meta = {
        "model": settings.bharatgen_model,
        "raw_dim": int(matrix.shape[1]),
        "built_at": datetime.now(UTC).isoformat(),
        "chunk_count": len(chunks),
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
            for c in chunks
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Chunk & embed official Indian Bare Act PDFs")
    parser.add_argument("--parse-only", action="store_true", help="Only extract & chunk PDFs")
    args = parser.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    all_chunks: list[dict] = []
    for entry in manifest:
        pdf_path = PDF_DIR / entry["filename"]
        if not pdf_path.exists():
            print(f"SKIP missing PDF: {pdf_path.name}")
            continue
        chunks = parse_act_sections(pdf_path, entry)
        print(f"Parsed {pdf_path.name}: {len(chunks)} statutory chunks ({entry['jurisdiction']})")
        all_chunks.extend(chunks)

    if not all_chunks:
        print("ERROR: Zero statute chunks parsed. Check data/pdfs/.", file=sys.stderr)
        return 1

    CHUNKS_PATH.write_text(
        json.dumps(all_chunks, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Total statute chunks written: {len(all_chunks)} -> {CHUNKS_PATH.name}")

    if not args.parse_only:
        asyncio.run(embed_chunks(all_chunks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
