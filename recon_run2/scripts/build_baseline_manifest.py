#!/usr/bin/env python3
"""Build baseline_manifest.json: an immutable-reference snapshot of the Run 1 published artifacts.

Inputs (all local, produced earlier in Run 2):
  logs/run1_drive_listing_root.json             Run 1 root folder listing (ids, sizes, modified times)
  logs/run1_drive_listing_metadata_folders.json Drive search result for 02_registers/03_reports/04_scripts/05_logs
  logs/run1_drive_inventory.json                (optional) every file under 01_corpus_original_documents
  baseline_run1/**                              local copies downloaded byte-for-byte from Drive in Run 2
  baseline_run1/registers/document_register.json  Run 1 document register (expected SHA-256 per original)

For each Run 1 artifact the manifest records Drive id, link, title, folder, size, modifiedTime and, where a copy was
downloaded, its local SHA-256 (hash_basis = "run2_download_of_drive_bytes"). Run 1 originals in 01_corpus are matched
to register records by the DOC-id prefix of their title; their expected SHA-256 comes from the register
(hash_basis = "run1_register_expected", not a Run 2 readback). Nothing in Run 1 is modified.
"""
import glob
import hashlib
import json
import os
import re
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "baseline_run1")
with open(os.path.join(ROOT, "config", "drive_ids.json")) as _f:  # git-ignored: private Drive folder ids
    CFG = json.load(_f)
FOLDERS = dict(CFG["run1_folders"], **{CFG["run1_root"]: "(root)"})


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def link(fid, mime):
    if mime == "application/vnd.google-apps.folder":
        return f"https://drive.google.com/drive/folders/{fid}"
    if mime == "application/vnd.google-apps.document":
        return f"https://docs.google.com/document/d/{fid}/edit"
    return f"https://drive.google.com/file/d/{fid}/view"


def main():
    local = {}
    for p in glob.glob(os.path.join(B, "**", "*"), recursive=True):
        if os.path.isfile(p):
            local.setdefault(os.path.basename(p), []).append(p)
    arts = []
    root = json.load(open(os.path.join(ROOT, "logs", "run1_drive_listing_root.json")))
    meta = json.load(open(os.path.join(ROOT, "logs", "run1_drive_listing_metadata_folders.json")))
    for f in root["files"]:
        arts.append(dict(f, folder="(root)"))
    for f in meta["files"]:
        arts.append({"id": f["id"], "title": f["title"], "mimeType": f["mimeType"], "fileSize": f.get("fileSize"),
                     "modifiedTime": f.get("modifiedTime"), "createdTime": f.get("createdTime"),
                     "folder": FOLDERS.get(f.get("parentId"), f.get("parentId")), "role": "run1_output"})
    for a in arts:
        a["link"] = link(a["id"], a["mimeType"])
        cands = local.get(a["title"], [])
        # README.md / LIVE_STATUS.md exist only once in root; disambiguate by folder where needed
        if a["title"] in ("README.md", "LIVE_STATUS.md"):
            cands = [c for c in cands if os.sep + "root" + os.sep in c]
        if len(cands) == 1:
            p = cands[0]
            a["local_copy"] = os.path.relpath(p, ROOT)
            a["local_sha256"] = sha(p)
            a["local_size_bytes"] = os.path.getsize(p)
            a["size_matches_drive"] = (str(a["local_size_bytes"]) == str(a.get("fileSize"))) if a.get("fileSize") else None
            a["hash_basis"] = "run2_download_of_drive_bytes"
        elif a["mimeType"].startswith("application/vnd.google-apps"):
            a["hash_basis"] = "not_applicable_google_native_or_folder"
        else:
            a["hash_basis"] = "not_downloaded_in_run2"
    docs = json.load(open(os.path.join(B, "registers", "document_register.json")))
    by = {d["doc_id"]: d for d in docs}
    corpus = []
    inv_path = os.path.join(ROOT, "logs", "run1_drive_inventory.json")
    inv_note = "run1_drive_inventory.json not available at build time"
    if os.path.exists(inv_path):
        inv = json.load(open(inv_path))
        inv_note = f"{len(inv)} Drive items listed under 01_corpus_original_documents"
        for f in inv:
            m = re.match(r"^(DOC-[0-9a-f]{12})", f.get("title", ""))
            rec = by.get(m.group(1)) if m else None
            corpus.append({"id": f["id"], "title": f["title"], "folder": f.get("parent_folder_title"),
                           "fileSize": f.get("fileSize"), "modifiedTime": f.get("modifiedTime"),
                           "md5Checksum": f.get("md5Checksum"), "link": link(f["id"], f.get("mimeType", "")),
                           "doc_id": m.group(1) if m else None,
                           "expected_sha256": rec["sha256"] if rec else None,
                           "expected_size_bytes": rec["file_size_bytes"] if rec else None,
                           "size_matches_register": (str(rec["file_size_bytes"]) == str(f.get("fileSize"))) if rec and f.get("fileSize") else None,
                           "hash_basis": "run1_register_expected" if rec else "no_register_match"})
    man = {
        "schema": "run2.baseline_manifest.v1",
        "snapshot_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "run1_output_folder": "https://drive.google.com/drive/folders/" + CFG["run1_root"],
        "immutability_policy": "Run 1 artifacts are referenced in place and never moved, renamed, overwritten or deleted by Run 2.",
        "reported_run1_baseline_claims": {"unique_originals": 631, "source_records": 74, "project_records": 57,
                                          "originals_in_drive": 594, "local_only_originals": 37,
                                          "run1_verification_metadata_issues": 102, "run1_verification_sampled_docs": 24},
        "observed_run1_register_counts": {
            "document_records": len(docs), "unique_doc_ids": len(by), "unique_sha256": len({d["sha256"] for d in docs}),
            "project_records": len(json.load(open(os.path.join(B, "registers", "project_cluster_register.json")))),
            "source_records": len(json.load(open(os.path.join(B, "registers", "source_register.json")))),
            "not_persisted_list_entries": len(json.load(open(os.path.join(B, "reports", "not_persisted_to_drive.json")))),
        },
        "artifacts": arts,
        "corpus_inventory_note": inv_note,
        "run1_corpus_drive_files": corpus,
    }
    out = os.path.join(ROOT, "registers", "baseline_manifest.json")
    json.dump(man, open(out, "w"), indent=1)
    print(json.dumps({"artifacts": len(arts), "hashed": sum(1 for a in arts if a.get("local_sha256")),
                      "size_mismatch": [a["title"] for a in arts if a.get("size_matches_drive") is False],
                      "corpus_entries": len(corpus)}))


if __name__ == "__main__":
    main()
