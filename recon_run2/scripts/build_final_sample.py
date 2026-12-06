#!/usr/bin/env python3
"""Declared, seeded, stratified sample for the Run 2 final independent review -> reports/final_review_sample_<wave>.json

Strata (drawn from registers/*_v2 at call time; documents sampled in an earlier wave are excluded):
  F1 new Run 2 originals, round-robin across sources                  (n1)
  F2 new Run 2 commercial-category documents not already in F1        (n2)
  F3 Run 1 records with APPLIED corrections (is the v2 value right?)   (n3)
  F4 unassigned / multi-project datasets                               (n4)
  F5 recovered or distinct-version originals (byte-split large files)  (n5)
  R  Run 2 relationships with status confirmed/inferred                (nr records)
  X  agent-recorded crosswalk entries                                  (nx records)
Selection is deterministic: sort by sha256(seed + id) within each stratum.

Usage: python3 build_final_sample.py --wave 1 [--n1 8 --n2 4 --n3 5 --n4 2 --n5 2 --nr 10 --nx 10]
"""
import argparse
import collections
import glob
import hashlib
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
R = os.path.join(ROOT, "registers")
COMMERCIAL = {"power_purchase_agreement", "ppa_amendment", "other_commercial_contract", "energy_storage_agreement",
              "epc_contract", "financing_document", "site_control_document", "equipment_supply_agreement",
              "commissioning_record", "operational_report", "independent_engineer_report"}


def key(seed, x):
    return hashlib.sha256((seed + str(x)).encode()).hexdigest()


def load(n):
    with open(os.path.join(R, n)) as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wave", type=int, required=True)
    for k, v in (("n1", 8), ("n2", 4), ("n3", 5), ("n4", 2), ("n5", 2), ("nr", 10), ("nx", 10)):
        ap.add_argument("--" + k, type=int, default=v)
    a = ap.parse_args()
    seed = f"run2-final-sample-wave{a.wave}"
    docs = load("document_register_v2.json")
    rels = load("document_relationships.json")
    cw = load("identifier_crosswalk.json")
    corr = load("corrections_ledger.json")
    prior = set()
    for p in glob.glob(os.path.join(ROOT, "reports", "final_review_sample_wave*.json")):
        if not p.endswith(f"wave{a.wave}.json"):
            prior |= {d["doc_id"] for d in json.load(open(p))["documents"]}
    pool = [d for d in docs if d["doc_id"] not in prior]
    chosen, picked = [], set()

    def take(stratum, cands, n):
        out = 0
        for d in sorted(cands, key=lambda d: key(seed + stratum, d["doc_id"])):
            if out >= n:
                break
            if d["doc_id"] in picked:
                continue
            picked.add(d["doc_id"])
            st = d.get("run2", {}).get("storage", {})
            chosen.append({"stratum": stratum, "doc_id": d["doc_id"], "record_origin": d.get("record_origin"),
                           "source_id": d.get("source_id"), "project_id": d.get("project_id"), "document_type": d.get("document_type"),
                           "title": d.get("title"), "local_path": st.get("local_path") or d.get("storage_path"),
                           "applied_corrections": d.get("run2", {}).get("corrections_applied", [])})
            out += 1
        return out

    new = [d for d in pool if d.get("record_origin") == "run2_new"]
    by_src = collections.defaultdict(list)
    for d in sorted(new, key=lambda d: key(seed + "F1", d["doc_id"])):
        by_src[d.get("source_id")].append(d)
    rr = []
    while any(by_src.values()) and len(rr) < a.n1:
        for s in sorted(by_src):
            if by_src[s] and len(rr) < a.n1:
                rr.append(by_src[s].pop(0))
    take("F1_new_run2_by_source", rr, a.n1)
    take("F2_new_run2_commercial", [d for d in new if d.get("document_type") in COMMERCIAL], a.n2)
    applied_docs = {c["doc_id"] for c in corr if c.get("decision_status") == "applied"}
    take("F3_run1_with_applied_corrections", [d for d in pool if d["doc_id"] in applied_docs], a.n3)
    take("F4_unassigned_or_multi_project", [d for d in pool if d.get("project_id") in ("unknown", "unassigned", "", None)
                                            or d.get("project_association") == "multi_project_dataset"], a.n4)
    take("F5_recovered_or_distinct_version", [d for d in pool if d.get("record_origin") == "run2_distinct_version" or
                                              str(d.get("run2", {}).get("storage", {}).get("persistence_status", "")).startswith("drive_run2_byte_split")], a.n5)
    r_c = [r for r in rels if r.get("status") in ("confirmed", "inferred") and not str(r.get("rel_id", "")).startswith("RLS-")]
    r_pick = sorted(r_c, key=lambda r: key(seed + "R", r["rel_id"]))[:a.nr]
    x_c = [x for x in cw if x.get("status") == "agent_recorded_with_evidence"]
    x_pick = sorted(x_c, key=lambda x: key(seed + "X", x["crosswalk_id"]))[:a.nx]
    applied = {c["correction_id"]: c for c in corr if c.get("decision_status") == "applied"}
    out = {"schema": "run2.final_review_sample.v1", "sample_id": f"R2-FS-{a.wave}", "seed": seed,
           "declared_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "register_version": docs[0].get("register_version"),
           "excluded_prior_wave_docs": len(prior), "strata_sizes": dict(collections.Counter(c["stratum"] for c in chosen)),
           "documents": chosen,
           "applied_corrections_in_sample": [{k: applied[cid].get(k) for k in ("correction_id", "doc_id", "field", "original_value",
                                                                                "proposed_value", "applied_value", "evidence")}
                                             for d in chosen for cid in d["applied_corrections"] if cid in applied],
           "relationships": r_pick, "crosswalk": x_pick}
    p = os.path.join(ROOT, "reports", f"final_review_sample_wave{a.wave}.json")
    with open(p, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps({"sample": out["sample_id"], "documents": len(chosen), "strata": out["strata_sizes"],
                      "relationships": len(r_pick), "crosswalk": len(x_pick)}))


if __name__ == "__main__":
    main()
