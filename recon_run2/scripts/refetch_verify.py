#!/usr/bin/env python3
"""Source re-verification: re-fetch registered originals from their recorded source URLs and compare SHA-256.

Reusable acquisition/integrity infrastructure (Run 2). Features:
  * method dispatch by URL: FERC eLibrary file URLs -> documented eLibrary Web API POST (DownloadP8File);
    '<zip-url>#<member>' -> HTTP Range extraction of a single zip member; everything else -> streamed GET
  * politeness: one worker per host, fixed delay between requests to the same host, a few hosts in parallel
  * resume state: documents already logged with status 'match' are skipped on re-run
  * size cap (--max-mb) so it never pulls unexpectedly large files
  * outputs: logs/refetch_log.jsonl (one line per attempt) and verified copies in cache_refetch/<DOC_ID><ext>
    (cache copies are byte-identical to the registered original when status == 'match'; they are a local working
    mirror for text analysis, NOT a new storage location and NOT new originals)

Usage: python3 refetch_verify.py [--register PATH] [--only DOC-..] [--limit N] [--hosts 6] [--delay 1.0] [--dry-run]
Statuses: match | differ (bytes changed at source; Run 1 original NOT replaced) | failed | skipped_local_copy |
          skipped_too_large | skipped_nonfetchable
"""
import argparse
import collections
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.parse

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from recover_originals import zip_member  # noqa: E402

UA = os.environ.get("RECON_UA", "Mozilla/5.0 (X11; Linux x86_64) ResearchDocumentRecon/2.0 (non-commercial public-records research)")
LOG = os.path.join(ROOT, "logs", "refetch_log.jsonl")
CACHE = os.path.join(ROOT, "cache_refetch")
LOCK = threading.Lock()


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def method_for(url):
    if "elibrary.ferc.gov" in url and "fileid=" in url:
        return "ferc_post"
    base, _, frag = url.partition("#")
    if frag and base.lower().endswith(".zip"):
        return "zip_member"
    if url.startswith("http"):
        return "get"
    return None


def fetch(url, out, max_bytes, timeout=180):
    m = method_for(url)
    if m == "ferc_post":
        fid = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)["fileid"][0]
        r = requests.post("https://elibrary.ferc.gov/eLibraryWebAPI/api/File/DownloadP8File",
                          json={"FileType": "", "fileidLst": [fid], "Islegacy": False},
                          headers={"User-Agent": UA, "Content-Type": "application/json"}, timeout=timeout)
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code}")
        open(out, "wb").write(r.content)
        return m, r.headers.get("Content-Type", "")
    if m == "zip_member":
        base, _, frag = url.partition("#")
        zip_member(base, urllib.parse.unquote(frag), out, timeout)
        return m, "zip-member"
    with requests.get(url, headers={"User-Agent": UA, "Accept": "*/*"}, stream=True, timeout=timeout,
                      allow_redirects=True) as r:
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code}")
        n = 0
        with open(out, "wb") as f:
            for c in r.iter_content(1 << 20):
                n += len(c)
                if n > max_bytes:
                    raise RuntimeError("exceeded size cap during download")
                f.write(c)
        return m, r.headers.get("Content-Type", "")


def ext_of(rec):
    e = os.path.splitext(rec.get("storage_path", ""))[1]
    return e if e and len(e) <= 6 else ""


def worker(host, items, a):
    for rec in items:
        did = rec["doc_id"]
        url = rec["source_url"]
        out = os.path.join(CACHE, did + ext_of(rec))
        tmp = out + ".partial"
        row = {"doc_id": did, "host": host, "source_url": url, "expected_sha256": rec["sha256"],
               "expected_size": rec.get("file_size_bytes"), "ts": now()}
        if a.dry_run:
            row["status"] = "dry_run"; row["method"] = method_for(url)
        else:
            t0 = time.time()
            try:
                m, ctype = fetch(url, tmp, int(a.max_mb * 1048576))
                got = sha(tmp)
                row.update(method=m, http_content_type=ctype, observed_sha256=got, observed_size=os.path.getsize(tmp))
                if got == rec["sha256"]:
                    os.replace(tmp, out); row["status"] = "match"; row["cache_path"] = os.path.relpath(out, ROOT)
                else:
                    os.remove(tmp); row["status"] = "differ"
            except Exception as e:
                row["status"] = "failed"; row["error"] = str(e)[:240]
                if os.path.exists(tmp):
                    os.remove(tmp)
            row["elapsed_s"] = round(time.time() - t0, 1)
        with LOCK:
            with open(LOG, "a") as f:
                f.write(json.dumps(row) + "\n")
        time.sleep(a.delay)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--register", default=os.path.join(ROOT, "baseline_run1", "registers", "document_register.json"))
    ap.add_argument("--only", action="append")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--hosts", type=int, default=6)
    ap.add_argument("--delay", type=float, default=1.0)
    ap.add_argument("--max-mb", type=float, default=60)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    os.makedirs(CACHE, exist_ok=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    recs = json.load(open(a.register))
    done = set()
    if os.path.exists(LOG):
        for line in open(LOG):
            r = json.loads(line)
            if r.get("status") in ("match", "skipped_local_copy"):
                done.add(r["doc_id"])
    local = set()
    rl = os.path.join(ROOT, "logs", "recovery_log.jsonl")
    if os.path.exists(rl):
        for line in open(rl):
            r = json.loads(line)
            if r.get("status") == "recovered_exact":
                local.add(r["doc_id"])
    groups = collections.defaultdict(list)
    n = 0
    for rec in recs:
        did = rec["doc_id"]
        if a.only and did not in a.only:
            continue
        if did in done:
            continue
        if did in local:
            with open(LOG, "a") as f:
                f.write(json.dumps({"doc_id": did, "status": "skipped_local_copy", "ts": now(),
                                    "note": "already recovered byte-exact in originals_run2/recovered_run1"}) + "\n")
            continue
        url = rec.get("source_url") or ""
        if not method_for(url):
            with open(LOG, "a") as f:
                f.write(json.dumps({"doc_id": did, "status": "skipped_nonfetchable", "source_url": url, "ts": now()}) + "\n")
            continue
        host = urllib.parse.urlparse(url).netloc
        groups[host].append(rec)
        n += 1
        if a.limit and n >= a.limit:
            break
    hosts = sorted(groups, key=lambda h: -len(groups[h]))
    print(json.dumps({"to_fetch": n, "hosts": len(hosts), "top_hosts": [(h, len(groups[h])) for h in hosts[:8]]}), flush=True)
    sem = threading.Semaphore(a.hosts)
    threads = []

    def run(h):
        with sem:
            worker(h, groups[h], a)

    for h in hosts:
        t = threading.Thread(target=run, args=(h,))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    c = collections.Counter()
    for line in open(LOG):
        c[json.loads(line).get("status")] += 1
    print(json.dumps({"log_status_counts": c}), flush=True)


if __name__ == "__main__":
    main()
