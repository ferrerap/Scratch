#!/usr/bin/env python3
"""Append a coordinator Drive upload record: log_upload.py <local_path> <drive_id> <drive_folder_label> [note]"""
import hashlib, json, os, sys, time
p, did, folder = sys.argv[1:4]
note = sys.argv[4] if len(sys.argv) > 4 else ""
h = hashlib.sha256(open(p, "rb").read()).hexdigest()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rec = {"local_path": os.path.relpath(os.path.abspath(p), ROOT), "drive_id": did, "folder": folder, "sha256": h,
       "size": os.path.getsize(p), "uploaded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "note": note}
open(os.path.join(ROOT, "logs", "coordinator_drive_uploads.jsonl"), "a").write(json.dumps(rec) + "\n")
print(json.dumps(rec))
