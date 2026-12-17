"""Download official Indian Bare Act PDFs listed in data/pdf_manifest.json."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import quote_plus, urljoin

import httpx

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "data" / "pdf_manifest.json"
PDF_DIR = ROOT / "data" / "pdfs"

_PDF_HREF_RE = re.compile(r'href=["\']([^"\']*?/bitstream/[^"\']+?\.pdf[^"\']*)["\']', re.I)
_HANDLE_HREF_RE = re.compile(r'href=["\'](/handle/123456789/\d+)["\']', re.I)


def is_valid_pdf(data: bytes) -> bool:
    return data.startswith(b"%PDF") and len(data) > 5_000


def resolve_indiacode_pdf(
    client: httpx.Client, url: str, search_query: str
) -> tuple[str, str] | None:
    """Resolve an IndiaCode handle or search query to a direct PDF bitstream URL."""
    candidates: list[str] = []
    if "/handle/" in url:
        candidates.append(url)
    else:
        search_url = f"https://www.indiacode.nic.in/simple-search?query={quote_plus(search_query)}"
        resp = client.get(search_url)
        if resp.status_code == 200:
            for m in _HANDLE_HREF_RE.finditer(resp.text):
                full_handle = urljoin("https://www.indiacode.nic.in", m.group(1))
                if full_handle not in candidates:
                    candidates.append(full_handle)
                    if len(candidates) >= 3:
                        break

    for handle_url in candidates:
        hresp = client.get(handle_url)
        if hresp.status_code != 200:
            continue
        m_pdf = _PDF_HREF_RE.search(hresp.text)
        if m_pdf:
            pdf_url = urljoin("https://www.indiacode.nic.in", m_pdf.group(1))
            return pdf_url, handle_url
    return None


def main() -> int:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
    }
    timeout = httpx.Timeout(connect=10.0, read=45.0, write=10.0, pool=10.0)

    updated = False
    ok_count = 0
    with httpx.Client(timeout=timeout, follow_redirects=True, headers=headers) as client:
        for entry in manifest:
            dest = PDF_DIR / entry["filename"]
            if dest.exists() and dest.stat().st_size > 5_000:
                print(f"[cached] {dest.name} ({dest.stat().st_size // 1024} KB)")
                ok_count += 1
                continue

            url = entry["official_url"]
            pdf_bytes: bytes | None = None
            resolved_url = url

            if url.lower().endswith(".pdf"):
                try:
                    resp = client.get(url)
                    if resp.status_code == 200 and is_valid_pdf(resp.content):
                        pdf_bytes = resp.content
                except Exception as exc:
                    print(f"[warn] direct fetch failed for {entry['id']}: {exc}")

            if pdf_bytes is None:
                try:
                    found = resolve_indiacode_pdf(client, url, entry["search_query"])
                    if found:
                        pdf_url, handle_url = found
                        resp = client.get(pdf_url)
                        if resp.status_code == 200 and is_valid_pdf(resp.content):
                            pdf_bytes = resp.content
                            resolved_url = pdf_url
                            entry["official_url"] = pdf_url
                            entry["handle_url"] = handle_url
                            updated = True
                except Exception as exc:
                    print(f"[warn] resolve failed for {entry['id']}: {exc}")

            if pdf_bytes is not None:
                dest.write_bytes(pdf_bytes)
                ok_count += 1
                print(f"[ok] {dest.name} ({len(pdf_bytes) // 1024} KB) <- {resolved_url}")
            else:
                print(f"[MISS] could not download {entry['id']} ({url})", file=sys.stderr)

    if updated:
        MANIFEST_PATH.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    print(f"Downloaded/verified {ok_count}/{len(manifest)} official PDFs in {PDF_DIR}")
    return 0 if ok_count > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
