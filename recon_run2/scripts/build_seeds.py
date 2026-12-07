#!/usr/bin/env python3
"""Deterministically extract UNVERIFIED crosswalk and relationship seeds from the Run 1 registers.

Outputs (JSONL, one record per line):
  registers/crosswalk_seed.jsonl      identifiers found in project `identifiers{}` and document `docket_or_filing_ids[]`
  registers/relationships_seed.jsonl  document relationships found in document `relationships[]`

Every seed carries provenance = the Run 1 register field it came from, confidence = "unverified_seed" and is NOT
evidence by itself (the Run 1 fields are agent-assessed). Identifier types are classified by transparent regex rules
(see classify()); anything unmatched is typed "other". Seeds are inputs to verification, not conclusions.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "baseline_run1", "registers")

RULES = [
    ("ferc_docket", r"\b(?:ER|EL|QF|EC|EG|ES|OA|RM|AD)\d{2}-\d{1,5}(?:-\d{3})?\b"),
    ("blm_serial", r"\b(?:CACA|NVN|AZA|UTU|NMNM|IDI|ORE?|WYW|COC|MTM)[-\s]?0?\d{4,6}\b"),
    ("nepa_id", r"\bDOI-BLM-[A-Z]{2}-[A-Z0-9]+-\d{4}-\d{4}-[A-Z]{2,3}\b|\bDOE/EA-\d{3,5}\b|\bDOE/EIS-\d{3,5}\b"),
    ("federal_register", r"\bFR\s+(?:Doc\.\s*)?(?:E\d-\d+|\d{4}-\d{4,6})\b"),
    ("pjm_queue_id", r"\b(?:[A-Z]{1,2}\d-\d{3}|AF1-\d{3}|AG1-\d{3}|AD1-\d{3})\b"),
    ("caiso_queue_id", r"\bCAISO\s+Q\d{2,4}\b|\bQ\d{3,4}\b"),
    ("miso_queue_id", r"\bJ\d{3,4}\b"),
    ("nyiso_queue_id", r"\bNYISO\b.*?\b\d{3,4}\b"),
    ("spp_queue_id", r"\bGEN-\d{4}-\d{3}\b"),
    ("ny_case", r"\bCase\s+\d{2}-[A-Z]-\d{4}\b|\bMatter\s+(?:No\.\s*)?\d{2}-\d{5}\b"),
    ("cec_docket", r"\b\d{2}-AFC-\d{1,2}[A-Z]?\b|\b\d{2}-OPT-\d{2}\b"),
    ("state_case_generic", r"\b(?:PUR|U|EL|E|PUE|IPC-E|Docket(?: No\.)?)[- ]?\d{2,4}[-/]\d{2,6}(?:-\d+)?\b"),
    ("sch_ceqa", r"\bSCH\s*(?:No\.\s*)?\d{10}\b"),
    ("service_agreement", r"\bS(?:ervice\s+)?A(?:greement)?\.?\s*(?:No\.\s*)?\d{3,5}\b"),
    ("eia_plant_id", r"\bEIA\b[^,;]*?\b\d{4,6}\b"),
]


def refine_type(entity, t, val, raw):
    """Context fixes for generic patterns (Run 2 review findings CORR-R2V34-0003/-0005): a bare 'Q<nnn>' is a NYISO
    queue position when the project is in New York or the text names NYISO; 'NYISO SA <n>' is a service agreement,
    not a queue position. Only the type changes, so seed ids and values stay the same."""
    if t == "caiso_queue_id" and not re.search(r"\bCAISO\b", raw, re.I) and (
            str(entity).startswith("PRJ-NY-") or re.search(r"\bNYISO\b", raw, re.I)):
        return "nyiso_queue_id"
    if t == "nyiso_queue_id" and re.search(r"\bS(?:ervice\s+)?A(?:greement)?\.?\s*(?:No\.\s*)?\d{3,5}\b", val, re.I):
        return "service_agreement"
    return t


def classify(s):
    hits = []
    for t, rx in RULES:
        for m in re.finditer(rx, s, flags=re.I):
            hits.append((t, m.group(0).strip()))
    return hits


def main():
    projs = json.load(open(os.path.join(B, "project_cluster_register.json")))
    docs = json.load(open(os.path.join(B, "document_register.json")))
    cw = []
    seen = set()

    def add(entity, t, val, prov, raw, doc=None):
        t = refine_type(entity, t, val, raw)
        key = (entity, t, val.upper())
        if key in seen:
            return
        seen.add(key)
        cw.append({"seed_id": f"CWS-{len(cw) + 1:05d}", "entity_id": entity, "identifier_type": t,
                   "identifier_value": val, "provenance": prov, "raw_text": raw[:300],
                   "source_doc_id": doc, "confidence": "unverified_seed",
                   "evidence": "Run 1 register field (agent-assessed); not verified against document text"})

    for p in projs:
        ids = p.get("identifiers") or {}
        for k, v in ids.items():
            vals = v if isinstance(v, list) else [v]
            for raw in vals:
                if not isinstance(raw, str) or raw.strip().lower() in ("unknown", "", "none"):
                    continue
                hits = classify(raw)
                if not hits:
                    add(p["project_id"], f"other:{k}", raw.strip(), f"project_cluster_register.identifiers.{k}", raw)
                for t, val in hits:
                    add(p["project_id"], t, val, f"project_cluster_register.identifiers.{k}", raw)
        for a in p.get("aliases") or []:
            if isinstance(a, str) and a.strip():
                add(p["project_id"], "alias", a.strip(), "project_cluster_register.aliases", a)
    for d in docs:
        pid = d.get("project_id") or "unknown"
        for raw in d.get("docket_or_filing_ids") or []:
            if not isinstance(raw, str):
                continue
            hits = classify(raw)
            if not hits:
                add(pid, "other:docket_or_filing_id", raw.strip(), "document_register.docket_or_filing_ids", raw, d["doc_id"])
            for t, val in hits:
                add(pid, t, val, "document_register.docket_or_filing_ids", raw, d["doc_id"])
    rel = []
    ids = {d["doc_id"] for d in docs}
    for d in docs:
        for r in d.get("relationships") or []:
            if not isinstance(r, dict):
                continue
            tgt = str(r.get("target", ""))
            m = re.match(r"^(DOC-[0-9a-f]{12})", tgt)
            rel.append({"seed_id": f"RLS-{len(rel) + 1:05d}", "source_doc_id": d["doc_id"],
                        "relation": r.get("relation"), "target": tgt,
                        "target_doc_id": m.group(1) if m else None,
                        "target_resolves": bool(m and m.group(1) in ids),
                        "target_state": ("collected_run1" if (m and m.group(1) in ids) else
                                         ("unresolved_doc_id" if m else "free_text_reference")),
                        "evidence_as_recorded": str(r.get("evidence", ""))[:400],
                        "status": "unverified_seed", "provenance": "document_register.relationships"})
    os.makedirs(os.path.join(ROOT, "registers"), exist_ok=True)
    with open(os.path.join(ROOT, "registers", "crosswalk_seed.jsonl"), "w") as f:
        for r in cw:
            f.write(json.dumps(r) + "\n")
    with open(os.path.join(ROOT, "registers", "relationships_seed.jsonl"), "w") as f:
        for r in rel:
            f.write(json.dumps(r) + "\n")
    from collections import Counter
    print(json.dumps({"crosswalk_seeds": len(cw), "by_type": Counter(r["identifier_type"].split(":")[0] for r in cw),
                      "relationship_seeds": len(rel),
                      "by_target_state": Counter(r["target_state"] for r in rel)}, default=str))


if __name__ == "__main__":
    main()
