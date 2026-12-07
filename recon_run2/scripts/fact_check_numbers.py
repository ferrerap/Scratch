#!/usr/bin/env python3
"""Numeric fact-check of the Run 2 closeout reports against the structured registers.

Recomputes headline numbers directly from the registers (independently of build_closeout_reports.py) and checks that
the numbers printed in reports/completion_report_run2.md and reports/owner_decision_packet_run2.md agree. Catches stale
reports (generated before the last rebuild) and generator bugs. Writes reports/fact_check_numbers_run2.json.

Usage: python3 fact_check_numbers.py
"""
import collections
import hashlib
import json
import os
import re
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
R = os.path.join(ROOT, "registers")
REP = os.path.join(ROOT, "reports")


def load(p, default=None):
    try:
        return json.load(open(p))
    except (OSError, ValueError):
        return default


def truth():
    docs = load(os.path.join(R, "document_register_v2.json"), [])
    projs = load(os.path.join(R, "project_cluster_register_v2.json"), [])
    srcs = load(os.path.join(R, "source_register_v2.json"), [])
    rels = load(os.path.join(R, "document_relationships.json"), [])
    cw = load(os.path.join(R, "identifier_crosswalk.json"), [])
    miss = load(os.path.join(R, "missing_references.json"), [])
    led = load(os.path.join(R, "corrections_ledger.json"), [])
    val = load(os.path.join(REP, "validation_report_run2.json"), {})
    origin = collections.Counter(d.get("record_origin") for d in docs)
    sm = load(os.path.join(R, "storage_manifest.json"), {}).get("entries", [])
    pers = collections.Counter(e.get("persistence_status") for e in sm)  # storage manifest is the owner of persistence status
    durable = sum(v for k, v in pers.items() if str(k).startswith("drive_"))
    ls = collections.Counter(c.get("decision_status") for c in led)
    rs = collections.Counter(r.get("status") for r in rels)
    cs = collections.Counter(x.get("status") for x in cw)
    vs = collections.Counter(c.get("status") for c in val.get("checks", []))
    t = {
        "documents_total": len(docs), "documents_run1": origin.get("run1", 0), "documents_run2_new": origin.get("run2_new", 0),
        "documents_distinct_version": origin.get("run2_distinct_version", 0),
        "projects_total": len(projs), "projects_new": sum(1 for p in projs if p.get("record_origin") != "run1"),
        "sources_total": len(srcs), "sources_new": sum(1 for s in srcs if s.get("record_origin") != "run1"),
        "durable_on_drive": durable,
        "corrections_total": len(led), "applied": ls.get("applied", 0), "accepted_annotation": ls.get("accepted_annotation", 0),
        "rejected": ls.get("rejected", 0), "disputed": ls.get("disputed", 0), "proposed": ls.get("proposed", 0),
        "relationships_total": len(rels), "rel_confirmed": rs.get("confirmed", 0), "rel_inferred": rs.get("inferred", 0),
        "rel_run1_unverified": rs.get("run1_recorded_unverified", 0),
        "crosswalk_total": len(cw), "cw_agent": cs.get("agent_recorded_with_evidence", 0),
        "cw_seed_corroborated": cs.get("seed_text_corroborated", 0) + cs.get("seed_core_token_corroborated", 0),
        "cw_seed_unverified": cs.get("seed_unverified", 0), "missing_references": len(miss),
        "validation_pass": vs.get("PASS", 0), "validation_warn": vs.get("WARN", 0), "validation_fail": vs.get("FAIL", 0),
    }
    fr = []
    for p in sorted(os.listdir(os.path.join(ROOT, "shared", "final_review"))) if os.path.isdir(os.path.join(ROOT, "shared", "final_review")) else []:
        if p.endswith(".jsonl"):
            fr += [json.loads(l) for l in open(os.path.join(ROOT, "shared", "final_review", p)) if l.strip()]
    t["final_review_docs"] = sum(1 for r in fr if r.get("kind") == "doc")
    t["final_review_corr_total"] = sum(1 for r in fr if r.get("kind") == "correction")
    t["final_review_corr_correct"] = sum(1 for r in fr if r.get("kind") == "correction" and r.get("verdict") == "correct")
    return t


