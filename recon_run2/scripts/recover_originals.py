#!/usr/bin/env python3
"""Run 2 P0: recover Run 1 originals that were never persisted to Drive.

Reads Run 1's not_persisted_to_drive.json (a list of {doc_id, sha256, source_url, storage_path,...}),
re-fetches each original from its recorded public source URL, verifies the SHA-256 against the
Run 1 manifest, and stores the bytes under originals_run2/recovered_run1/<SOURCE_ID>/.

Outcomes (one JSON line per document in logs/recovery_log.jsonl):
  recovered_exact     bytes re-fetched and SHA-256 equals the Run 1 manifest value
  bytes_differ        bytes fetched but SHA-256 differs; stored as a DISTINCT version under a new
                      DOC id; the Run 1 original remains unrecovered
  failed              fetch failed (HTTP error, timeout, non-document response)

Special case: source URLs of the form <zip-url>#<member path> are recovered by reading the remote
zip central directory with HTTP Range requests and extracting only that member (as Run 1 did).

Never substitutes OCR, re-rendered or compressed output for an original.
Usage: python3 recover_originals.py [--only DOC-...] [--timeout 600]
"""
import argparse
import hashlib
import json
import os
import struct
import sys
import time
import urllib.parse
import zlib

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("RUN2_ROOT", os.path.dirname(HERE))
UA = os.environ.get(
    "RECON_UA",
    "Mozilla/5.0 (X11; Linux x86_64) ResearchDocumentRecon/2.0 (non-commercial public-records research)",
)
MANIFEST = os.path.join(ROOT, "baseline_run1", "reports", "not_persisted_to_drive.json")
OUT = os.path.join(ROOT, "originals_run2", "recovered_run1")
LOG = os.path.join(ROOT, "logs", "recovery_log.jsonl")


