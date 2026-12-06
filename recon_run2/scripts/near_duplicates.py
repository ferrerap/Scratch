#!/usr/bin/env python3
"""Transparent text-level near-duplicate / version detection over locally available originals.

Method (deterministic, documented):
  1. Text: pdftotext -layout for PDFs (first 60 pages), raw text for html/xml/txt/csv (tags stripped for html/xml);
     other formats are skipped (reported). Text is cached under text_cache/<DOC_ID>.txt.
  2. Normalise: lowercase, keep [a-z0-9] tokens, collapse whitespace; drop documents with < 150 tokens (reported).
  3. Shingles: word 5-grams, hashed with blake2b-64 (stable across runs).
  4. MinHash: 128 hash functions h_k(x) = mix((x XOR a_k) * 0x9E3779B97F4A7C15 mod 2^64), a_k from seed 20261206; LSH 32 bands x 4 rows -> candidate pairs.
  5. Confirm: exact Jaccard on shingle sets and containment (|A∩B| / min(|A|,|B|)) for each candidate pair.
  6. Classify: jaccard >= 0.90 -> near_identical_text; containment >= 0.80 -> one_contains_other (e.g. an exhibit
     inside a filing set, or a document embedded in a larger compilation); jaccard >= 0.50 -> substantial_overlap
     (possible version/redline/amendment). Byte-identical files cannot occur (SHA-256 dedup).
Findings are CANDIDATES for version/relationship review: nothing is deleted or merged, and different versions,
redlines and attachments are preserved as separate originals.

Usage: python3 near_duplicates.py [--register registers/document_register_v2.json] [--out registers/near_duplicates.json]
"""
import argparse
import hashlib
import itertools
import json
import os
import re
import subprocess
from collections import defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TC = os.path.join(ROOT, "text_cache")
MULT = np.uint64(0x9E3779B97F4A7C15)  # odd 64-bit multiplier
NPERM, BANDS = 128, 32
ROWS = NPERM // BANDS


def local_file(d):
    did = d["doc_id"]
    cands = []
    sp = d.get("storage_path", "")
    if sp.startswith("originals_run2/"):
        cands.append(os.path.join(ROOT, sp))
    base = os.path.basename(sp)
    for sub in ("originals_run2/recovered_run1",):
        cands.append(os.path.join(ROOT, sub, d.get("source_id", ""), base))
    ext = os.path.splitext(sp)[1]
    cands.append(os.path.join(ROOT, "cache_refetch", did + (ext if len(ext) <= 6 else "")))
    for c in cands:
        if os.path.exists(c):
            return c
    return None


def extract(d, path):
    out = os.path.join(TC, d["doc_id"] + ".txt")
    if os.path.exists(out):
        return open(out, encoding="utf-8", errors="ignore").read()
    mime = str(d.get("mime_type", ""))
    txt = ""
    try:
        if mime == "application/pdf" or path.lower().endswith(".pdf"):
            txt = subprocess.run(["pdftotext", "-l", "60", "-layout", path, "-"], capture_output=True, text=True,
                                 timeout=180).stdout
        elif any(x in mime for x in ("html", "xml", "text", "csv")) or path.lower().endswith((".htm", ".html", ".xml", ".txt", ".csv")):
            raw = open(path, encoding="utf-8", errors="ignore").read()
            txt = re.sub(r"<[^>]+>", " ", raw) if ("html" in mime or "xml" in mime or path.lower().endswith((".htm", ".html", ".xml"))) else raw
    except Exception:
        txt = ""
    os.makedirs(TC, exist_ok=True)
    open(out, "w", encoding="utf-8").write(txt)
    return txt


