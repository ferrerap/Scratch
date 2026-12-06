#!/usr/bin/env python3
"""Build the fresh-context correction-review queue -> registers/correction_review_queue.json

Selects corrections still 'proposed' in registers/corrections_ledger.json whose field is MATERIAL to research use
(project association, dates, type, parties, scale, stage, identifiers, location, title, technology) and attaches the
best local copy of each target document so a reviewer can verify against the bytes. Low-materiality fields (subtype,
version text, notes, uncertainties, page_count, relationships free text, usage_rights wording) are excluded and stay
'proposed'; the exclusion counts are written to the queue file (no silent caps).

Usage: python3 build_review_queue.py [--partitions 2]
"""
import argparse
import collections
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
R = os.path.join(ROOT, "registers")
MATERIAL = {"project_id", "project_name", "document_date", "document_type", "issuing_organization_or_parties",
            "project_scale", "development_stage", "docket_or_filing_ids", "location", "title", "technology"}


def local_copy(d):
    st = d.get("run2", {}).get("storage", {})
    if st.get("local_path") and os.path.exists(os.path.join(ROOT, st["local_path"])):
        return st["local_path"]
    sp = d.get("storage_path", "")
    parts = sp.split("/")
    if len(parts) >= 3:
        rec = os.path.join("originals_run2", "recovered_run1", parts[1], parts[-1])
        if os.path.exists(os.path.join(ROOT, rec)):
            return rec
    cr = os.path.join("cache_refetch", d["doc_id"] + os.path.splitext(sp)[1])
    if os.path.exists(os.path.join(ROOT, cr)):
        return cr
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--partitions", type=int, default=2)
    ap.add_argument("--scope", choices=["material", "remaining"], default="material",
                    help="material: proposed material-field corrections with a local copy; remaining: every other still-proposed "
                         "correction (low-materiality fields, and material ones lacking a local copy -> Run 1 Drive id given)")
    ap.add_argument("--out", default=os.path.join(R, "correction_review_queue.json"))
    a = ap.parse_args()
    with open(os.path.join(R, "corrections_ledger.json")) as f:
        corr = json.load(f)
    with open(os.path.join(R, "document_register_v2.json")) as f:
        docs = {d["doc_id"]: d for d in json.load(f)}
    inv_p = os.path.join(ROOT, "logs", "run1_drive_inventory.json")
    inv = json.load(open(inv_p)) if os.path.exists(inv_p) else []
    sel, excl = [], collections.Counter()
    for c in corr:
        if c.get("decision_status") != "proposed":
            continue
        top = (c.get("field") or "").split(".")[0]
        d = docs.get(c["doc_id"])
        lp = local_copy(d) if d else None
        if a.scope == "material":
            if top not in MATERIAL:
                excl[f"low_materiality:{top}"] += 1
                continue
            if not lp:
                excl["no_local_copy"] += 1
                continue
        elif top in MATERIAL and lp:
            excl["material_with_local_copy (covered by material scope)"] += 1
            continue
        drive_ids = [f["id"] for f in inv if f.get("title", "").startswith(c["doc_id"])] if not lp else []
        sel.append({"correction_id": c["correction_id"], "doc_id": c["doc_id"], "local_path": lp, "run1_drive_ids": drive_ids,
                    "field": c["field"], "current_value": c.get("original_value"), "proposed_value": c.get("proposed_value"),
                    "proposer_evidence": c.get("evidence"), "proposer_confidence": c.get("confidence"), "proposed_by": c.get("proposed_by")})
    by_doc = collections.defaultdict(list)
    for s in sel:
        by_doc[s["doc_id"]].append(s)
    parts = [[] for _ in range(a.partitions)]
    for did in sorted(by_doc, key=lambda k: -len(by_doc[k])):
        min(parts, key=len).extend(by_doc[did])
    out = {"schema": "run2.correction_review_queue.v1", "scope": a.scope, "material_fields": sorted(MATERIAL), "selected": len(sel),
           "excluded": dict(excl), "partitions": parts}
    with open(a.out, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps({"selected": len(sel), "docs": len(by_doc), "partition_sizes": [len(p) for p in parts], "excluded": dict(excl)}))


if __name__ == "__main__":
    main()
