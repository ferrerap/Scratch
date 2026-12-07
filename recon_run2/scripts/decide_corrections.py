#!/usr/bin/env python3
"""Coordinator decision builder for Run 2 corrections -> registers/coordinator_decisions.json

Decision rule (assignment: corrections need two independent concurring judgments with cited evidence):
  A  Run 1 verifier flag + Run 2 adjudicator (R2V1) accepting that flag at HIGH confidence with evidence -> concur.
  B  Proposer + fresh-context reviewer verdict 'concur' (shared/correction_reviews/*.jsonl) -> concur;
     reviewer 'reject' -> rejected; reviewer 'uncertain' -> disputed.
  otherwise -> proposed (kept in the ledger, Run 1 value retained).

Concurring corrections are APPLIED to the v2 field only when the proposal is a structurally valid replacement value:
  * scalar string field and the proposal is a value (not an editing instruction such as 'append: ...', 'add ...',
    'unchanged; ...', 'deduplicate ...'),
  * list field and the proposal parses as a list literal,
  * dotted sub-field of a dict field (location.county) with a string value.
Other concurring corrections are recorded as 'accepted_annotation' (accepted, attached to the record, field not
rewritten) so no free-text instruction is ever written into a typed field. project_id proposals of the form
'not_applicable: multi_project_dataset ...' become the companion field project_association='multi_project_dataset'.

Usage: python3 decide_corrections.py [--review-file shared/correction_reviews/ (dir of *.jsonl) or a file]
"""
import argparse
import ast
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "registers", "coordinator_decisions.json")
INSTR = re.compile(r"^\s*(append|add|unchanged|deduplicate|remove|keep|replace with|retain|split|merge|note|change)\b", re.I)
ACCEPT = re.compile(r"\((issue_accepted|issue_partially_accepted)\)")


def jl(p):
    out = []
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return out


def corrections():
    """Replicates consolidate_r2.agent_files('corrections') ordering and CORR id assignment."""
    rows, per = [], {}
    for p in sorted(glob.glob(os.path.join(ROOT, "shared", "agents", "*", "corrections.jsonl"))):
        agent = os.path.basename(os.path.dirname(p))
        if agent.startswith("SMOKE"):
            continue
        for r in jl(p):
            per[agent] = per.get(agent, 0) + 1
            r["_agent"] = agent
            r["correction_id"] = "CORR-" + re.sub(r"[^A-Za-z0-9]", "", agent) + f"-{per[agent]:04d}"
            rows.append(r)
    return rows


def run1_docs():
    d = json.load(open(os.path.join(ROOT, "baseline_run1", "registers", "document_register.json")))
    d = d["documents"] if isinstance(d, dict) else d
    return {x["doc_id"]: x for x in d}


def run2_docs():
    """Run 2 records in their pre-correction (collector) state: the v2 record with run2.original_values restored.

    Restoring the originals keeps decisions idempotent across rebuilds (a correction applied in the previous build
    is evaluated against the collector's value again, not against its own output)."""
    p = os.path.join(ROOT, "registers", "document_register_v2.json")
    if not os.path.exists(p):
        return {}
    out = {}
    for x in json.load(open(p)):
        if x.get("record_origin") == "run1":
            continue
        rec = json.loads(json.dumps(x))
        for k, v in (rec.get("run2", {}).get("original_values") or {}).items():
            rec[k] = v
        out[rec["doc_id"]] = rec
    return out


VOCAB_FIELDS = ("document_type", "development_stage")
VOCAB = {}
PROJECT_IDS = set()


ADD = re.compile(r"^\s*add:?\s*(.+?)\s*$", re.I | re.S)


REL_ORIG = re.compile(r"^\s*(DOC-[0-9a-f]{12})\s+(\S+)\s+(.+?)(?:\s+\[(\w+)\])?\s*$")
REL_SET = re.compile(r"^(relation|status)\s*=\s*([A-Za-z_]+)$")


def relationship_override(c, cid, why):
    """Concurring proposal on field 'relationship' -> automatic relationship override, or None if not parseable.
    original_value '<source_doc_id> <relation> <target> [<status>]'; proposed_value 'withdraw' | 'status=inferred' |
    'relation=<rel>' | 'relation=<rel>; status=inferred'."""
    m = REL_ORIG.match(str(c.get("original_value") or ""))
    pv = str(c.get("proposed_value") or "").strip()
    if not m:
        return None
    match = {"source_doc_id": m.group(1), "relation": m.group(2), "target": m.group(3).strip()}
    if pv.lower() == "withdraw":
        return {"_auto": True, "match": match, "action": "withdraw", "correction_id": cid,
                "rationale": f"{cid}: {why}"[:600], "decided_by": "coordinator"}
    sets = {}
    for part in pv.split(";"):
        mm = REL_SET.match(part.strip())
        if not mm:
            return None
        sets[mm.group(1)] = mm.group(2)
    if sets.get("status") not in (None, "inferred", "confirmed"):
        return None
    return {"_auto": True, "match": match, "action": "set", "set": sets, "correction_id": cid,
            "rationale": f"{cid}: {why}"[:600], "decided_by": "coordinator"} if sets else None


