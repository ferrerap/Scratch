#!/usr/bin/env python3
"""[Run 2 version: dedupes against Run 1 + Run 2 hashes; stores under originals_run2/new_collection]
Download (or ingest) one authentic document, hash it, deduplicate it, store it
in the corpus and append a document-register record.

Usage examples
--------------
  python3 fetch_doc.py --agent A --source-id SRC-SEC-EDGAR \
      --url "https://www.sec.gov/Archives/edgar/data/.../ex10-1.htm" \
      --meta '{"document_type":"power_purchase_agreement","project_id":"PRJ-..."}'

  # Ingest a file you already downloaded some other way (e.g. a browser download):
  python3 fetch_doc.py --agent A --source-id SRC-X --local-file /path/f.pdf \
      --url "https://original/source/url" --meta @meta.json

Prints one JSON line: {"status": "stored"|"duplicate"|"failed"|"skipped_too_large", ...}

Machine-computed fields (sha256, size, mime, page_count, text-layer probe,
retrieval_date, storage_path) are filled by this script. Everything passed via
--meta is agent-supplied metadata; unknown values must be left as "unknown".
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_common import (  # Run 2 paths
    run1_hashes,  # noqa: E402
    AGENTS_DIR, CORPUS, DUPLICATES, FAILED, HASH_INDEX, ROOT, UNKNOWN, USER_AGENT,
    append_jsonl, load_lock, read_jsonl, release_lock, safe_filename, sha256_file, utcnow,
)

DOC_FIELDS_DEFAULTS = {
    "document_type": UNKNOWN,
    "document_subtype": UNKNOWN,
    "title": UNKNOWN,
    "project_id": UNKNOWN,
    "project_name": UNKNOWN,
    "project_aliases": [],
    "technology": UNKNOWN,
    "project_scale": UNKNOWN,
    "location": {"state": UNKNOWN, "county": UNKNOWN, "other": UNKNOWN},
    "document_date": UNKNOWN,
    "document_version": UNKNOWN,
    "issuing_organization_or_parties": UNKNOWN,
    "development_stage": UNKNOWN,
    "docket_or_filing_ids": [],
    "landing_page_url": UNKNOWN,
    "relationships": [],
    "research_suitability": {},
    "usage_rights": UNKNOWN,
    "uncertainties": [],
    "notes": "",
}


def parse_meta(s):
    if not s:
        return {}
    if s.startswith("@"):
        with open(s[1:], encoding="utf-8") as f:
            return json.load(f)
    return json.loads(s)


def filename_from_response(resp, url):
    cd = resp.headers.get("Content-Disposition", "")
    m = re.search(r"filename\*=(?:UTF-8'')?([^;]+)", cd, re.I)
    if m:
        return urllib.parse.unquote(m.group(1).strip().strip('"'))
    m = re.search(r'filename="?([^";]+)"?', cd, re.I)
    if m:
        return m.group(1).strip()
    path = urllib.parse.urlparse(resp.url or url).path
    base = os.path.basename(urllib.parse.unquote(path))
    return base or "document"


def probe_file(path):
    info = {"mime_type": UNKNOWN, "file_format": UNKNOWN, "page_count": UNKNOWN,
            "text_layer_probe": UNKNOWN}
    try:
        mime = subprocess.run(["file", "-b", "--mime-type", path], capture_output=True,
                              text=True, timeout=30).stdout.strip()
        info["mime_type"] = mime or UNKNOWN
    except Exception:
        pass
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    info["file_format"] = ext or UNKNOWN
    if info["mime_type"] == "application/pdf":
        info["file_format"] = "pdf"
        try:
            out = subprocess.run(["pdfinfo", path], capture_output=True, text=True,
                                 timeout=60).stdout
            m = re.search(r"^Pages:\s+(\d+)", out, re.M)
            if m:
                info["page_count"] = int(m.group(1))
        except Exception:
            pass
        try:
            last = 5
            if isinstance(info["page_count"], int):
                last = min(5, info["page_count"])
            txt = subprocess.run(["pdftotext", "-f", "1", "-l", str(last), "-layout", path, "-"],
                                 capture_output=True, text=True, timeout=120).stdout
            n = len(re.sub(r"\s+", "", txt))
            pages = last if isinstance(last, int) and last > 0 else 1
            per_page = n / pages
            if per_page < 50:
                probe = "little-or-no-text-layer (likely scanned/image; OCR needed)"
            elif per_page < 400:
                probe = "sparse-text-layer (mixed or partly scanned / drawings)"
            else:
                probe = "text-layer-present"
            info["text_layer_probe"] = f"{probe}; ~{int(per_page)} non-space chars/page over first {pages} pages"
        except Exception as e:
            info["text_layer_probe"] = f"probe-failed: {e}"
    elif info["mime_type"].startswith("text/html"):
        info["file_format"] = "html"
        info["text_layer_probe"] = "html (text extractable; tables may need parsing)"
    elif info["mime_type"].startswith("text/"):
        info["text_layer_probe"] = "plain text"
    elif "zip" in info["mime_type"]:
        info["text_layer_probe"] = "archive (contents not expanded)"
    elif info["mime_type"].startswith("image/"):
        info["text_layer_probe"] = "image (OCR needed)"
    elif "spreadsheet" in info["mime_type"] or "excel" in info["mime_type"]:
        info["text_layer_probe"] = "spreadsheet"
    elif "word" in info["mime_type"] or "officedocument" in info["mime_type"]:
        info["text_layer_probe"] = "office document (text extractable)"
    return info


def download(url, dest_dir, max_mb, timeout, referer=None):
    import requests
    headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    if referer:
        headers["Referer"] = referer
    with requests.get(url, headers=headers, stream=True, timeout=timeout,
                      allow_redirects=True) as r:
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code} for {url}")
        clen = r.headers.get("Content-Length")
        if clen and int(clen) > max_mb * 1024 * 1024:
            return None, filename_from_response(r, url), int(clen), r.headers.get("Content-Type", "")
        fname = filename_from_response(r, url)
        fd, tmp = tempfile.mkstemp(dir=dest_dir)
        size = 0
        with os.fdopen(fd, "wb") as f:
            for chunk in r.iter_content(1 << 16):
                size += len(chunk)
                if size > max_mb * 1024 * 1024:
                    f.close()
                    os.remove(tmp)
                    return None, fname, size, r.headers.get("Content-Type", "")
                f.write(chunk)
        return tmp, fname, size, r.headers.get("Content-Type", "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agent", required=True)
    ap.add_argument("--source-id", required=True)
    ap.add_argument("--url", required=True, help="original source URL (always required)")
    ap.add_argument("--local-file", help="ingest an already-downloaded file instead of fetching")
    ap.add_argument("--filename", help="override original filename")
    ap.add_argument("--meta", help="JSON string or @file with agent-supplied metadata")
    ap.add_argument("--max-mb", type=float, default=80)
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--referer")
    a = ap.parse_args()

    meta = parse_meta(a.meta)
    tmpdir = os.path.join(ROOT, "shared", "tmp_downloads")
    os.makedirs(tmpdir, exist_ok=True)
    retrieval = utcnow()
    try:
        if a.local_file:
            fd, tmp = tempfile.mkstemp(dir=tmpdir)
            os.close(fd)
            shutil.copyfile(a.local_file, tmp)
            orig = a.filename or os.path.basename(a.local_file)
            size = os.path.getsize(tmp)
            ctype = ""
        else:
            tmp, orig, size, ctype = download(a.url, tmpdir, a.max_mb, a.timeout, a.referer)
            if a.filename:
                orig = a.filename
            if tmp is None:
                rec = {"status": "skipped_too_large", "url": a.url, "size_bytes": size,
                       "max_mb": a.max_mb, "agent": a.agent, "source_id": a.source_id,
                       "ts": retrieval}
                append_jsonl(FAILED, rec)
                print(json.dumps(rec))
                return
    except Exception as e:
        rec = {"status": "failed", "url": a.url, "error": str(e)[:500], "agent": a.agent,
               "source_id": a.source_id, "ts": retrieval}
        append_jsonl(FAILED, rec)
        print(json.dumps(rec))
        return

    digest = sha256_file(tmp)
    doc_id = "DOC-" + digest[:12]
    lf = load_lock(HASH_INDEX)
    try:
        existing = {r.get("sha256"): r for r in read_jsonl(HASH_INDEX)}
        r1 = run1_hashes().get(digest)
        if r1 and digest not in existing:
            os.remove(tmp)
            rec = {"status": "duplicate_of_run1", "doc_id": r1["doc_id"], "sha256": digest,
                   "existing_path": "run1:" + r1["storage_path"], "new_url": a.url,
                   "new_original_filename": orig, "agent": a.agent,
                   "source_id": a.source_id, "ts": retrieval}
            append_jsonl(DUPLICATES, rec)
            print(json.dumps(rec))
            return
        if digest in existing:
            os.remove(tmp)
            prev = existing[digest]
            rec = {"status": "duplicate", "doc_id": prev["doc_id"], "sha256": digest,
                   "existing_path": prev["storage_path"], "new_url": a.url,
                   "new_original_filename": orig, "agent": a.agent,
                   "source_id": a.source_id, "ts": retrieval}
            append_jsonl(DUPLICATES, rec)
            print(json.dumps(rec))
            return
        fname = f"{doc_id}__{safe_filename(orig)}"
        # make sure stored file keeps an extension that reflects content
        info_tmp = probe_file(tmp)
        if not os.path.splitext(fname)[1]:
            ext = {"application/pdf": ".pdf", "text/html": ".html", "text/plain": ".txt",
                   "application/zip": ".zip", "text/csv": ".csv"}.get(info_tmp["mime_type"], "")
            fname += ext
        dest_dir = os.path.join(CORPUS, a.source_id)
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, fname)
        shutil.move(tmp, dest)
        rel = os.path.relpath(dest, ROOT)
        append_jsonl(HASH_INDEX, {"sha256": digest, "doc_id": doc_id, "storage_path": rel,
                                  "agent": a.agent, "ts": retrieval})
    finally:
        release_lock(lf)

    info = probe_file(dest)
    rec = dict(DOC_FIELDS_DEFAULTS)
    rec.update(meta)
    rec.update({
        "doc_id": doc_id,
        "original_filename": orig,
        "storage_path": rel,
        "source_id": a.source_id,
        "source_url": a.url,
        "retrieval_date": retrieval,
        "sha256": digest,
        "file_size_bytes": os.path.getsize(dest),
        "http_content_type": ctype or UNKNOWN,
        "mime_type": info["mime_type"],
        "file_format": info["file_format"],
        "page_count": info["page_count"],
        "text_layer_probe": info["text_layer_probe"],
        "collected_by_agent": a.agent,
        "collection_run": "run2",
        "metadata_provenance": {
            "machine_computed": ["doc_id", "storage_path", "retrieval_date", "sha256",
                                 "file_size_bytes", "http_content_type", "mime_type",
                                 "file_format", "page_count", "text_layer_probe"],
            "agent_assessed": sorted(meta.keys()),
        },
    })
    append_jsonl(os.path.join(AGENTS_DIR, a.agent, "documents.jsonl"), rec)
    print(json.dumps({"status": "stored", "doc_id": doc_id, "storage_path": rel,
                      "sha256": digest, "page_count": info["page_count"],
                      "mime_type": info["mime_type"], "size": rec["file_size_bytes"],
                      "text_layer_probe": info["text_layer_probe"]}))


if __name__ == "__main__":
    main()