def utcnow():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def zip_member(url, member, outp, timeout):
    """Extract one member of a remote zip via HTTP Range (central directory + local header)."""
    s = requests.Session()
    s.headers["User-Agent"] = UA

    def rng(a, b):
        r = s.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=timeout)
        if r.status_code != 206:
            raise RuntimeError(f"range request HTTP {r.status_code}")
        return r.content

    size = int(s.head(url, timeout=timeout).headers["content-length"])
    tail = rng(max(0, size - 65536), size - 1)
    i = tail.rfind(b"PK\x05\x06")
    _, _, _, _, n, cdsize, cdoff, _ = struct.unpack("<IHHHHIIH", tail[i:i + 22])
    if cdoff == 0xFFFFFFFF or n == 0xFFFF:
        j = tail.rfind(b"PK\x06\x06")
        rec = tail[j:j + 56]
        cdsize = struct.unpack("<Q", rec[40:48])[0]
        cdoff = struct.unpack("<Q", rec[48:56])[0]
    cd = rng(cdoff, cdoff + cdsize - 1)
    p = 0
    while p < len(cd) and cd[p:p + 4] == b"PK\x01\x02":
        (_, _, _, flag, meth, _, _, _, csz, usz, fnl, exl, cml, _, _, _, lho) = struct.unpack(
            "<IHHHHHHIIIHHHHHII", cd[p:p + 46])
        fn = cd[p + 46:p + 46 + fnl].decode("utf-8" if flag & 0x800 else "cp437")
        ex = cd[p + 46 + fnl:p + 46 + fnl + exl]
        if 0xFFFFFFFF in (csz, usz, lho):
            q = 0
            while q < len(ex):
                hid, hl = struct.unpack("<HH", ex[q:q + 4])
                body = ex[q + 4:q + 4 + hl]
                if hid == 1:
                    vals = list(struct.unpack("<" + "Q" * (hl // 8), body[:8 * (hl // 8)]))
                    k = 0
                    if usz == 0xFFFFFFFF:
                        usz = vals[k]; k += 1
                    if csz == 0xFFFFFFFF:
                        csz = vals[k]; k += 1
                    if lho == 0xFFFFFFFF:
                        lho = vals[k]; k += 1
                q += 4 + hl
        if fn == member:
            h = rng(lho, lho + 29)
            lfnl, lexl = struct.unpack("<HH", h[26:30])
            st = lho + 30 + lfnl + lexl
            data = rng(st, st + csz - 1)
            if meth == 8:
                data = zlib.decompressobj(-15).decompress(data)
            elif meth != 0:
                raise RuntimeError(f"unsupported zip method {meth}")
            with open(outp, "wb") as f:
                f.write(data)
            return {"zip_size": size, "member": member, "member_csize": csz, "member_usize": usz}
        p += 46 + fnl + exl + cml
    raise RuntimeError("member not found in central directory")


def http_get(url, outp, timeout):
    with requests.get(url, headers={"User-Agent": UA, "Accept": "*/*"}, stream=True,
                      timeout=timeout, allow_redirects=True) as r:
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code}")
        ctype = r.headers.get("Content-Type", "")
        with open(outp, "wb") as f:
            for c in r.iter_content(1 << 20):
                f.write(c)
        return {"http_content_type": ctype, "final_url_host": urllib.parse.urlparse(r.url).netloc}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", action="append")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--manifest", default=MANIFEST)
    a = ap.parse_args()
    items = json.load(open(a.manifest))
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    done = set()
    if os.path.exists(LOG):  # resume: skip exact recoveries already logged
        for line in open(LOG):
            try:
                r = json.loads(line)
                if r.get("status") == "recovered_exact":
                    done.add(r["doc_id"])
            except Exception:
                pass
    for it in sorted(items, key=lambda x: x["size_mb"]):
        did = it["doc_id"]
        if a.only and did not in a.only:
            continue
        if did in done:
            continue
        fname = os.path.basename(it["storage_path"])  # DOC-xxx__original.ext (Run 1 name)
        d = os.path.join(OUT, it["source_id"])
        os.makedirs(d, exist_ok=True)
        tmp = os.path.join(d, ".partial_" + fname)
        url = it["source_url"]
        rec = {"doc_id": did, "source_id": it["source_id"], "expected_sha256": it["sha256"],
               "expected_size_mb": it["size_mb"], "source_url": url, "attempt_ts": utcnow()}
        t0 = time.time()
        try:
            base, _, frag = url.partition("#")
            if frag and base.lower().endswith(".zip"):
                info = zip_member(base, urllib.parse.unquote(frag), tmp, a.timeout)
                rec["method"] = "http_range_zip_member"
            else:
                info = http_get(url, tmp, a.timeout)
                rec["method"] = "http_get"
            rec.update(info)
            got = sha256_file(tmp)
            rec["observed_sha256"] = got
            rec["observed_size_bytes"] = os.path.getsize(tmp)
            if got == it["sha256"]:
                dest = os.path.join(d, fname)
                os.replace(tmp, dest)
                rec["status"] = "recovered_exact"
                rec["local_path"] = os.path.relpath(dest, ROOT)
            else:
                newid = "DOC-" + got[:12]
                orig = fname.split("__", 1)[1] if "__" in fname else fname
                dest = os.path.join(d, f"{newid}__{orig}")
                os.replace(tmp, dest)
                rec["status"] = "bytes_differ"
                rec["distinct_version_doc_id"] = newid
                rec["local_path"] = os.path.relpath(dest, ROOT)
                rec["note"] = ("fetched bytes differ from Run 1 manifest; stored as distinct version; "
                               "Run 1 original remains unrecovered")
        except Exception as e:
            rec["status"] = "failed"
            rec["error"] = str(e)[:300]
            if os.path.exists(tmp):
                os.remove(tmp)
        rec["elapsed_s"] = round(time.time() - t0, 1)
        with open(LOG, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(json.dumps({k: rec.get(k) for k in ("doc_id", "status", "observed_size_bytes", "elapsed_s", "error")}), flush=True)


if __name__ == "__main__":
    sys.exit(main())
