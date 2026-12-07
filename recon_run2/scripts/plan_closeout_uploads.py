#!/usr/bin/env python3
"""Closeout upload plan for Run 2 outputs (registers, reports, scripts and tests, logs) and upload ledger.

  plan     python3 plan_closeout_uploads.py plan      -> logs/closeout_upload_plan.json (+ builds logs/agent_records_run2.tar.gz)
  record   python3 plan_closeout_uploads.py record --file <abs path> --drive-id <id> [--readback-sha256 <hex>]
  status   python3 plan_closeout_uploads.py status

Folder keys refer to config/drive_ids.json (git-ignored): run2_registers_v2, run2_reports, run2_scripts_and_tests, run2_logs.
Files over 7,400,000 bytes are byte-split with scripts/split_transport.py (none expected). The agent-records archive
holds shared/ (agent record files, review verdicts, transcriptions, fact-checks) without scratch folders or originals.
"""
import argparse
import glob
import hashlib
import json
import os
import tarfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PLAN = os.path.join(ROOT, "logs", "closeout_upload_plan.json")
LEDGER = os.path.join(ROOT, "logs", "closeout_uploads.jsonl")
CAP = 7_400_000
MIME = {".json": "application/json", ".jsonl": "application/json", ".csv": "text/csv", ".md": "text/markdown",
        ".py": "text/x-python", ".sh": "text/x-shellscript", ".txt": "text/plain", ".gz": "application/gzip"}
GROUPS = [
    ("run2_registers_v2", ["registers/*.json", "registers/*.csv", "registers/*.jsonl"]),
    ("run2_reports", ["reports/*.md", "reports/*.json"]),
    ("run2_scripts_and_tests", ["scripts/*.py", "scripts/*.sh", "tests/*.py", "README.md"]),
    ("run2_logs", ["logs/*.json", "logs/*.jsonl", "logs/*.txt", "logs/agent_records_run2.tar.gz"]),
]
EXCLUDE = {"logs/closeout_upload_plan.json", "logs/closeout_uploads.jsonl"}  # the ledger describes the upload itself


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def build_archive():
    out = os.path.join(ROOT, "logs", "agent_records_run2.tar.gz")
    skip_ext = {".pdf", ".zip", ".docx", ".doc", ".xlsx", ".xls", ".png", ".jpg", ".tif", ".tiff", ".htm", ".html"}
    with tarfile.open(out, "w:gz") as t:
        for p in sorted(glob.glob(os.path.join(ROOT, "shared", "**", "*"), recursive=True)):
            rel = os.path.relpath(p, ROOT)
            if os.path.isdir(p) or "/scratch/" in rel + "/" or "__pycache__" in rel or os.path.splitext(p)[1].lower() in skip_ext:
                continue
            t.add(p, arcname=rel)
    return out


def plan():
    build_archive()
    items = []
    for key, pats in GROUPS:
        for pat in pats:
            for p in sorted(glob.glob(os.path.join(ROOT, pat))):
                rel = os.path.relpath(p, ROOT)
                if rel in EXCLUDE or not os.path.isfile(p):
                    continue
                size = os.path.getsize(p)
                title = rel.replace("/", "__") if rel.startswith("tests/") else os.path.basename(p)
                items.append({"local_path": rel, "abs_path": p, "title": title, "folder_key": key, "sha256": sha(p), "size": size,
                              "mime": MIME.get(os.path.splitext(p)[1], "application/octet-stream"), "needs_split": size > CAP})
    json.dump({"planned_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "items": items}, open(PLAN, "w"), indent=1)
    print(json.dumps({"files": len(items), "bytes": sum(i["size"] for i in items), "needs_split": sum(i["needs_split"] for i in items),
                      "by_folder": {k: sum(1 for i in items if i["folder_key"] == k) for k, _ in GROUPS}}))


def record(a):
    p = os.path.abspath(a.file)
    rec = {"local_path": os.path.relpath(p, ROOT), "drive_id": a.drive_id, "sha256": sha(p), "size": os.path.getsize(p),
           "uploaded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if a.readback_sha256:
        rec["readback_sha256"] = a.readback_sha256
        rec["readback_match"] = a.readback_sha256 == rec["sha256"]
    open(LEDGER, "a").write(json.dumps(rec) + "\n")
    print(json.dumps({"ok": True, **rec}))


def status():
    pl = json.load(open(PLAN))["items"]
    done = {}
    if os.path.exists(LEDGER):
        for l in open(LEDGER):
            r = json.loads(l)
            done.setdefault(r["local_path"], []).append(r)
    stale = [i["local_path"] for i in pl if i["local_path"] in done and all(r["sha256"] != i["sha256"] for r in done[i["local_path"]])]
    pending = [i["local_path"] for i in pl if i["local_path"] not in done]
    rb = [r for rs in done.values() for r in rs if "readback_match" in r]
    print(json.dumps({"planned": len(pl), "uploaded": len(pl) - len(pending), "pending": pending, "uploaded_but_changed_since": stale,
                      "readbacks": len(rb), "readback_matches": sum(1 for r in rb if r["readback_match"])}))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("plan")
    r = sp.add_parser("record")
    r.add_argument("--file", required=True)
    r.add_argument("--drive-id", required=True)
    r.add_argument("--readback-sha256")
    sp.add_parser("status")
    a = ap.parse_args()
    {"plan": lambda: plan(), "record": lambda: record(a), "status": lambda: status()}[a.cmd]()


if __name__ == "__main__":
    main()
