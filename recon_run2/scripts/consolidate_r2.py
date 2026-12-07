#!/usr/bin/env python3
"""Run 2 consolidation: build versioned v2 registers and ledgers from the immutable Run 1 baseline plus Run 2
append-only working records. Registers are authoritative; every report count must derive from these outputs.

Inputs
  baseline_run1/registers/{document,project_cluster,source}_register.json      (immutable Run 1 baseline)
  shared/agents/<AGENT>/{documents,doc_patches,sources,projects,attempts,relationships,crosswalk,
                         missing_references,corrections}.jsonl               (Run 2 append-only agent records)
  shared/reviews/*.jsonl                                                       (fresh-context review verdicts)
  registers/{crosswalk_seed,relationships_seed}.jsonl                          (deterministic UNVERIFIED seeds)
  registers/coordinator_decisions.json   {"corrections": {CORR-id: {"decision": applied|rejected|proposed|disputed,
                                          "reviewer": .., "rationale": ..}}, "merges": [...], "doc_overrides": {...}}
  registers/machine_checks.json          (date normalization proposals -> companion field document_date_iso)
  logs/{recovery_log,persistence_plan,persistence_uploads,persistence_readback,refetch_log}.jsonl
  logs/run1_drive_inventory.json          (Run 1 Drive file ids for originals)
  registers/near_duplicates.json          (optional; text-level near-duplicate / version findings)

Outputs (registers/, version tag V2 = "run2-v2.<n>")
  document_register_v2.{json,csv}  source_register_v2.{json,csv}  project_cluster_register_v2.{json,csv}
  corrections_ledger.{json,csv}    merge_decisions.json            run2_additions.json
  identifier_crosswalk.{json,csv}  document_relationships.{json,csv}  missing_references.{json,csv}
  discovery_attempts_run2.json     storage_manifest.json           consolidation_report.json

Policy
  * Run 1 values are never deleted. An applied correction changes the v2 field value and keeps the Run 1 value in
    run2.original_values and in the corrections ledger (original, proposed, evidence, confidence, reviewer, decision).
  * Deterministic normalizations are added as companion fields (document_date_iso) - the original text is kept.
  * A correction is APPLIED only if the coordinator decision file says so (rule: two independent concurring judgments
    with cited evidence, e.g. Run 1 verifier + Run 2 adjudicator, or proposer + fresh-context reviewer). Otherwise it
    stays 'proposed' (or 'rejected'/'disputed').
  * Projects are never merged on name/developer/location/capacity alone; merges come only from merge decisions.
"""
import collections
import csv
import glob
import sys
import json
import os
import re
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "baseline_run1", "registers")
R = os.path.join(ROOT, "registers")
VERSION = os.environ.get("RUN2_REG_VERSION", "run2-v2.0")


def jl(p):
    out = []
    if os.path.exists(p):
        for i, line in enumerate(open(p, encoding="utf-8"), 1):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except Exception:
                    out.append({"_parse_error": True, "_file": p, "_line": i})
    return out


def jload(p, default):
    return json.load(open(p)) if os.path.exists(p) else default


def cell(v):
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return "" if v is None else str(v)


def write_csv(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([cell(r.get(c)) for c in cols])


STAGE_RULES = [(r"decommission|repower", "repowering_or_decommissioning"), (r"operat|in[- ]service|\bCOD\b achieved|commercial operation (began|commenced)", "operations"),
               (r"construct", "construction"), (r"commission", "commissioning"), (r"financ", "financing"),
               (r"offtake|\bPPA\b|procurement|commercial", "offtake_commercial"),
               (r"interconnection agreement|\bL?GIA\b|\bISA\b", "interconnection_agreement"), (r"interconnection", "interconnection_study"),
               (r"permit|siting|licens|certificat|zoning|nepa|ceqa", "permitting"), (r"multiple|various|mixed", "multiple"),
               (r"early|prospect|pre-?development|development", "early_development")]


def _stage_one(part):
    main = part.split("(", 1)[0].strip().lower()
    if main.startswith("pre-construction") or main.startswith("preconstruction"):
        for rx, v in ((r"\bPPA\b|\bIRP\b|offtake|procurement", "offtake_commercial"), (r"interconnection", "interconnection_study"),
                      (r"permit|licens|certificat|siting", "permitting")):
            if re.search(rx, part, re.I):
                return v
        return "unknown"
    if main.startswith("pre-") or main.startswith("pre "):  # 'pre-COD', 'pre-LGIA', 'pre-financing' qualify a stage, not name one
        return "unknown"
    for txt in (main, part):
        for rx, v in STAGE_RULES:
            if re.search(rx, txt, re.I):
                return v
    return "unknown"


def normalize_stage(raw, vocab):
    """Deterministic companion value in the Run 1 development_stage vocabulary; the original text is kept unchanged.
    Composite values naming more than one stage ('operating / construction') map to 'multiple'."""
    s = str(raw or "").strip()
    if not s:
        return "unknown"
    head = re.split(r"\s*[(;:/,]", s, maxsplit=1)[0].strip().lower().replace(" ", "_")
    if head in vocab and "/" not in s.split("(", 1)[0]:
        return head
    parts = [x for x in re.split(r"\s*/\s*(?![^()]*\))", s) if x.strip()]
    vals = {_stage_one(x) for x in parts} - {"unknown"}
    if len(vals) > 1:
        return "multiple"
    return vals.pop() if vals else "unknown"


def agent_files(kind):
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, "shared", "agents", "*", f"{kind}.jsonl"))):
        agent = os.path.basename(os.path.dirname(p))
        if agent.startswith("SMOKE"):
            continue
        for r in jl(p):
            r.setdefault("recorded_by_agent", agent)
            r["_agent"] = agent
            rows.append(r)
    return rows