# (claim id, report, regex with named groups, {group: truth key})
CLAIMS = [
    ("C1", "completion", r"\*\*Corpus:\*\* (?P<n>\d+) document records = (?P<r1>\d+) Run 1 originals .*?\+ (?P<new>\d+) new Run 2 originals \+ (?P<dv>\d+) distinct",
     {"n": "documents_total", "r1": "documents_run1", "new": "documents_run2_new", "dv": "documents_distinct_version"}),
    ("C2", "completion", r"(?P<p>\d+) project clusters \((?P<pn>\d+) new\), (?P<s>\d+) sources \((?P<sn>\d+) new\)",
     {"p": "projects_total", "pn": "projects_new", "s": "sources_total", "sn": "sources_new"}),
    ("C3", "completion", r"\*\*Persistence:\*\* (?P<d>\d+)/(?P<n>\d+) records durable", {"d": "durable_on_drive", "n": "documents_total"}),
    ("C4", "completion", r"(?P<t>\d+) proposals in the ledger: (?P<a>\d+) applied .*?, (?P<aa>\d+) accepted as annotations .*?, (?P<rj>\d+) rejected, (?P<ds>\d+) disputed, (?P<pr>\d+) still proposed",
     {"t": "corrections_total", "a": "applied", "aa": "accepted_annotation", "rj": "rejected", "ds": "disputed", "pr": "proposed"}),
    ("C5", "completion", r"(?P<r>\d+) document relationships \((?P<c>\d+) confirmed, (?P<i>\d+) inferred, (?P<u>\d+) Run 1-derived unverified\)",
     {"r": "relationships_total", "c": "rel_confirmed", "i": "rel_inferred", "u": "rel_run1_unverified"}),
    ("C6", "completion", r"(?P<x>\d+) identifier crosswalk entries \((?P<ag>\d+) agent-recorded with evidence, (?P<mc>\d+) Run 1-derived seeds machine-corroborated in text, (?P<su>\d+) unverified seeds\); (?P<m>\d+) referenced-but-missing",
     {"x": "crosswalk_total", "ag": "cw_agent", "mc": "cw_seed_corroborated", "su": "cw_seed_unverified", "m": "missing_references"}),
    ("C7", "completion", r"\*\*Validation:\*\* PASS (?P<p>\d+)(?:, WARN (?P<w>\d+))?(?:, FAIL (?P<f>\d+))?", {"p": "validation_pass", "w": "validation_warn", "f": "validation_fail"}),
    ("C8", "completion", r"(?P<d>\d+) documents in declared final-review samples.*?judged correct: (?P<c>\d+)/(?P<t>\d+)",
     {"d": "final_review_docs", "c": "final_review_corr_correct", "t": "final_review_corr_total"}),
    ("P1", "packet", r"Records: 631 Run 1 → (?P<n>\d+) \((?P<new>\d+) new originals, (?P<dv>\d+) distinct version\)\. Projects 57 → (?P<p>\d+); sources 74 → (?P<s>\d+)",
     {"n": "documents_total", "new": "documents_run2_new", "dv": "documents_distinct_version", "p": "projects_total", "s": "sources_total"}),
    ("P2", "packet", r"Now (?P<d>\d+)/(?P<n>\d+) records are durable", {"d": "durable_on_drive", "n": "documents_total"}),
    ("P3", "packet", r"(?P<a>\d+) field corrections applied.*?(?P<pr>\d+) remain proposed and (?P<ds>\d+) disputed", {"a": "applied", "pr": "proposed", "ds": "disputed"}),
    ("P4", "packet", r"identifier crosswalk \((?P<x>\d+)\), document relationships \((?P<r>\d+)\)", {"x": "crosswalk_total", "r": "relationships_total"}),
]


def main():
    t = truth()
    texts = {"completion": os.path.join(REP, "completion_report_run2.md"), "packet": os.path.join(REP, "owner_decision_packet_run2.md")}
    body = {k: (open(p).read() if os.path.exists(p) else "") for k, p in texts.items()}
    claims = []
    for cid, rep, rx, keys in CLAIMS:
        m = re.search(rx, body[rep], flags=re.S)
        if not m:
            claims.append({"id": cid, "report": rep, "verdict": "not_found_in_report", "pattern": rx})
            continue
        diffs = {}
        for g, k in keys.items():
            got = m.group(g)
            exp = t[k]
            if got is None:
                if exp:
                    diffs[g] = {"report": None, "registers": exp, "key": k}
                continue
            if int(got) != exp:
                diffs[g] = {"report": int(got), "registers": exp, "key": k}
        claims.append({"id": cid, "report": rep, "claim": m.group(0)[:300], "verdict": "supported" if not diffs else "mismatch", "differences": diffs})
    summ = collections.Counter(c["verdict"] for c in claims)
    out = {"checker": "scripts/fact_check_numbers.py (independent recomputation from registers)",
           "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "report_sha256": {k: hashlib.sha256(v.encode()).hexdigest() for k, v in body.items()},
           "registers_truth": t, "claims": claims,
           "summary": {"claims_checked": len(claims), **dict(summ)}}
    json.dump(out, open(os.path.join(REP, "fact_check_numbers_run2.json"), "w"), indent=1)
    print(json.dumps(out["summary"]))
    for c in claims:
        if c["verdict"] != "supported":
            print(c["id"], c["verdict"], json.dumps(c.get("differences") or c.get("pattern"))[:300])


if __name__ == "__main__":
    main()
