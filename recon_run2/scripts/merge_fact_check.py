#!/usr/bin/env python3
"""Merge the Run 2 fact-check results into reports/fact_check_run2.json (read by build_closeout_reports.py).

Inputs: shared/fact_check/FC-*.json (agent fact-checks of narrative and document claims, schema
{"checker","checked_at","scope","claims":[{"id","claim","location","evidence","verdict","correction"}],"summary":{...}})
and reports/fact_check_numbers_run2.json (scripts/fact_check_numbers.py, independent numeric recomputation).
Applied corrections are recorded by the coordinator in reports/fact_check_actions.json ({claim id: action text}).

Usage: python3 merge_fact_check.py
"""
import collections
import glob
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REP = os.path.join(ROOT, "reports")


def load(p, default=None):
    try:
        return json.load(open(p))
    except (OSError, ValueError):
        return default


def main():
    parts, claims = [], []
    actions = load(os.path.join(REP, "fact_check_actions.json"), {}) or {}
    for p in sorted(glob.glob(os.path.join(ROOT, "shared", "fact_check", "FC-*.json"))):
        fc = load(p, {}) or {}
        who = fc.get("checker") or os.path.basename(p)[:-5]
        parts.append({"checker": who, "checked_at": fc.get("checked_at"), "scope": fc.get("scope"), "summary": fc.get("summary")})
        for c in fc.get("claims", []):
            cid = f"{who}:{c.get('id')}"
            claims.append({"id": cid, "verdict": c.get("verdict"), "claim": c.get("claim"), "location": c.get("location"),
                           "evidence": c.get("evidence"), "correction": c.get("correction"), "action": actions.get(cid, "")})
    num = load(os.path.join(REP, "fact_check_numbers_run2.json"), {}) or {}
    if num:
        parts.append({"checker": num.get("checker"), "checked_at": num.get("checked_at"), "scope": "headline numbers in sections 1 and (a)",
                      "summary": num.get("summary")})
        for c in num.get("claims", []):
            cid = f"NUM:{c['id']}"
            claims.append({"id": cid, "verdict": c["verdict"], "claim": c.get("claim"), "location": c.get("report"),
                           "evidence": "registers (independent recomputation)", "correction": json.dumps(c.get("differences")) if c.get("differences") else "",
                           "action": actions.get(cid, "")})
    v = collections.Counter(c["verdict"] for c in claims)
    open_issues = [c["id"] for c in claims if c["verdict"] not in ("supported", "not_checkable") and not c["action"]]
    out = {"merged_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "parts": parts, "claims": claims,
           "summary": {"claims_checked": len(claims), "by_verdict": dict(v),
                       "non_supported_with_action": sum(1 for c in claims if c["verdict"] not in ("supported", "not_checkable") and c["action"]),
                       "non_supported_open": len(open_issues), "open_ids": open_issues[:40]}}
    json.dump(out, open(os.path.join(REP, "fact_check_run2.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out["summary"]))


if __name__ == "__main__":
    main()
