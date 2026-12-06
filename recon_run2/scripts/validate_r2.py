#!/usr/bin/env python3
"""Run 2 register validator -> reports/validation_report_run2.json (+ printed summary).

Checks (each PASS / WARN / FAIL with counts and examples; failures are reported, never hidden):
  V01 unique doc_id and sha256; doc_id == DOC-<sha256[:12]>
  V02 SHA-256 of every locally held original equals the register (new collection, recovered, cache_refetch copies)
  V03 storage inventory: every record has a persistence_status; counts by status; Run 2 Drive items carry drive ids
  V04 relationship targets resolve to a register doc_id or carry an explicit not-collected target_state
  V05 project association: project_id resolves to the v2 project register, or is an explicit unassigned value
  V06 duplicate / version treatment: no duplicate hashes; distinct versions linked; no merges without decisions
  V07 CSV schema compatibility: every Run 1 column present, in Run 1 order, at the start of the v2 CSV header
  V08 baseline immutability: baseline_run1 snapshot hashes unchanged vs logs/baseline_snapshot_hashes.json, and
      Drive re-download comparison recorded in logs/baseline_immutability_check.json (if present)
  V09 rights / personal information: usage_rights non-empty; personal-information mentions flagged
  V10 corrections ledger integrity: applied corrections have evidence + reviewer + preserved Run 1 value
  V11 report counts derive from registers (consolidation_report vs recomputation)
  V12 controlled vocabulary: document_type in Run 1 vocabulary or declared Run 2 extensions; development_stage_normalized
      (deterministic companion of free-text development_stage) in the Run 1 vocabulary
"""
import collections
import csv
import hashlib
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("RUN2_ROOT") or os.path.dirname(HERE)
R = os.path.join(ROOT, "registers")
B = os.path.join(ROOT, "baseline_run1", "registers")
UNASSIGNED = {"unknown", "unassigned", "", None, "not_applicable", "multi_project_dataset"}
RUN2_TYPE_EXTENSIONS = {"power_purchase_agreement", "ppa_amendment", "energy_storage_agreement", "epc_contract",
                        "equipment_supply_agreement", "independent_engineer_report", "financing_document",
                        "commissioning_record", "operational_report", "operations_report", "construction_schedule",
                        "financial_disclosure", "procurement_document"}
PII = re.compile(r"personal (information|data)|home address|private individual|landowner name|PII", re.I)


def load(p, default=None):
    if not os.path.exists(p):
        return default
    with open(p) as f:
        return json.load(f)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


class V:
    def __init__(self):
        self.out = []

    def add(self, cid, name, status, counts=None, examples=None, note=""):
        self.out.append({"check": cid, "name": name, "status": status, "counts": counts or {},
                         "examples": (examples or [])[:15], "note": note})