class StableIds:
    """Persistent agent-row -> register-id assignments (registers/id_assignments.json).

    Agent rows are keyed by "<agent>#<ordinal within that agent's file>" (agent files are append-only), so ids
    do not shift when another agent's rows sort earlier. On first use the map is seeded by matching agent rows to
    the ids already published in the existing register (content match), so published ids are preserved."""

    def __init__(self, path, existing):
        self.path, self.m = path, jload(path, None)
        self.seeding = self.m is None
        self.m = self.m or {}
        self.existing = existing  # kind -> {content_key: [ids...]}; only consulted while seeding
        self.ord = collections.Counter()

    def key(self, kind, agent):
        k = f"{agent}#{self.ord[(kind, agent)]}"
        self.ord[(kind, agent)] += 1
        return k

    def resolve(self, kind, prefix, pending, floor):
        """pending: list of (agent_key, content_key, row, id_field). Assigns ids in place."""
        km = self.m.setdefault(kind, {})
        todo = []
        for ak, ck, row, f in pending:
            if ak in km:
                row[f] = km[ak]
                continue
            lst = self.existing.get(kind, {}).get(ck) if self.seeding else None
            if lst:
                row[f] = km[ak] = lst.pop(0)
            else:
                todo.append((ak, row, f))
        nums = [int(v.rsplit("-", 1)[1]) for v in km.values()] + [floor]
        for ids in (self.existing.get(kind, {}).values() if self.seeding else []):
            nums += [int(v.rsplit("-", 1)[1]) for v in ids]
        n = max(nums)
        for ak, row, f in todo:
            n += 1
            row[f] = km[ak] = f"{prefix}-{n:05d}"

    def save(self):
        json.dump(self.m, open(self.path, "w"), indent=0, sort_keys=True)


def _ck(*vals):
    return json.dumps([str(v) if v is not None else None for v in vals], ensure_ascii=False)


