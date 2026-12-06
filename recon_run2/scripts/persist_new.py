#!/usr/bin/env python3
"""Drive persistence plan for NEW Run 2 originals (originals_run2/new_collection/), incremental and resumable.

  plan    python3 persist_new.py plan     -> appends not-yet-planned new originals to logs/new_collection_plan.jsonl
                                             (whole file if <= 7,400,000 bytes, else byte-split parts + manifest)
  record  python3 persist_new.py record --file <abs path> --drive-id <id>   -> logs/new_collection_uploads.jsonl
  status  python3 persist_new.py status

Drive target: 01_originals_run2/new_collection (folder id in config/drive_ids.json: run2_new_collection), flat, file titles are
the stored names DOC-<sha12>__<original name> (unique by content hash).
"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import split_transport  # noqa: E402

PLAN = os.path.join(ROOT, "logs", "new_collection_plan.jsonl")
UPL = os.path.join(ROOT, "logs", "new_collection_uploads.jsonl")
CAP = 7_400_000
MIME = {".pdf": "application/pdf", ".html": "text/html", ".htm": "text/html", ".xml": "application/xml",
        ".json": "application/json", ".csv": "text/csv", ".txt": "text/plain", ".zip": "application/zip",
        ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", ".xls": "application/vnd.ms-excel",
        ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document", ".doc": "application/msword"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def jl(p):
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def plan():
    planned = {r["doc_id"] for r in jl(PLAN)}
    n = 0
    with open(PLAN, "a") as f:
        for p in sorted(glob.glob(os.path.join(ROOT, "originals_run2", "new_collection", "*", "DOC-*"))):
            name = os.path.basename(p)
            if name.startswith(".") or name.endswith(".partial"):
                continue
            did = name.split("__", 1)[0]
            if did in planned:
                continue
            size = os.path.getsize(p)
            if size <= CAP:
                ext = os.path.splitext(name)[1].lower()
                f.write(json.dumps({"doc_id": did, "role": "whole_file", "file": p, "title": name, "size": size,
                                    "sha256": sha(p), "mime": MIME.get(ext, "application/octet-stream")}) + "\n")
            else:
                mpath, man = split_transport.split(p, os.path.join(ROOT, "transport", did), doc_id=did)
                for q in man["parts"]:
                    f.write(json.dumps({"doc_id": did, "role": "part", "file": os.path.join(ROOT, "transport", did, q["filename"]),
                                        "title": q["filename"], "size": q["length"], "sha256": q["sha256"],
                                        "mime": "application/octet-stream", "original_sha256": man["original_sha256"]}) + "\n")
                f.write(json.dumps({"doc_id": did, "role": "transport_manifest", "file": mpath, "title": os.path.basename(mpath),
                                    "size": os.path.getsize(mpath), "sha256": sha(mpath), "mime": "application/json"}) + "\n")
            planned.add(did)
            n += 1
    print(json.dumps({"newly_planned_documents": n}))


def record(a):
    p = {r["file"]: r for r in jl(PLAN)}.get(a.file)
    if not p:
        sys.exit("not in plan: " + a.file)
    with open(UPL, "a") as f:
        f.write(json.dumps(dict(p, drive_id=a.drive_id, uploaded_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))) + "\n")
    print(json.dumps({"ok": True, "title": p["title"]}))


def status():
    pl = jl(PLAN)
    up = {r["file"] for r in jl(UPL)}
    rem = [p for p in pl if p["file"] not in up]
    print(json.dumps({"planned": len(pl), "uploaded": len(pl) - len(rem), "remaining": len(rem),
                      "next": [{"title": p["title"], "file": p["file"], "sha256": p["sha256"], "mime": p["mime"]} for p in rem[:6]]}))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("plan")
    r = sp.add_parser("record"); r.add_argument("--file", required=True); r.add_argument("--drive-id", required=True)
    sp.add_parser("status")
    a = ap.parse_args()
    {"plan": plan, "record": lambda: record(a), "status": status}[a.cmd]()


if __name__ == "__main__":
    main()
