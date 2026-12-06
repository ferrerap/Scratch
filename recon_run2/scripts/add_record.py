#!/usr/bin/env python3
"""Append a source / project / attempt / doc-annotation record to the agent's
working registers, and mirror a short line into the shared discovery register.

  python3 add_record.py --agent A --kind source  --json '{...}'   (or --json @file.json)
  python3 add_record.py --agent A --kind project --json '{...}'
  python3 add_record.py --agent A --kind attempt --json '{"source_id":"SRC-..","url":"..","outcome":"blocked","detail":".."}'
  python3 add_record.py --agent A --kind doc_patch --json '{"doc_id":"DOC-..","set":{"relationships":[...]}}'
  Run 2 kinds (see AGENT_PROTOCOL_RUN2.md for field definitions):
  python3 add_record.py --agent X --kind relationship --json '{"source_doc_id":"DOC-..","relation":"amends","target":"DOC-.. or MISSING:<desc>","status":"confirmed|inferred","evidence":"p.3: ..."}'
  python3 add_record.py --agent X --kind crosswalk --json '{"entity_id":"PRJ-..","identifier_type":"ferc_docket","identifier_value":"ER21-123","evidence":"DOC-.. p.1 ...","confidence":"high|medium|low","time_applicability":"2021-"}'
  python3 add_record.py --agent X --kind missing_reference --json '{"referenced_by_doc_id":"DOC-..","description":"Exhibit B LGIA","search_status":"not_found|inaccessible|non_existent|collected:DOC-..","detail":".."}'
  python3 add_record.py --agent X --kind correction --json '{"doc_id":"DOC-..","field":"document_date","original_value":"..","proposed_value":"..","evidence":"p.2 ...","confidence":"high"}'
  python3 add_record.py --check "hecate"      # search shared register + all agent registers

Sources and projects may be recorded more than once (later records update earlier
ones with the same id during consolidation). IDs: SRC-<SLUG>, PRJ-<ST>-<SLUG>.
"""
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_common import AGENTS_DIR, DISCOVERY_REGISTER, append_jsonl, read_jsonl, utcnow  # noqa

REQUIRED = {
    "source": ["source_id", "name", "url", "organization"],
    "project": ["project_id", "project_name"],
    "attempt": ["url", "outcome"],
    "doc_patch": ["doc_id", "set"],
    # Run 2 additions
    "relationship": ["source_doc_id", "relation", "target", "status", "evidence"],
    "crosswalk": ["entity_id", "identifier_type", "identifier_value", "evidence", "confidence"],
    "missing_reference": ["referenced_by_doc_id", "description", "search_status"],
    "correction": ["doc_id", "field", "original_value", "proposed_value", "evidence", "confidence"],
}
ID_PATTERNS = {"source_id": r"^SRC-[A-Z0-9][A-Z0-9-]+$", "project_id": r"^PRJ-[A-Z0-9][A-Z0-9-]+$"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agent")
    ap.add_argument("--kind", choices=list(REQUIRED))
    ap.add_argument("--json")
    ap.add_argument("--check")
    a = ap.parse_args()

    if a.check:
        pat = re.compile(re.escape(a.check), re.I)
        files = [DISCOVERY_REGISTER] + sorted(glob.glob(os.path.join(AGENTS_DIR, "*", "*.jsonl")))
        hits = 0
        for fp in files:
            if not os.path.exists(fp):
                continue
            with open(fp, encoding="utf-8") as f:
                for line in f:
                    if pat.search(line):
                        hits += 1
                        print(os.path.relpath(fp, os.path.dirname(AGENTS_DIR)) + ": " + line.strip()[:400])
        if not hits:
            print("no matches")
        return

    if not (a.agent and a.kind and a.json):
        ap.error("--agent, --kind and --json are required unless --check is used")
    data = json.load(open(a.json[1:], encoding="utf-8")) if a.json.startswith("@") else json.loads(a.json)
    missing = [k for k in REQUIRED[a.kind] if k not in data or data[k] in (None, "")]
    if missing:
        sys.exit(f"missing required fields for {a.kind}: {missing}")
    for k, p in ID_PATTERNS.items():
        if k in data and a.kind in ("source", "project") and not re.match(p, data[k]):
            sys.exit(f"{k} '{data[k]}' does not match {p}")
    data.setdefault("recorded_by_agent", a.agent)
    data.setdefault("recorded_at", utcnow())
    out = os.path.join(AGENTS_DIR, a.agent, {"source": "sources.jsonl", "project": "projects.jsonl",
                                             "attempt": "attempts.jsonl",
                                             "doc_patch": "doc_patches.jsonl",
                                             "relationship": "relationships.jsonl",
                                             "crosswalk": "crosswalk.jsonl",
                                             "missing_reference": "missing_references.jsonl",
                                             "correction": "corrections.jsonl"}[a.kind])
    append_jsonl(out, data)
    if a.kind in ("source", "project", "attempt"):
        summary = {
            "ts": data["recorded_at"], "agent": a.agent, "kind": a.kind,
            "id": data.get("source_id") or data.get("project_id") or "",
            "name": data.get("name") or data.get("project_name") or "",
            "url": data.get("url", ""),
            "status": data.get("investigation_status") or data.get("outcome") or "",
            "summary": (data.get("observed_results") or data.get("detail") or
                        data.get("dataroom_suitability") or "")[:300] if isinstance(
                            data.get("observed_results") or data.get("detail") or
                            data.get("dataroom_suitability") or "", str) else "",
        }
        append_jsonl(DISCOVERY_REGISTER, summary)
    print(json.dumps({"ok": True, "kind": a.kind, "file": os.path.relpath(out)}))


if __name__ == "__main__":
    main()