def main():
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    docs1 = json.load(open(os.path.join(B, "document_register.json")))
    projs1 = json.load(open(os.path.join(B, "project_cluster_register.json")))
    srcs1 = json.load(open(os.path.join(B, "source_register.json")))
    run1_cols = {n: next(csv.reader(open(os.path.join(B, f"{n}.csv")))) for n in
                 ("document_register", "project_cluster_register", "source_register")}
    decisions = jload(os.path.join(R, "coordinator_decisions.json"), {"corrections": {}, "merges": [], "doc_overrides": {}})
    report = {"version": VERSION, "built_at": now, "warnings": []}

    # ---------------- documents ----------------
    docs = {}
    for d in docs1:
        r = json.loads(json.dumps(d))
        r["record_origin"] = "run1"
        r["run2"] = {"original_values": {}, "corrections_applied": [], "corrections_proposed": [], "reviews": [],
                     "relationships_added": [], "storage": {}, "hash_verification": {}}
        docs[d["doc_id"]] = r
    new_docs = []
    for r in agent_files("documents"):
        if r.get("_parse_error"):
            report["warnings"].append(f"parse error {r}")
            continue
        did = r["doc_id"]
        if did in docs:
            report["warnings"].append(f"duplicate doc record {did} from {r['_agent']} ignored (first kept)")
            continue
        r = dict(r)
        r.pop("_agent", None)
        r["record_origin"] = "run2_new"
        r["run2"] = {"original_values": {}, "corrections_applied": [], "corrections_proposed": [], "reviews": [],
                     "relationships_added": [], "storage": {}, "hash_verification": {}}
        docs[did] = r
        new_docs.append(did)
    for p in agent_files("doc_patches"):
        did = p.get("doc_id")
        if did not in docs:
            report["warnings"].append(f"doc_patch for unknown {did}")
            continue
        if docs[did]["record_origin"] == "run1":
            report["warnings"].append(f"doc_patch on Run 1 record {did} by {p['_agent']} converted to proposal (Run 1 values change only via corrections)")
            continue
        for k, v in (p.get("set") or {}).items():
            docs[did].setdefault("patch_history", []).append({"field": k, "old": docs[did].get(k), "new": v,
                                                              "by": p["_agent"], "at": p.get("recorded_at")})
            docs[did][k] = v
    # distinct versions from recovery (bytes differ)
    for rr in jl(os.path.join(ROOT, "logs", "recovery_log.jsonl")):
        if rr.get("status") == "bytes_differ" and rr.get("distinct_version_doc_id"):
            nid = rr["distinct_version_doc_id"]
            if not os.path.exists(os.path.join(ROOT, rr.get("local_path", ""))):
                report["warnings"].append(f"distinct version {nid} skipped: file absent (attempt superseded)")
                continue
            if nid not in docs and rr["doc_id"] in docs:
                base = docs[rr["doc_id"]]
                v = {k: base.get(k) for k in ("source_id", "source_url", "landing_page_url", "title", "document_type",
                                                 "document_subtype", "project_id", "project_name", "project_aliases",
                                                 "technology", "project_scale", "location", "document_date",
                                                 "issuing_organization_or_parties", "development_stage",
                                                 "docket_or_filing_ids", "usage_rights")}
                v.update({"doc_id": nid, "sha256": rr["observed_sha256"], "file_size_bytes": rr["observed_size_bytes"],
                          "storage_path": rr["local_path"], "retrieval_date": rr["attempt_ts"],
                          "original_filename": os.path.basename(rr["local_path"]).split("__", 1)[-1],
                          "record_origin": "run2_distinct_version", "collection_run": "run2",
                          "relationships": [{"relation": "version_of", "target": rr["doc_id"],
                                             "evidence": "same source URL re-fetched in Run 2; bytes differ (server-rendered output); metadata copied from Run 1 record, unverified for this version"}],
                          "uncertainties": ["Distinct byte version of the same source item; Run 1 original bytes remain unrecovered.",
                                            "Descriptive metadata inherited from the Run 1 record, not independently re-assessed."],
                          "run2": {"original_values": {}, "corrections_applied": [], "corrections_proposed": [],
                                   "reviews": [], "relationships_added": [], "storage": {}, "hash_verification": {},
                                   "version_of": rr["doc_id"]}})
                docs[nid] = v
                new_docs.append(nid)

    # ---------------- corrections ledger ----------------
    corr = []
    for c in agent_files("corrections"):
        if c.get("_parse_error"):
            continue
        cid = "CORR-" + re.sub(r"[^A-Za-z0-9]", "", c["_agent"]) + f"-{len([x for x in corr if x['proposed_by'] == c['_agent']]) + 1:04d}"
        dec = decisions.get("corrections", {}).get(cid, {})
        row = {"correction_id": cid, "doc_id": c.get("doc_id"), "field": c.get("field"),
               "original_value": c.get("original_value"), "proposed_value": c.get("proposed_value"),
               "evidence": c.get("evidence"), "confidence": c.get("confidence"),
               "correction_class": c.get("correction_class", "unspecified"), "notes": c.get("notes", ""),
               "proposed_by": c["_agent"], "proposed_at": c.get("recorded_at"),
               "reviewer": dec.get("reviewer", ""), "review_verdict": dec.get("review_verdict", ""),
               "decision_status": dec.get("decision", "proposed"), "decision_rationale": dec.get("rationale", ""),
               "applied_value": dec.get("applied_value")}
        corr.append(row)
    applied = 0
    for row in corr:
        d = docs.get(row["doc_id"])
        if not d:
            row["decision_status"] = row["decision_status"] if row["decision_status"] != "applied" else "proposed"
            row["decision_rationale"] += " | target doc not in register"
            continue
        if row["decision_status"] == "applied":
            field = row["field"]
            newv = row["applied_value"] if row["applied_value"] is not None else row["proposed_value"]
            top = field.split(".")[0]
            if top not in d.get("run2", {}).get("original_values", {}):
                d["run2"]["original_values"][top] = json.loads(json.dumps(d.get(top)))
            if "." in field and isinstance(d.get(top), dict):
                d[top][field.split(".", 1)[1]] = newv
            else:
                d[field] = newv
            d["run2"]["corrections_applied"].append(row["correction_id"])
            applied += 1
        elif row["decision_status"] == "accepted_annotation":
            d["run2"].setdefault("corrections_accepted_not_applied", []).append(row["correction_id"])
        elif row["decision_status"] in ("proposed", "disputed"):
            d["run2"]["corrections_proposed"].append(row["correction_id"])
        else:
            d["run2"].setdefault("corrections_rejected", []).append(row["correction_id"])
    # coordinator doc overrides (e.g., reattribution) recorded as decisions with rationale
    for did, ov in (decisions.get("doc_overrides") or {}).items():
        if did in docs:
            for k, v in ov.get("set", {}).items():
                docs[did]["run2"]["original_values"].setdefault(k, json.loads(json.dumps(docs[did].get(k))))
                docs[did][k] = v
            docs[did]["run2"].setdefault("coordinator_overrides", []).append(ov)
    # coordinator type normalizations: agent-assigned document_type outside the Run 1 vocabulary -> Run 1 term
    for d in docs.values():
        tn = (decisions.get("type_normalizations") or {}).get(d.get("document_type"))
        if tn and d.get("record_origin") != "run1":
            d["run2"]["original_values"].setdefault("document_type", d["document_type"])
            d["document_type"] = tn["to"]
            d["run2"].setdefault("coordinator_overrides", []).append(
                {"set": {"document_type": tn["to"]}, "rationale": tn["rationale"], "decided_by": "coordinator", "decided_at": tn.get("decided_at")})

    # machine field text-support labels (does the value appear in the document's own extracted text?)
    fts = jload(os.path.join(R, "field_text_support.json"), {}).get("documents", {})
    for did, r in fts.items():
        if did in docs:
            docs[did]["run2"]["field_text_support"] = r

    # machine-normalized companion fields
    mc = jload(os.path.join(R, "machine_checks.json"), {"rows": []})
    for row in mc.get("rows", []):
        if row["check"] == "C02_iso_date" and row["doc_id"] in docs:
            d = docs[row["doc_id"]]
            if row["result"] == "pass":
                d["document_date_iso"] = row["observed"]
            elif row["result"] == "normalization_proposal":
                d["document_date_iso"] = row["proposed"]
                d.setdefault("run2", {}).setdefault("machine_normalizations", []).append(
                    {"field": "document_date_iso", "from": row["observed"], "to": row["proposed"], "rule": row["rule"], "check_id": row["check_id"]})
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import machine_checks as _mc  # same deterministic rules for Run 2 records not covered by machine_checks.json
    stage_vocab = sorted({x.get("development_stage") for x in docs1 if x.get("development_stage")})
    for d in docs.values():
        if "document_date_iso" not in d:
            raw = str(d.get("document_date") or "").strip()
            if _mc.iso_ok(raw):
                d["document_date_iso"] = raw
            else:
                p_ = _mc.propose_iso(raw) if raw else None
                d["document_date_iso"] = p_ or "unknown"
                if p_:
                    d["run2"].setdefault("machine_normalizations", []).append(
                        {"field": "document_date_iso", "from": raw, "to": p_, "rule": "machine_checks.propose_iso (single unambiguous date)"})
        d["development_stage_normalized"] = normalize_stage(d.get("development_stage"), stage_vocab)

    # ---------------- reviews ----------------
    rev_rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, "shared", "reviews", "*.jsonl"))):
        for r in jl(p):
            r["_file"] = os.path.basename(p)
            rev_rows.append(r)
            if r.get("doc_id") in docs:
                docs[r["doc_id"]]["run2"]["reviews"].append({k: r.get(k) for k in (
                    "file_hash_ok", "provenance", "authentic_original", "association_verdict", "metadata_issues",
                    "relationship_issues", "rights_privacy_flags")} | {"review_file": r["_file"]})

    # ---------------- storage + hash verification ----------------
    inv = jload(os.path.join(ROOT, "logs", "run1_drive_inventory.json"), [])
    inv_by = collections.defaultdict(list)
    for f in inv:
        m = re.match(r"^(DOC-[0-9a-f]{12})", f.get("title", ""))
        if m and not f.get("trashed"):
            inv_by[m.group(1)].append(f)
    plan = jl(os.path.join(ROOT, "logs", "persistence_plan.jsonl"))
    upl = {r["file"]: r for r in jl(os.path.join(ROOT, "logs", "persistence_uploads.jsonl"))}
    rb = collections.defaultdict(list)
    for r in jl(os.path.join(ROOT, "logs", "persistence_readback.jsonl")):
        rb[r["file"]].append(r)
    parts_by = collections.defaultdict(list)
    for p in plan:
        parts_by[p["doc_id"]].append(p)
    rec_status = {}
    for r in jl(os.path.join(ROOT, "logs", "recovery_log.jsonl")):
        if r.get("status") in ("recovered_exact", "bytes_differ", "failed"):
            if rec_status.get(r["doc_id"], {}).get("status") != "recovered_exact":
                rec_status[r["doc_id"]] = r
    refetch = {}
    for r in jl(os.path.join(ROOT, "logs", "refetch_log.jsonl")):
        if r.get("status") == "dry_run":
            continue
        prev = refetch.get(r["doc_id"])
        if not prev or prev.get("status") != "match":
            refetch[r["doc_id"]] = r
    new_up = {r["file"]: r for r in jl(os.path.join(ROOT, "logs", "new_collection_uploads.jsonl"))}
    new_plan = jl(os.path.join(ROOT, "logs", "new_collection_plan.jsonl"))
    new_rb = collections.defaultdict(list)
    for r in jl(os.path.join(ROOT, "logs", "new_collection_readback.jsonl")):
        new_rb[r["file"]].append(r)
    storage = []
    for did, d in docs.items():
        st = {"doc_id": did, "record_origin": d["record_origin"], "sha256": d.get("sha256"),
              "file_size_bytes": d.get("file_size_bytes")}
        hv = {"local_hash": "unverified", "drive_metadata_checksum": "not_exposed_by_connector",
              "drive_readback_hash": "not_performed", "source_refetch_hash": "not_performed"}
        if d["record_origin"] == "run1":
            f = inv_by.get(did, [])
            st["run1_drive"] = [{"id": x["id"], "title": x.get("title"), "folder": x.get("parent_folder_title"),
                                 "fileSize": x.get("fileSize")} for x in f]
            if f:
                st["run1_drive_size_matches_register"] = any(str(x.get("fileSize")) == str(d.get("file_size_bytes")) for x in f)
            rs = rec_status.get(did)
            if parts_by.get(did):
                pl = parts_by[did]
                st["run2_drive"] = {"mode": "byte_split" if any(p["role"] == "part" for p in pl) else "whole_file",
                                    "items": [{"title": p["title"], "role": p["role"], "sha256": p["sha256"], "size": p["size"],
                                               "drive_id": upl.get(p["file"], {}).get("drive_id"),
                                               "readback": [x["match"] for x in rb.get(p["file"], [])]} for p in pl]}
                n_up = sum(1 for p in pl if p["file"] in upl)
                st["run2_drive"]["uploaded"] = f"{n_up}/{len(pl)}"
            if f:
                st["persistence_status"] = "drive_run1_whole_file"
            elif parts_by.get(did) and all(p["file"] in upl for p in parts_by[did]):
                st["persistence_status"] = "drive_run2_byte_split_complete"
            elif parts_by.get(did):
                st["persistence_status"] = "drive_run2_byte_split_incomplete"
            elif rs and rs.get("status") == "failed":
                st["persistence_status"] = "not_persisted_unrecovered"
            else:
                st["persistence_status"] = "not_persisted"
            if rs and rs.get("status") == "recovered_exact":
                hv["local_hash"] = "match (Run 2 re-fetch, recovered_run1 copy)"
                hv["source_refetch_hash"] = "match"
            rf = refetch.get(did)
            if rf:
                hv["source_refetch_hash"] = {"match": "match", "differ": "differ_at_source (Run 1 bytes not replaced)",
                                             "failed": "refetch_failed", "skipped_local_copy": hv["source_refetch_hash"],
                                             "skipped_nonfetchable": "not_fetchable"}.get(rf["status"], rf["status"])
                if rf["status"] == "match":
                    hv["local_hash"] = "match (cache_refetch copy)"
            rbs = [x for p in parts_by.get(did, []) for x in rb.get(p["file"], [])]
            if rbs:
                hv["drive_readback_hash"] = "match" if all(x["match"] for x in rbs) else "MISMATCH"
                hv["drive_readback_scope"] = f"{len(rbs)} of {len(parts_by[did])} transport items read back"
        else:
            sp = d.get("storage_path", "")
            lp = os.path.join(ROOT, sp)
            st["local_path"] = sp
            if os.path.exists(lp):
                import hashlib
                h = hashlib.sha256(open(lp, "rb").read()).hexdigest()
                hv["local_hash"] = "match" if h == d.get("sha256") else "MISMATCH"
            else:
                hv["local_hash"] = "file_missing"
            pl = parts_by.get(did)
            nu = [new_up[k] for k in new_up if new_up[k].get("doc_id") == did]
            if pl:
                st["run2_drive"] = {"items": [{"title": p["title"], "drive_id": upl.get(p["file"], {}).get("drive_id")} for p in pl]}
                st["persistence_status"] = "drive_run2_byte_split_complete" if all(p["file"] in upl for p in pl) else "drive_run2_byte_split_incomplete"
            elif nu:
                npl = [q for q in new_plan if q["doc_id"] == did]
                st["run2_drive"] = {"mode": "byte_split" if any(q["role"] == "part" for q in npl) else "whole_file",
                                    "items": [{"title": x.get("title"), "drive_id": x.get("drive_id"), "role": x.get("role"),
                                               "sha256": x.get("sha256"),
                                               "readback": [y["match"] for y in new_rb.get(x["file"], [])]} for x in nu],
                                    "uploaded": f"{len(nu)}/{len(npl)}"}
                done = npl and all(q["file"] in new_up for q in npl)
                st["persistence_status"] = "drive_run2_complete" if done else "drive_run2_incomplete"
                nrb = [y for x in nu for y in new_rb.get(x["file"], [])]
                if nrb:
                    hv["drive_readback_hash"] = "match" if all(y["match"] for y in nrb) else "MISMATCH"
                    hv["drive_readback_scope"] = f"{len(nrb)} of {len(npl)} items read back"
            else:
                st["persistence_status"] = "local_only_pending_upload"
        st["hash_verification"] = hv
        d["run2"]["storage"] = {k: v for k, v in st.items() if k not in ("doc_id", "record_origin", "sha256", "file_size_bytes", "hash_verification")}
        d["run2"]["hash_verification"] = hv
        storage.append(st)

    # ---------------- relationships ----------------
    rels = []
    for s in jl(os.path.join(R, "relationships_seed.jsonl")):
        rels.append({"rel_id": s["seed_id"], "source_doc_id": s["source_doc_id"], "relation": s["relation"],
                     "target": s["target"], "target_doc_id": s.get("target_doc_id"), "status": "run1_recorded_unverified",
                     "evidence": s.get("evidence_as_recorded", ""), "recorded_by": "run1 (document_register.relationships)"})
    for i, (nid, d) in enumerate(sorted((k, x) for k, x in docs.items() if x.get("record_origin") == "run2_distinct_version")):
        rels.append({"rel_id": f"RLV-{i + 1:05d}", "source_doc_id": nid, "relation": "version_of",
                     "target": d["run2"].get("version_of"), "target_doc_id": d["run2"].get("version_of"), "status": "confirmed",
                     "evidence": "same source URL re-fetched in Run 2 (recovery_log); bytes differ from the Run 1 SHA-256 (server-rendered output)",
                     "recorded_by": "coordinator (recovery_log)"})
    prev_reg = {}
    for kind, fn, idf, ckf in (("relationships", "document_relationships.json", "rel_id",
                                lambda x: _ck(x.get("recorded_by"), x.get("run2_original", {}).get("source_doc_id", x.get("source_doc_id")),
                                              x.get("relation"), x.get("run2_original", {}).get("target", x.get("target")), x.get("evidence"))),
                               ("crosswalk", "identifier_crosswalk.json", "crosswalk_id",
                                lambda x: _ck(x.get("recorded_by"), x.get("entity_id"), x.get("identifier_type"), x.get("identifier_value"), x.get("evidence"))),
                               ("missing_references", "missing_references.json", "missing_id",
                                lambda x: _ck(x.get("recorded_by"), x.get("referenced_by_doc_id"), x.get("description"), x.get("detail")))):
        bucket = collections.defaultdict(list)
        for x in jload(os.path.join(R, fn), []):
            if str(x.get(idf, ""))[:4] in ("RL2-", "CW2-", "MR2-"):
                bucket[ckf(x)].append(x[idf])
        prev_reg[kind] = bucket
    ids = StableIds(os.path.join(R, "id_assignments.json"), prev_reg)
    pending = []
    for r in agent_files("relationships"):
        ak = ids.key("relationships", r["_agent"])
        if r.get("_parse_error"):
            continue
        t = str(r.get("target", ""))
        m = re.match(r"^(DOC-[0-9a-f]{12})", t)
        row = {"rel_id": None, "source_doc_id": r.get("source_doc_id"), "relation": r.get("relation"),
               "target": t, "target_doc_id": m.group(1) if m else None,
               "status": r.get("status", "inferred"), "evidence": r.get("evidence", ""), "recorded_by": r["_agent"],
               "notes": r.get("notes", "")}
        pending.append((ak, _ck(row["recorded_by"], row["source_doc_id"], row["relation"], row["target"], row["evidence"]), row, "rel_id"))
        rels.append(row)
    ids.resolve("relationships", "RL2", pending, floor=len(rels))
    # coordinator relationship overrides (two concurring judgments recorded in coordinator_decisions.json)
    for ov in decisions.get("relationship_overrides") or []:
        hit = [r for r in rels if all(r.get(k) == v for k, v in ov["match"].items())]
        meta = {k: ov[k] for k in ("action", "set", "rationale", "decided_by", "decided_at", "correction_id") if k in ov}
        if not hit or (ov["action"] == "reverse_direction" and len(hit) != 1):
            report["warnings"].append(f"relationship override matched {len(hit)} rows: {ov['match']}")
            continue
        for r in hit:  # withdraw / set apply to every row recording the same edge (duplicates from several agents)
            orig = r.setdefault("run2_original", {})
            if ov["action"] == "reverse_direction" and r.get("target_doc_id"):
                orig.update({"source_doc_id": r["source_doc_id"], "target": r["target"], "target_doc_id": r["target_doc_id"]})
                r["source_doc_id"], r["target"], r["target_doc_id"] = r["target_doc_id"], r["source_doc_id"], r["source_doc_id"]
            elif ov["action"] == "withdraw":
                orig.setdefault("status", r.get("status"))
                r["status"] = "withdrawn_after_review"
            elif ov["action"] == "set" and set(ov.get("set", {})) <= {"relation", "status"}:
                for k, v in ov["set"].items():
                    orig.setdefault(k, r.get(k))
                    r[k] = v
            else:
                report["warnings"].append(f"relationship override action not applicable: {ov}")
                continue
            r.setdefault("coordinator_overrides", []).append(meta)
            r["coordinator_override"] = meta
    for r in rels:
        tid = r.get("target_doc_id")
        if tid and tid in docs:
            r["target_state"] = "collected_" + ("run1" if docs[tid]["record_origin"] == "run1" else "run2")
        elif tid:
            r["target_state"] = "unresolved_doc_id"
        elif str(r.get("target", "")).startswith("MISSING:"):
            r["target_state"] = "referenced_not_collected"
        else:
            r["target_state"] = "free_text_reference_not_collected"
        r["source_resolves"] = r.get("source_doc_id") in docs
        if r["source_resolves"] and r["recorded_by"] != "run1 (document_register.relationships)":
            docs[r["source_doc_id"]]["run2"]["relationships_added"].append(r["rel_id"])

    # ---------------- crosswalk ----------------
    cw = []
    for s in jl(os.path.join(R, "crosswalk_seed.jsonl")):
        cw.append({"crosswalk_id": s["seed_id"], "entity_id": s["entity_id"], "identifier_type": s["identifier_type"],
                   "identifier_value": s["identifier_value"], "evidence": s["evidence"], "source_doc_id": s.get("source_doc_id"),
                   "time_applicability": "unknown", "confidence": "unverified_seed", "status": "seed_unverified",
                   "recorded_by": "run1 register field (" + s["provenance"] + ")", "notes": s.get("raw_text", "")})
    corro = jload(os.path.join(R, "crosswalk_text_corroboration.json"), {}).get("seeds", {})
    for x in cw:
        k = corro.get(x["crosswalk_id"])
        if k and k.get("status") in ("seed_text_corroborated", "seed_core_token_corroborated"):
            x["status"] = k["status"]
            x["confidence"] = "machine_text_match" if k["status"] == "seed_text_corroborated" else "machine_core_token_match"
            x["source_doc_id"] = x["source_doc_id"] or k.get("first_doc_id")
            x["evidence"] = (f"identifier {'string' if k['status'] == 'seed_text_corroborated' else 'core token ' + repr(k.get('matched_token'))} "
                             f"found in text of {k['first_doc_id']} (+{k['matched_documents'] - 1} more): \"{k.get('snippet', '')[:200]}\"")
            x["corroborating_documents"] = [k["first_doc_id"]] + k.get("other_doc_ids", [])
    pending = []
    for c in agent_files("crosswalk"):
        ak = ids.key("crosswalk", c["_agent"])
        if c.get("_parse_error"):
            continue
        cw.append({"crosswalk_id": None, "entity_id": c.get("entity_id"),
                   "identifier_type": c.get("identifier_type"), "identifier_value": c.get("identifier_value"),
                   "evidence": c.get("evidence"), "source_doc_id": (re.search(r"DOC-[0-9a-f]{12}", str(c.get("evidence", ""))) or [None])[0],
                   "time_applicability": c.get("time_applicability", "unknown"), "confidence": c.get("confidence"),
                   "status": "agent_recorded_with_evidence", "recorded_by": c["_agent"], "notes": c.get("notes", "")})
        x = cw[-1]
        pending.append((ak, _ck(x["recorded_by"], x["entity_id"], x["identifier_type"], x["identifier_value"], x["evidence"]), x, "crosswalk_id"))
    ids.resolve("crosswalk", "CW2", pending, floor=len(cw))
    # coordinator crosswalk overrides (two concurring judgments recorded in the rationale); rows are kept, never deleted
    cwi = {x["crosswalk_id"]: x for x in cw}
    for ov in decisions.get("crosswalk_overrides") or []:
        for xid in ov.get("crosswalk_ids", []):
            x = cwi.get(xid)
            if x is None:
                report["warnings"].append(f"crosswalk override for unknown id {xid} ignored")
                continue
            x.setdefault("run2_original", {k: x.get(k) for k in ("identifier_type", "status")})
            if ov.get("action") == "withdraw":
                x["status"] = "withdrawn_after_review"
            for k, v in (ov.get("set") or {}).items():
                if k in ("identifier_type", "status", "notes"):
                    x[k] = v
            x["coordinator_override"] = {k: ov.get(k) for k in ("action", "correction_id", "rationale", "decided_at")}
    # corroboration: same (entity, type, value) seen in seed and agent record
    keyc = collections.Counter((x["entity_id"], str(x["identifier_type"]).split(":")[0], str(x["identifier_value"]).upper().replace(" ", "")) for x in cw)
    for x in cw:
        x["corroborating_records"] = keyc[(x["entity_id"], str(x["identifier_type"]).split(":")[0], str(x["identifier_value"]).upper().replace(" ", ""))] - 1

    # ---------------- missing references ----------------
    miss, pending = [], []
    for m in agent_files("missing_references"):
        ak = ids.key("missing_references", m["_agent"])
        if m.get("_parse_error"):
            continue
        miss.append({"missing_id": None, "referenced_by_doc_id": m.get("referenced_by_doc_id"),
                     "description": m.get("description"), "search_status": m.get("search_status"),
                     "detail": m.get("detail", ""), "project_id": m.get("project_id") or docs.get(m.get("referenced_by_doc_id"), {}).get("project_id"),
                     "recorded_by": m["_agent"]})
        x = miss[-1]
        pending.append((ak, _ck(x["recorded_by"], x["referenced_by_doc_id"], x["description"], x["detail"]), x, "missing_id"))
    ids.resolve("missing_references", "MR2", pending, floor=0)
    miss.sort(key=lambda x: x["missing_id"])
    ids.save()

    # ---------------- sources ----------------
    srcs = {s["source_id"]: dict(json.loads(json.dumps(s)), record_origin="run1") for s in srcs1}
    src_updates = collections.defaultdict(list)
    for s in agent_files("sources"):
        if s.get("_parse_error"):
            continue
        sid = s.get("source_id")
        a = s.pop("_agent")
        if sid in srcs and srcs[sid]["record_origin"] == "run1":
            src_updates[sid].append({"by": a, "at": s.get("recorded_at"), "observed_results_run2": s.get("observed_results"),
                                     "notes": s.get("notes"), "access_restrictions_run2": s.get("access_restrictions"),
                                     "recommended_acquisition_strategy_run2": s.get("recommended_acquisition_strategy")})
        else:
            base = srcs.get(sid, {})
            base.update({k: v for k, v in s.items() if v not in (None, "")})
            base["record_origin"] = "run2_new"
            srcs[sid] = base
    for sid, ups in src_updates.items():
        srcs[sid]["run2_updates"] = ups
    for s in srcs.values():
        ids = sorted(d["doc_id"] for d in docs.values() if d.get("source_id") == s["source_id"])
        s["collected_document_count_v2"] = len(ids)
        s["collected_document_ids_v2"] = ids
        s["run2_new_document_count"] = sum(1 for i in ids if docs[i]["record_origin"] != "run1")

    # ---------------- projects ----------------
    projs = {p["project_id"]: dict(json.loads(json.dumps(p)), record_origin="run1") for p in projs1}
    proj_updates = collections.defaultdict(list)
    for p in agent_files("projects"):
        if p.get("_parse_error"):
            continue
        pid = p.get("project_id")
        a = p.pop("_agent")
        if pid in projs and projs[pid]["record_origin"] == "run1":
            proj_updates[pid].append(dict(p, by=a))
        elif pid in projs:
            projs[pid].update({k: v for k, v in p.items() if v not in (None, "")})
        else:
            projs[pid] = dict(p, record_origin="run2_new")
    merges = decisions.get("merges", [])
    for pid, ups in proj_updates.items():
        projs[pid]["run2_updates"] = ups
    # coordinator project overrides (two concurring judgments recorded in the rationale); Run 1 value kept
    for pid, ov in (decisions.get("project_overrides") or {}).items():
        if pid not in projs:
            report["warnings"].append(f"project override for unknown project {pid} ignored")
            continue
        P = projs[pid]
        P.setdefault("run2_original_values", {})
        for k, v in ov.get("set", {}).items():
            top = k.split(".")[0]
            P["run2_original_values"].setdefault(top, json.loads(json.dumps(P.get(top))))
            if "." in k and isinstance(P.get(top), dict):
                P[top][k.split(".", 1)[1]] = v
            else:
                P[k] = v
        P.setdefault("run2_coordinator_overrides", []).append(ov)
    for pid, p in projs.items():
        ids = sorted(d["doc_id"] for d in docs.values() if d.get("project_id") == pid)
        p["document_ids_v2"] = ids
        p["document_count_v2"] = len(ids)
        p["run2_new_document_ids"] = [i for i in ids if docs[i]["record_origin"] != "run1"]
        p["identifiers_crosswalk_rows"] = sum(1 for x in cw if x["entity_id"] == pid)
        p["relationship_rows"] = sum(1 for r in rels if r.get("source_doc_id") in set(ids))
    # documents pointing at undefined projects
    undefined = sorted({d.get("project_id") for d in docs.values() if d.get("project_id") not in projs and d.get("project_id") not in ("unknown", None, "")})
    for u in undefined:
        if not re.fullmatch(r"PRJ-[A-Z0-9][A-Z0-9-]*", str(u)):
            report["warnings"].append(f"MALFORMED project_id not given a stub (fix at source): {str(u)[:120]}")
            continue
        projs[u] = {"project_id": u, "project_name": "unverified: project record not written by collecting agent",
                    "record_origin": "run2_stub", "document_ids_v2": sorted(d["doc_id"] for d in docs.values() if d.get("project_id") == u)}
        projs[u]["document_count_v2"] = len(projs[u]["document_ids_v2"])
        report["warnings"].append(f"stub project record created for {u}")

    attempts = [dict(a, recorded_by=a.pop("_agent")) for a in agent_files("attempts") if not a.get("_parse_error")]

    # ---------------- write ----------------
    os.makedirs(R, exist_ok=True)
    D = sorted(docs.values(), key=lambda d: (d["record_origin"] != "run1", d["doc_id"]))
    for d in D:
        d["register_version"] = VERSION
    json.dump(D, open(os.path.join(R, "document_register_v2.json"), "w"), indent=1, ensure_ascii=False)
    extra_doc_cols = ["record_origin", "collection_run", "document_date_iso", "register_version", "run2"]
    write_csv(os.path.join(R, "document_register_v2.csv"), D, run1_cols["document_register"] + extra_doc_cols)
    S = sorted(srcs.values(), key=lambda s: s["source_id"])
    json.dump(S, open(os.path.join(R, "source_register_v2.json"), "w"), indent=1, ensure_ascii=False)
    write_csv(os.path.join(R, "source_register_v2.csv"), S, run1_cols["source_register"] +
              ["record_origin", "collected_document_count_v2", "collected_document_ids_v2", "run2_new_document_count", "run2_updates"])
    P = sorted(projs.values(), key=lambda p: p["project_id"])
    json.dump(P, open(os.path.join(R, "project_cluster_register_v2.json"), "w"), indent=1, ensure_ascii=False)
    write_csv(os.path.join(R, "project_cluster_register_v2.csv"), P, run1_cols["project_cluster_register"] +
              ["record_origin", "document_count_v2", "document_ids_v2", "run2_new_document_ids", "identifiers_crosswalk_rows",
               "relationship_rows", "run2_updates"])
    ccols = ["correction_id", "doc_id", "field", "original_value", "proposed_value", "applied_value", "evidence", "confidence",
             "correction_class", "notes", "proposed_by", "proposed_at", "reviewer", "review_verdict", "decision_status", "decision_rationale"]
    json.dump(corr, open(os.path.join(R, "corrections_ledger.json"), "w"), indent=1, ensure_ascii=False)
    write_csv(os.path.join(R, "corrections_ledger.csv"), corr, ccols)
    json.dump(rels, open(os.path.join(R, "document_relationships.json"), "w"), indent=1, ensure_ascii=False)
    write_csv(os.path.join(R, "document_relationships.csv"), rels, ["rel_id", "source_doc_id", "relation", "target", "target_doc_id",
              "target_state", "status", "evidence", "recorded_by", "source_resolves", "notes"])
    json.dump(cw, open(os.path.join(R, "identifier_crosswalk.json"), "w"), indent=1, ensure_ascii=False)
    write_csv(os.path.join(R, "identifier_crosswalk.csv"), cw, ["crosswalk_id", "entity_id", "identifier_type", "identifier_value",
              "evidence", "source_doc_id", "time_applicability", "confidence", "status", "corroborating_records", "recorded_by", "notes"])
    json.dump(miss, open(os.path.join(R, "missing_references.json"), "w"), indent=1, ensure_ascii=False)
    write_csv(os.path.join(R, "missing_references.csv"), miss, ["missing_id", "referenced_by_doc_id", "project_id", "description",
              "search_status", "detail", "recorded_by"])
    json.dump(attempts, open(os.path.join(R, "discovery_attempts_run2.json"), "w"), indent=1, ensure_ascii=False)
    json.dump({"schema": "run2.storage_manifest.v1", "built_at": now, "entries": storage},
              open(os.path.join(R, "storage_manifest.json"), "w"), indent=1)
    json.dump({"version": VERSION, "built_at": now, "merges": merges,
               "policy": "No merges on name/developer/location/capacity alone. New Run 2 project ids are kept separate unless an evidence-backed merge decision exists.",
               "new_project_ids": sorted(p for p, v in projs.items() if v.get("record_origin") in ("run2_new", "run2_stub")),
               "run1_projects_with_run2_updates": sorted(proj_updates)},
              open(os.path.join(R, "merge_decisions.json"), "w"), indent=1)
    json.dump({"version": VERSION, "built_at": now,
               "new_documents": sorted(d for d in docs if docs[d]["record_origin"] != "run1"),
               "new_sources": sorted(s for s, v in srcs.items() if v.get("record_origin") == "run2_new"),
               "updated_sources": sorted(src_updates), "new_projects": sorted(p for p, v in projs.items() if v.get("record_origin") in ("run2_new", "run2_stub")),
               "updated_projects": sorted(proj_updates)}, open(os.path.join(R, "run2_additions.json"), "w"), indent=1)
    report.update({
        "documents_total": len(D), "documents_run1": sum(1 for d in D if d["record_origin"] == "run1"),
        "documents_run2_new": sum(1 for d in D if d["record_origin"] == "run2_new"),
        "documents_run2_distinct_version": sum(1 for d in D if d["record_origin"] == "run2_distinct_version"),
        "sources_total": len(S), "sources_new": sum(1 for s in S if s.get("record_origin") == "run2_new"),
        "projects_total": len(P), "projects_new": sum(1 for p in P if p.get("record_origin") in ("run2_new", "run2_stub")),
        "corrections_total": len(corr), "corrections_applied": applied,
        "corrections_by_status": dict(collections.Counter(c["decision_status"] for c in corr)),
        "relationships_total": len(rels), "relationships_by_status": dict(collections.Counter(r["status"] for r in rels)),
        "relationships_by_target_state": dict(collections.Counter(r["target_state"] for r in rels)),
        "crosswalk_total": len(cw), "crosswalk_by_status": dict(collections.Counter(x["status"] for x in cw)),
        "missing_references": len(miss), "attempts_run2": len(attempts), "review_rows": len(rev_rows),
        "persistence_status": dict(collections.Counter(s.get("persistence_status") for s in storage)),
    })
    json.dump(report, open(os.path.join(R, "consolidation_report.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in report.items() if k != "warnings"}, indent=0))
    print("warnings:", len(report["warnings"]))


if __name__ == "__main__":
    main()