def shingles(txt):
    toks = re.findall(r"[a-z0-9]+", txt.lower())
    if len(toks) < 150:
        return None, len(toks)
    toks = toks[:120000]
    s = {int.from_bytes(hashlib.blake2b(" ".join(toks[i:i + 5]).encode(), digest_size=8).digest(), "little") >> 3
         for i in range(len(toks) - 4)}
    return np.fromiter(s, dtype=np.uint64), len(toks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--register", default=os.path.join(ROOT, "registers", "document_register_v2.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "registers", "near_duplicates.json"))
    a = ap.parse_args()
    docs = json.load(open(a.register))
    rng = np.random.default_rng(20261206)
    A = rng.integers(1, 2**63 - 1, NPERM, dtype=np.uint64)
    sigs, sets, info, skipped = {}, {}, {}, defaultdict(list)
    for d in docs:
        p = local_file(d)
        if not p:
            skipped["no_local_copy"].append(d["doc_id"]); continue
        txt = extract(d, p)
        sh, n = shingles(txt)
        if sh is None:
            skipped["too_little_text(<150 tokens; scans/images/spreadsheets/zips)"].append(d["doc_id"]); continue
        sig = np.full(NPERM, np.iinfo(np.uint64).max, dtype=np.uint64)
        with np.errstate(over="ignore"):
            for i in range(0, len(sh), 20000):
                chunk = sh[i:i + 20000]
                h = (chunk[None, :] ^ A[:, None]) * MULT  # uint64 wrap-around multiply (mod 2^64)
                h ^= (h >> np.uint64(29))
                sig = np.minimum(sig, h.min(axis=1))
        sigs[d["doc_id"]] = sig
        sets[d["doc_id"]] = set(sh.tolist())
        info[d["doc_id"]] = {"tokens": n, "shingles": len(sh), "project_id": d.get("project_id"), "title": str(d.get("title"))[:140],
                             "source_id": d.get("source_id"), "record_origin": d.get("record_origin")}
    buckets = defaultdict(list)
    for did, sig in sigs.items():
        for b in range(BANDS):
            buckets[(b, tuple(sig[b * ROWS:(b + 1) * ROWS]))].append(did)
    cands = set()
    for v in buckets.values():
        if 1 < len(v) <= 60:
            for x, y in itertools.combinations(sorted(v), 2):
                cands.add((x, y))
    pairs = []
    for x, y in sorted(cands):
        A_, B_ = sets[x], sets[y]
        inter = len(A_ & B_)
        jac = inter / len(A_ | B_)
        cont = inter / min(len(A_), len(B_))
        cls = ("near_identical_text" if jac >= 0.90 else "one_contains_other" if cont >= 0.80 else
               "substantial_overlap" if jac >= 0.50 else None)
        if cls:
            pairs.append({"doc_a": x, "doc_b": y, "jaccard": round(jac, 4), "containment": round(cont, 4), "class": cls,
                          "same_project": info[x]["project_id"] == info[y]["project_id"],
                          "project_a": info[x]["project_id"], "project_b": info[y]["project_id"],
                          "title_a": info[x]["title"], "title_b": info[y]["title"],
                          "interpretation": (
                              "within_project_version_or_exhibit_candidate" if info[x]["project_id"] == info[y]["project_id"] and info[x]["project_id"] not in (None, "unknown")
                              else "cross_project_template_or_shared_text (pro forma agreement/template boilerplate or shared exhibit; NOT a duplicate)"
                              if info[x]["project_id"] not in (None, "unknown") and info[y]["project_id"] not in (None, "unknown")
                              else "unassigned_document_involved")})
    out = {"schema": "run2.near_duplicates.v1",
           "method": "word 5-shingles (blake2b-64), MinHash 128 xor-multiply hashes seed 20261206, LSH 32x4, exact Jaccard/containment confirmation; first 60 PDF pages; thresholds jac>=0.90 near_identical, containment>=0.80 contains, jac>=0.50 overlap",
           "documents_compared": len(sigs), "skipped": {k: len(v) for k, v in skipped.items()},
           "skipped_ids": skipped, "candidate_pairs": len(cands), "pairs": pairs,
           "interpretation_counts": {k: sum(1 for p in pairs if p["interpretation"].startswith(k)) for k in ("within_project", "cross_project", "unassigned")},
           "class_counts": {c: sum(1 for p in pairs if p["class"] == c) for c in ("near_identical_text", "one_contains_other", "substantial_overlap")}}
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("documents_compared", "skipped", "candidate_pairs", "class_counts")}))


if __name__ == "__main__":
    main()