def structured_op(c, doc):
    """Narrow, structurally safe operations for concurring proposals phrased as additions (value, how) or (None, None)."""
    field, pv = c.get("field") or "", c.get("proposed_value")
    if not isinstance(pv, str) or doc is None:
        return None, None
    cur = doc.get(field.split(".")[0])
    m = ADD.match(pv)
    if field == "uncertainties" and isinstance(cur, list) and m:
        txt = m.group(1).strip().strip("'\"")
        return (cur + [txt], "appended to uncertainties list") if txt and txt not in cur else (None, None)
    if field == "location" and isinstance(cur, dict):
        for parse in (json.loads, ast.literal_eval):
            try:
                v = parse(pv)
            except (ValueError, SyntaxError):
                continue
            if isinstance(v, dict) and v and set(v) <= {"state", "county", "other"} and all(isinstance(x, str) for x in v.values()):
                return dict(cur, **v), "structured location dict merged"
        if m:
            add = m.group(1).strip().strip("'\"")
            other = str(cur.get("other") or "")
            new_other = add if other in ("", "unknown") else other + "; " + add
            return dict(cur, other=new_other), "appended to location.other"
    return None, None


def applicability(c, doc):
    """Return (applied_value or None, reason)."""
    field, pv = c.get("field") or "", c.get("proposed_value")
    sv, how = structured_op(c, doc)
    if sv is not None:
        return sv, how
    if doc is None:
        return None, "target document not found in Run 1 or Run 2 records"
    if not isinstance(pv, str) or not pv.strip():
        return None, "empty or non-string proposal"
    if INSTR.match(pv):
        return None, "proposal is an editing instruction, not a replacement value"
    top = field.split(".")[0]
    if top in ("relationship", "relationships"):
        return None, "relationship corrections act on the relationship register, not a document field"
    if top not in doc:
        return None, f"field '{top}' is not part of the document record schema"
    cur = doc.get(top)
    if "." in field:
        if field == "location.state" and not re.fullmatch(r"[A-Z]{2}", pv.strip()):
            return None, "state must be a two-letter code"
        return (pv, "sub-field replacement") if isinstance(cur, dict) else (None, "parent field not a dict")
    if isinstance(cur, list):
        try:
            v = ast.literal_eval(pv)
            if isinstance(v, list) and all(isinstance(x, str) for x in v):
                return v, "list literal parsed"
        except (ValueError, SyntaxError):
            pass
        return None, "list field but proposal is not a list literal"
    if isinstance(cur, dict):
        return None, "dict field replaced by free text"
    if top == "project_id":
        if pv.lower().startswith("not_applicable"):
            return None, "association status (companion field), project_id unchanged"
        m = re.match(r"\s*(PRJ-[A-Z0-9][A-Z0-9-]*)", pv)
        if not m:
            return None, "project_id proposal is not a project id"
        pid = m.group(1)
        if PROJECT_IDS and pid not in PROJECT_IDS:
            return None, f"project id {pid} not in the project register"
        if pid == cur:
            return None, "project id unchanged; qualifier recorded in ledger only"
        return pid, ("project id applied; qualifier kept in ledger only: " + pv[m.end():].strip()[:200]) if pv[m.end():].strip() else "project id replacement"
    if top in VOCAB_FIELDS:
        vocab = VOCAB.get(top) or set()
        if pv in vocab:
            return pv, "controlled-vocabulary replacement"
        head = re.split(r"\s*[(;:]", pv, maxsplit=1)[0].strip()
        if head in vocab:
            return head, f"controlled-vocabulary head term applied; qualifier kept in ledger only: {pv[len(head):].strip()[:200]}"
        return None, "value outside the Run 1 controlled vocabulary for this field"
    return pv, "scalar replacement"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--review-file", default=os.path.join(ROOT, "shared", "correction_reviews"))
    a = ap.parse_args()
    prev = json.load(open(OUT)) if os.path.exists(OUT) else {}
    rf = sorted(glob.glob(os.path.join(a.review_file, "*.jsonl"))) if os.path.isdir(a.review_file) else [a.review_file]
    reviews = {r["correction_id"]: r for p in rf for r in jl(p) if r.get("correction_id")}
    docs = run1_docs()
    for f in VOCAB_FIELDS:
        VOCAB[f] = {x.get(f) for x in docs.values() if x.get(f)}
    docs.update(run2_docs())  # vocabulary stays Run 1-only; Run 2 records become correctable with two judgments
    pr = json.load(open(os.path.join(ROOT, "baseline_run1", "registers", "project_cluster_register.json")))
    PROJECT_IDS.update(x["project_id"] for x in (pr["projects"] if isinstance(pr, dict) else pr))
    for p_ in glob.glob(os.path.join(ROOT, "shared", "agents", "*", "projects.jsonl")):
        PROJECT_IDS.update(r.get("project_id") for r in jl(p_) if r.get("project_id"))
    out = {"rule": __doc__.split("\n\n")[1], "corrections": {}, "merges": prev.get("merges", []),
           "doc_overrides": {k: v for k, v in (prev.get("doc_overrides") or {}).items() if not v.get("_auto")},
           "project_overrides": prev.get("project_overrides", {}), "deferred_to_owner": prev.get("deferred_to_owner", []),
           "relationship_overrides": [x for x in prev.get("relationship_overrides", []) if not x.get("_auto")],
           "type_normalizations": prev.get("type_normalizations", {}),
           "crosswalk_overrides": prev.get("crosswalk_overrides", []),
           "correction_supersessions": prev.get("correction_supersessions", {})}
    stats = {}
    for c in corrections():
        cid, doc = c["correction_id"], docs.get(c.get("doc_id"))
        rv = reviews.get(cid)
        concur, reviewer, verdict, why = False, "", "", ""
        if c["_agent"] == "R2V1" and ACCEPT.search(c.get("notes", "")) and c.get("confidence") == "high" and c.get("evidence"):
            concur, reviewer, verdict = True, "Run 1 verifier (flag) + R2V1 (adjudication)", "concur"
            why = "Rule A: Run 1 verification flag accepted by Run 2 adjudicator at high confidence with cited evidence"
        elif rv:
            reviewer, verdict = rv.get("reviewer", "fresh-context reviewer"), rv.get("verdict", "")
            if verdict == "concur":
                concur, why = True, "Rule B: fresh-context reviewer concurs: " + (rv.get("evidence") or "")[:400]
            elif verdict == "reject":
                dec = {"decision": "rejected", "reviewer": reviewer, "review_verdict": verdict,
                       "rationale": "Rule B: reviewer rejects: " + (rv.get("evidence") or rv.get("rationale") or "")[:400]
                       + (f" | reviewer suggested_value (single judgment, not applied): {str(rv.get('suggested_value'))[:300]}"
                          if rv.get("suggested_value") else "")}
                out["corrections"][cid] = dec
                stats["rejected"] = stats.get("rejected", 0) + 1
                continue
            else:
                out["corrections"][cid] = {"decision": "disputed", "reviewer": reviewer, "review_verdict": verdict or "uncertain",
                                           "rationale": "Rule B: reviewer uncertain: " + (rv.get("evidence") or rv.get("rationale") or "")[:400]}
                stats["disputed"] = stats.get("disputed", 0) + 1
                continue
        if not concur:
            out["corrections"][cid] = {"decision": "proposed", "reviewer": "", "review_verdict": "",
                                       "rationale": "single judgment; not independently confirmed in Run 2"}
            stats["proposed"] = stats.get("proposed", 0) + 1
            continue
        sup = (prev.get("correction_supersessions") or {}).get(cid)
        if sup:  # coordinator: same finding concurred twice; only the more specific correction is written into the field
            out["corrections"][cid] = {"decision": "accepted_annotation", "reviewer": reviewer, "review_verdict": verdict,
                                       "rationale": why + f" | not written into field: superseded by {sup.get('by')} ({sup.get('why')})"}
            stats["accepted_annotation"] = stats.get("accepted_annotation", 0) + 1
            continue
        val, how = applicability(c, doc)
        if val is not None:
            out["corrections"][cid] = {"decision": "applied", "reviewer": reviewer, "review_verdict": verdict,
                                       "rationale": why + f" | {how}", "applied_value": val}
            stats["applied"] = stats.get("applied", 0) + 1
        else:
            out["corrections"][cid] = {"decision": "accepted_annotation", "reviewer": reviewer, "review_verdict": verdict,
                                       "rationale": why + f" | not written into field: {how}"}
            stats["accepted_annotation"] = stats.get("accepted_annotation", 0) + 1
            pv = c.get("proposed_value") or ""
            assoc = None
            if c.get("field") == "project_id" and isinstance(pv, str) and doc:
                if pv.lower().startswith("not_applicable"):
                    assoc = "multi_project_dataset"
                elif pv.startswith(str(doc.get("project_id"))) and re.search(r"multi_project", pv):
                    assoc = "multi_project_filing_context"
                elif pv.startswith(str(doc.get("project_id"))) and re.search(r"association weak|weak", pv, re.I):
                    assoc = "weak_filing_context_only"
            if c.get("field") == "relationship":
                ro = relationship_override(c, cid, why)
                if ro:
                    out["relationship_overrides"].append(ro)
                    out["corrections"][cid]["rationale"] += " | applied as an automatic relationship override"
            if assoc and c["doc_id"] not in out["doc_overrides"]:
                out["doc_overrides"][c["doc_id"]] = {"_auto": True, "set": {"project_association": assoc},
                                                     "rationale": f"{cid}: {why}", "decided_by": "coordinator"}
    out["stats"] = stats
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"corrections": len(out["corrections"]), **stats, "reviews_loaded": len(reviews)}))


if __name__ == "__main__":
    main()
