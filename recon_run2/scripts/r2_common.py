"""Shared helpers for the Run 2 solar/storage document toolkit (adapted from Run 1 recon_common.py).

Run 2 changes: RUN2_ROOT layout; new originals go to originals_run2/new_collection/<SOURCE_ID>/;
deduplication checks BOTH the Run 1 baseline hashes (baseline_run1/registers/document_register.json)
and the Run 2 hash index, so a Run 1 original can never re-enter the corpus as a new document.

All registers are append-only JSONL files written under an exclusive file lock,
so several discovery agents can write concurrently. Consolidation (consolidate.py)
merges the per-agent files into the authoritative registers.
"""
import datetime as _dt
import fcntl
import hashlib
import json
import os
import re

ROOT = os.environ.get(
    "RUN2_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
CORPUS = os.path.join(ROOT, "originals_run2", "new_collection")
RUN1_DOC_REGISTER = os.path.join(ROOT, "baseline_run1", "registers", "document_register.json")
SHARED = os.path.join(ROOT, "shared")
AGENTS_DIR = os.path.join(SHARED, "agents")
DISCOVERY_REGISTER = os.path.join(SHARED, "discovery_register.jsonl")
HASH_INDEX = os.path.join(SHARED, "hash_index.jsonl")
DUPLICATES = os.path.join(SHARED, "duplicate_observations.jsonl")
FAILED = os.path.join(SHARED, "failed_downloads.jsonl")

UNKNOWN = "unknown"

# Generic client identity: no personal details are sent to outside services.
USER_AGENT = os.environ.get(
    "RECON_UA",
    "Mozilla/5.0 (X11; Linux x86_64) ResearchDocumentRecon/2.0 (non-commercial public-records research)",
)


def utcnow():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def append_jsonl(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    line = json.dumps(obj, ensure_ascii=False, sort_keys=False)
    with open(path, "a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            f.write(line + "\n")
            f.flush()
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def read_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                out.append({"_parse_error": str(e), "_line": i, "_raw": line[:500]})
    return out


def safe_filename(name, maxlen=150):
    name = os.path.basename(name or "").strip() or "document"
    name = re.sub(r"[^A-Za-z0-9._()\-]+", "_", name)
    name = re.sub(r"_+", "_", name).strip("._") or "document"
    if len(name) > maxlen:
        stem, ext = os.path.splitext(name)
        name = stem[: maxlen - len(ext)] + ext
    return name


def slug(s):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s.upper()).strip("-")
    return s


def load_lock(path):
    """Return an open lock handle (exclusive) on path+'.lock'."""
    lf = open(path + ".lock", "a")
    fcntl.flock(lf, fcntl.LOCK_EX)
    return lf


def release_lock(lf):
    fcntl.flock(lf, fcntl.LOCK_UN)
    lf.close()


_RUN1_HASHES = None


def run1_hashes():
    """sha256 -> Run 1 doc record summary (doc_id, storage_path, source_url)."""
    global _RUN1_HASHES
    if _RUN1_HASHES is None:
        _RUN1_HASHES = {}
        if os.path.exists(RUN1_DOC_REGISTER):
            with open(RUN1_DOC_REGISTER, encoding="utf-8") as f:
                for r in json.load(f):
                    _RUN1_HASHES[r["sha256"]] = {"doc_id": r["doc_id"], "storage_path": r["storage_path"],
                                                 "source_url": r.get("source_url")}
    return _RUN1_HASHES