def main():
    v = V()
    docs = load(os.path.join(R, "document_register_v2.json"), [])
    projs = load(os.path.join(R, "project_cluster_register_v2.json"), [])
    rels = load(os.path.join(R, "document_relationships.json"), [])
    corr = load(os.path.join(R, "corrections_ledger.json"), [])
    rep = load(os.path.join(R, "consolidation_report.json"), {})
    merges = load(os.path.join(R, "merge_decisions.json"), {})
    byid = {d["doc_id"]: d for d in docs}

    # V01
    ids = collections.Counter(d["doc_id"] for d in docs)
    hs = collections.Counter(d.get("sha256") for d in docs)
    bad_prefix = [d["doc_id"] for d in docs if not (d.get("sha256") and d["doc_id"] == "DOC-" + d["sha256"][:12])]
    dup_ids = [k for k, n in ids.items() if n > 1]
    dup_h = [k for k, n in hs.items() if n > 1]
    v.add("V01", "unique ids / hashes / content-addressed ids", "PASS" if not (dup_ids or dup_h or bad_prefix) else "FAIL",
          {"records": len(docs), "duplicate_ids": len(dup_ids), "duplicate_sha256": len(dup_h), "id_hash_mismatch": len(bad_prefix)},
          dup_ids + dup_h + bad_prefix)

    # V02
    checked, mism, missing = 0, [], []
    for d in docs:
        cands = []
        st = d.get("run2", {}).get("storage", {})
        if st.get("local_path"):
            cands.append(os.path.join(ROOT, st["local_path"]))
        if d.get("record_origin") == "run1":
            sp = d.get("storage_path", "")
            src = sp.split("/")[1] if sp.count("/") >= 2 else ""
            rec = os.path.join(ROOT, "originals_run2", "recovered_run1", src, os.path.basename(sp))
            if os.path.exists(rec):
                cands.append(rec)
            ext = os.path.splitext(sp)[1]
            cr = os.path.join(ROOT, "cache_refetch", d["doc_id"] + ext)
            if os.path.exists(cr):
                cands.append(cr)
        for p in cands:
            if not os.path.exists(p):
                missing.append(p)
                continue
            checked += 1
            if sha(p) != d.get("sha256"):
                mism.append({"doc_id": d["doc_id"], "path": os.path.relpath(p, ROOT)})
    run2_missing = [d["doc_id"] for d in docs if d.get("record_origin") != "run1" and d["run2"]["hash_verification"].get("local_hash") == "file_missing"]
    v.add("V02", "local original SHA-256 vs register", "PASS" if not mism and not run2_missing else "FAIL",
          {"files_hashed": checked, "mismatches": len(mism), "run2_records_without_local_file": len(run2_missing)},
          mism + run2_missing,
          "cache_refetch copies are byte-identical re-fetches kept for verification only; Run 1 Drive originals are not re-hashed here")

    # V03
    ps = collections.Counter(d.get("run2", {}).get("storage", {}).get("persistence_status", "MISSING") for d in docs)
    no_id = [d["doc_id"] for d in docs if any(not i.get("drive_id") for i in (d["run2"]["storage"].get("run2_drive") or {}).get("items", []))
             and d["run2"]["storage"].get("persistence_status", "").endswith("complete")]
    durable = sum(n for k, n in ps.items() if k.startswith("drive_"))
    st3 = "FAIL" if ps.get("MISSING") or no_id else ("PASS" if durable == len(docs) else "WARN")
    v.add("V03", "storage inventory", st3, dict(ps, durable_on_drive=durable, records=len(docs), complete_but_missing_drive_id=len(no_id)),
          no_id, "WARN = some records not yet durably stored on Drive (see persistence_status counts)")

    # V04
    bad = []
    for r in rels:
        if r.get("target_doc_id"):
            if r["target_doc_id"] not in byid:
                bad.append(r["rel_id"])
        elif not r.get("target_state") or r.get("target_state", "").startswith("collected"):
            bad.append(r["rel_id"])
        if r.get("source_doc_id") not in byid:
            bad.append(r["rel_id"] + ":source")
    v.add("V04", "relationship targets resolve or carry explicit missing state", "PASS" if not bad else "FAIL",
          {"relationships": len(rels), "unresolved": len(bad),
           "by_target_state": dict(collections.Counter(r.get("target_state") for r in rels))}, bad)

    # V05
    pids = {p["project_id"] for p in projs}
    malformed = [d["doc_id"] for d in docs if d.get("project_id") not in UNASSIGNED and not re.fullmatch(r"PRJ-[A-Z0-9][A-Z0-9-]*", str(d.get("project_id")))]
    stubs = [p["project_id"] for p in projs if p.get("record_origin") == "run2_stub"]
    unres = [d["doc_id"] for d in docs if d.get("project_id") not in pids and d.get("project_id") not in UNASSIGNED] + malformed
    unassigned = [d["doc_id"] for d in docs if d.get("project_id") in UNASSIGNED]
    new_no_ev = [d["doc_id"] for d in docs if d.get("record_origin") == "run2_new" and d.get("project_id") not in UNASSIGNED
                 and not (d.get("why_collected") or d.get("notes") or d.get("docket_or_filing_ids"))]
    v.add("V05", "project association resolves", "PASS" if not unres and not new_no_ev else "FAIL",
          {"unresolved_or_malformed_project_ids": len(unres), "malformed_project_ids": len(malformed), "stub_project_records": len(stubs),
           "explicitly_unassigned": len(unassigned), "run2_new_without_association_basis": len(new_no_ev)},
          unres + new_no_ev)

    # V06
    dv = [d for d in docs if d.get("record_origin") == "run2_distinct_version"]
    unlinked = [d["doc_id"] for d in dv if not any(r.get("source_doc_id") == d["doc_id"] or r.get("target_doc_id") == d["doc_id"] for r in rels)
                and not d.get("run2", {}).get("version_of")]
    merged = merges.get("merges", []) if isinstance(merges, dict) else merges
    undecided = [m for m in merged if not m.get("decision") and not m.get("rationale")]
    v.add("V06", "duplicate / version treatment", "PASS" if not dup_h and not unlinked and not undecided else "FAIL",
          {"distinct_versions": len(dv), "distinct_versions_unlinked": len(unlinked), "merges": len(merged), "merges_without_decision": len(undecided)},
          unlinked)

    # V07
    res = {}
    fails = []
    for n in ("document_register", "project_cluster_register", "source_register"):
        p1, p2 = os.path.join(B, f"{n}.csv"), os.path.join(R, f"{n}_v2.csv")
        if not os.path.exists(p2):
            fails.append(f"{n}_v2.csv missing")
            continue
        with open(p1, newline="") as f:
            h1 = next(csv.reader(f))
        with open(p2, newline="") as f:
            rd = csv.reader(f)
            h2 = next(rd)
            nrows = sum(1 for _ in rd)
        ok = h2[:len(h1)] == h1
        res[n] = {"run1_columns": len(h1), "v2_columns": len(h2), "prefix_compatible": ok, "v2_rows": nrows}
        if not ok:
            fails.append(n)
    v.add("V07", "CSV schema compatibility with Run 1", "PASS" if not fails else "FAIL", res, fails)

    # V08
    snap = load(os.path.join(ROOT, "logs", "baseline_snapshot_hashes.json"), {})
    changed = []
    for rel, h in (snap.get("files") or {}).items():
        p = os.path.join(ROOT, "baseline_run1", rel)
        if not os.path.exists(p) or sha(p) != h:
            changed.append(rel)
    drive = load(os.path.join(ROOT, "logs", "baseline_immutability_check.json"), {})
    dmis = [x for x in drive.get("checks", []) if not x.get("match")]
    st8 = "FAIL" if changed or dmis else ("PASS" if snap and drive.get("checks") else "WARN")
    v.add("V08", "Run 1 baseline immutability", st8,
          {"snapshot_files": len(snap.get("files") or {}), "snapshot_changed": len(changed),
           "drive_redownload_checks": len(drive.get("checks", [])), "drive_mismatches": len(dmis)},
          changed + [x.get("title") for x in dmis], "WARN = a check source is absent (see counts)")

    # V09
    no_rights = [d["doc_id"] for d in docs if not str(d.get("usage_rights") or "").strip()]
    pii = [d["doc_id"] for d in docs if PII.search(json.dumps({k: d.get(k) for k in ("usage_rights", "notes", "uncertainties")}))]
    v.add("V09", "rights and personal-information flags", "PASS" if not no_rights else "FAIL",
          {"records_without_usage_rights": len(no_rights), "records_with_personal_information_mention": len(pii)},
          no_rights, "personal-information mentions are flags for owner review, not failures")

    # V10
    badc = []
    for c in corr:
        if c.get("decision_status") == "applied":
            d = byid.get(c["doc_id"], {})
            top = (c.get("field") or "").split(".")[0]
            if not c.get("evidence") or not c.get("reviewer") or top not in d.get("run2", {}).get("original_values", {}):
                badc.append(c["correction_id"])
    over = collections.Counter((c["doc_id"], (c.get("field") or "").split(".")[0]) for c in corr if c.get("decision_status") == "applied")
    overlaps = [f"{k[0]}:{k[1]}" for k, n in over.items() if n > 1]
    v.add("V10", "corrections ledger integrity", "FAIL" if badc else ("WARN" if overlaps else "PASS"),
          {"corrections": len(corr), "by_status": dict(collections.Counter(c.get("decision_status") for c in corr)), "applied_incomplete": len(badc),
           "fields_with_multiple_applied_corrections": len(overlaps)}, badc + overlaps,
          "WARN = several applied corrections touch the same top-level field; the later one wins - check ordering")

    # V11
    recomputed = {"documents_total": len(docs),
                  "documents_run1": sum(1 for d in docs if d.get("record_origin") == "run1"),
                  "documents_run2_new": sum(1 for d in docs if d.get("record_origin") == "run2_new"),
                  "projects_total": len(projs), "relationships_total": len(rels), "corrections_total": len(corr)}
    diff = {k: (rep.get(k), x) for k, x in recomputed.items() if rep.get(k) != x}
    v.add("V11", "report counts derive from registers", "PASS" if not diff else "FAIL", recomputed, [diff] if diff else [])

    # V12
    d1 = load(os.path.join(B, "document_register.json"), [])
    d1 = d1["documents"] if isinstance(d1, dict) else d1
    tv = {x.get("document_type") for x in d1} | RUN2_TYPE_EXTENSIONS
    sv = {x.get("development_stage") for x in d1}
    bad_t = [d["doc_id"] + ":" + str(d.get("document_type")) for d in docs if d.get("document_type") not in tv]
    bad_s = [d["doc_id"] for d in docs if d.get("development_stage_normalized") not in sv]
    ext = collections.Counter(d.get("document_type") for d in docs if d.get("document_type") in RUN2_TYPE_EXTENSIONS - {x.get("document_type") for x in d1})
    v.add("V12", "controlled vocabulary (document_type; development_stage_normalized companion)", "PASS" if not bad_t and not bad_s else "FAIL",
          {"document_type_outside_vocabulary": len(bad_t), "stage_normalized_outside_vocabulary": len(bad_s),
           "run2_type_extensions_used": dict(ext)}, bad_t + bad_s,
          "Run 2 type extensions are the declared commercial types in AGENT_PROTOCOL_RUN2.md")

    summary = collections.Counter(x["status"] for x in v.out)
    out = {"schema": "run2.validation_report.v1", "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "register_version": docs[0].get("register_version") if docs else None, "summary": dict(summary), "checks": v.out}
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    with open(os.path.join(ROOT, "reports", "validation_report_run2.json"), "w") as f:
        json.dump(out, f, indent=1)
    for x in v.out:
        print(f'{x["check"]} {x["status"]:4} {x["name"]}: {json.dumps(x["counts"])[:300]}')
    print("SUMMARY", dict(summary))
    return 1 if summary.get("FAIL") else 0


if __name__ == "__main__":
    sys.exit(main())
