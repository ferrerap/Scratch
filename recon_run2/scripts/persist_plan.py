#!/usr/bin/env python3
"""Build the Drive persistence plan for recovered Run 1 originals (byte-split transport) and record uploads.

  plan      python3 persist_plan.py plan            -> splits each recovered original into <=7,000,000-byte parts
                                                       under transport/<DOC>/ and writes logs/persistence_plan.jsonl
                                                       (one line per file to upload, in priority order)
  record    python3 persist_plan.py record --file <abs path> --drive-id <id> [--drive-size N]
                                                    -> appends to logs/persistence_uploads.jsonl
  readback  python3 persist_plan.py readback --file <abs path> --drive-id <id> --downloaded <path saved by download>
                                                    -> hashes the downloaded copy, appends result to logs/persistence_readback.jsonl
  status    python3 persist_plan.py status          -> counts planned / uploaded / readback-verified

Priority: non-reproducible or at-risk snapshots first (dynamic PJM queue XML, server-rendered PUCN version, 2026 NV tax
upload, BLM signed-blob URLs), then the rest by size ascending. Every original is split (all exceed the ~7.5 MB cap).
"""
import argparse
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import split_transport  # noqa: E402

LOG = os.path.join(ROOT, "logs")
PLAN = os.path.join(LOG, "persistence_plan.jsonl")
UPL = os.path.join(LOG, "persistence_uploads.jsonl")
RB = os.path.join(LOG, "persistence_readback.jsonl")
TRANSPORT = os.path.join(ROOT, "transport")
CAP = 7_400_000  # raw bytes that fit one call (10 MB request incl. base64 + overhead)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def priority(rec):
    url = rec.get("source_url", "")
    did = rec["doc_id"]
    if "PlanningQueues.xml" in url:
        return (0, 0)
    if rec.get("status") == "bytes_differ" or did in ("DOC-ea309603de26",):
        return (1, 0)
    if "blm-eplanning" in url:
        return (2, rec.get("observed_size_bytes", 0))
    return (3, rec.get("observed_size_bytes", 0))


def plan():
    latest = {}
    for line in open(os.path.join(LOG, "recovery_log.jsonl")):
        r = json.loads(line)
        if r.get("status") in ("recovered_exact", "bytes_differ"):
            latest[r["doc_id"]] = r
    items = sorted(latest.values(), key=priority)
    out = []
    for r in items:
        src = os.path.join(ROOT, r["local_path"])
        did = r.get("distinct_version_doc_id") or r["doc_id"]
        size = os.path.getsize(src)
        kind = "distinct_version_of_run1" if r["status"] == "bytes_differ" else "recovered_run1_exact"
        if size <= CAP:
            out.append({"doc_id": did, "run1_doc_id": r["doc_id"], "kind": kind, "role": "whole_file",
                        "file": src, "title": os.path.basename(src), "size": size, "sha256": sha(src)})
            continue
        mpath, man = split_transport.split(src, os.path.join(TRANSPORT, did), doc_id=did)
        for p in man["parts"]:
            pf = os.path.join(TRANSPORT, did, p["filename"])
            out.append({"doc_id": did, "run1_doc_id": r["doc_id"], "kind": kind, "role": "part",
                        "part_index": p["index"], "part_count": man["part_count"], "file": pf,
                        "title": p["filename"], "size": p["length"], "sha256": p["sha256"],
                        "original_sha256": man["original_sha256"]})
        out.append({"doc_id": did, "run1_doc_id": r["doc_id"], "kind": kind, "role": "transport_manifest",
                    "file": mpath, "title": os.path.basename(mpath), "size": os.path.getsize(mpath),
                    "sha256": sha(mpath), "original_sha256": man["original_sha256"]})
    with open(PLAN, "w") as f:
        for o in out:
            f.write(json.dumps(o) + "\n")
    print(json.dumps({"planned_files": len(out), "documents": len(items),
                      "bytes": sum(o["size"] for o in out)}))


def record(a):
    p = {json.loads(l)["file"]: json.loads(l) for l in open(PLAN)}.get(a.file)
    if not p:
        sys.exit("file not in plan: " + a.file)
    rec = dict(p, drive_id=a.drive_id, drive_reported_size=a.drive_size, uploaded_at=now())
    with open(UPL, "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps({"ok": True, "title": p["title"], "drive_id": a.drive_id}))


def readback(a):
    p = {json.loads(l)["file"]: json.loads(l) for l in open(PLAN)}.get(a.file)
    got = sha(a.downloaded)
    rec = {"file": a.file, "title": p["title"] if p else None, "drive_id": a.drive_id,
           "expected_sha256": p["sha256"] if p else None, "readback_sha256": got,
           "match": bool(p and got == p["sha256"]), "checked_at": now()}
    with open(RB, "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps(rec))


def status():
    pl = [json.loads(l) for l in open(PLAN)] if os.path.exists(PLAN) else []
    up = {json.loads(l)["file"] for l in open(UPL)} if os.path.exists(UPL) else set()
    rb = [json.loads(l) for l in open(RB)] if os.path.exists(RB) else []
    remaining = [p["title"] for p in pl if p["file"] not in up]
    print(json.dumps({"planned": len(pl), "uploaded": len(up & {p["file"] for p in pl}),
                      "readback_checked": len(rb), "readback_matches": sum(r["match"] for r in rb),
                      "next": remaining[:5]}))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("plan")
    r = sp.add_parser("record"); r.add_argument("--file", required=True); r.add_argument("--drive-id", required=True)
    r.add_argument("--drive-size")
    b = sp.add_parser("readback"); b.add_argument("--file", required=True); b.add_argument("--drive-id", required=True)
    b.add_argument("--downloaded", required=True)
    sp.add_parser("status")
    a = ap.parse_args()
    {"plan": lambda: plan(), "record": lambda: record(a), "readback": lambda: readback(a),
     "status": lambda: status()}[a.cmd]()


if __name__ == "__main__":
    main()
