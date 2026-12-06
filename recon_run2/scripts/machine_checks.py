#!/usr/bin/env python3
"""Deterministic machine checks over document records (Run 1 baseline and/or Run 2 consolidated register).

These are MACHINE-CHECKED results, not independent factual review. Each finding is a ledger row:
  {check_id, doc_id, field, check, result: pass|flag|normalization_proposal|info, observed, proposed, rule}
Checks:
  C01 required fields present and non-empty
  C02 document_date parses as ISO (YYYY, YYYY-MM, YYYY-MM-DD); otherwise propose a deterministic ISO normalization
      when the value contains exactly one unambiguous date; else flag
  C03 location.state is a valid USPS code (or a documented multi-state value)
  C04 source_id resolves in the source register; project_id resolves in the project register (or is 'unknown')
  C05 relationship targets: DOC ids resolve to a register record; free-text targets flagged as uncollected references
  C06 file_format consistent with mime_type
  C07 project_scale: extract capacity mentions (MW/MWac/MWdc/kW/MWh) as machine-derived facts (info rows)
  C08 text layer: page_count present for PDFs; scanned/sparse probe surfaced as an extraction characteristic (info)
  C09 document_type in the controlled vocabulary observed in Run 1 (+ Run 2 additions); else flag
Usage: python3 machine_checks.py [--register PATH] [--out registers/machine_checks.json]
"""
import argparse
import collections
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "baseline_run1", "registers")
STATES = set("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR".split())
REQUIRED = ["doc_id", "sha256", "source_id", "source_url", "title", "document_type", "file_format", "retrieval_date"]
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
VOCAB_EXTRA = {"power_purchase_agreement", "ppa_amendment", "epc_contract", "equipment_supply_agreement", "site_control_document",
               "independent_engineer_report", "financing_document", "commissioning_record", "operational_report",
               "energy_storage_agreement", "build_transfer_agreement", "purchase_and_sale_agreement"}
CAP = re.compile(r"(\d{1,3}(?:,\d{3})*(?:\.\d+)?)\s*(MWac|MWdc|MW\s*AC|MW\s*DC|MWh|MW|kWac|kWdc|kWh|kW|GWh)\b", re.I)


def iso_ok(s):
    return bool(re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", s))


def propose_iso(s):
    s0 = s.strip()
    m = re.fullmatch(r"(\d{4}-\d{2}-\d{2})(?:T|\s+)\d{1,2}:\d{2}(?::\d{2})?(?:\.\d+)?\s*(?:Z|[+-]\d{2}:?\d{2}|UTC)?", s0)
    if m:
        return m.group(1)
    found = set()
    for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b", s0):
        found.add(m.group(0))
    for m in re.finditer(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", s0):
        found.add(f"{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}")
    for m in re.finditer(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2}),\s*(\d{4})\b", s0, re.I):
        found.add(f"{m.group(3)}-{MONTHS[m.group(1)[:3].lower()]:02d}-{int(m.group(2)):02d}")
    if len(found) == 1:
        return found.pop()
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--register", default=os.path.join(B, "document_register.json"))
    ap.add_argument("--sources", default=os.path.join(B, "source_register.json"))
    ap.add_argument("--projects", default=os.path.join(B, "project_cluster_register.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "registers", "machine_checks.json"))
    a = ap.parse_args()
    docs = json.load(open(a.register))
    srcs = {s["source_id"] for s in json.load(open(a.sources))}
    prjs = {p["project_id"] for p in json.load(open(a.projects))}
    ids = {d["doc_id"] for d in docs}
    run1_vocab = {d.get("document_type") for d in json.load(open(os.path.join(B, "document_register.json")))}
    vocab = run1_vocab | VOCAB_EXTRA
    rows = []

    def add(d, field, check, result, observed="", proposed="", rule=""):
        rows.append({"check_id": f"MC-{len(rows) + 1:06d}", "doc_id": d["doc_id"], "field": field, "check": check,
                     "result": result, "observed": observed if isinstance(observed, str) else json.dumps(observed),
                     "proposed": proposed, "rule": rule})

    for d in docs:
        for f in REQUIRED:
            v = d.get(f)
            add(d, f, "C01_required", "pass" if v not in (None, "", "unknown") else "flag", str(v)[:120])
        dd = str(d.get("document_date", "unknown"))
        if dd in ("unknown", "") or dd.startswith("unverified"):
            add(d, "document_date", "C02_iso_date", "info", dd[:120], rule="explicit unknown/unverified state")
        elif iso_ok(dd):
            add(d, "document_date", "C02_iso_date", "pass", dd)
        else:
            p = propose_iso(dd)
            add(d, "document_date", "C02_iso_date", "normalization_proposal" if p else "flag", dd[:200], p or "",
                "single unambiguous date extracted from free text" if p else "free-text or multiple dates; needs review")
        st = (d.get("location") or {}).get("state", "unknown") if isinstance(d.get("location"), dict) else "unknown"
        if st in STATES:
            add(d, "location.state", "C03_state", "pass", st)
        elif st in ("unknown", "") or str(st).startswith("multiple"):
            add(d, "location.state", "C03_state", "info", st)
        else:
            add(d, "location.state", "C03_state", "flag", st)
        add(d, "source_id", "C04_source_resolves", "pass" if d.get("source_id") in srcs else "flag", d.get("source_id", ""))
        pid = d.get("project_id", "unknown")
        add(d, "project_id", "C04_project_resolves", "pass" if (pid in prjs or pid == "unknown") else "flag", pid)
        for r in d.get("relationships") or []:
            if not isinstance(r, dict):
                continue
            t = str(r.get("target", ""))
            m = re.match(r"^(DOC-[0-9a-f]{12})", t)
            if m:
                add(d, "relationships", "C05_rel_target", "pass" if m.group(1) in ids else "flag", f"{r.get('relation')} -> {t[:80]}")
            else:
                add(d, "relationships", "C05_rel_target", "info", f"{r.get('relation')} -> {t[:120]}",
                    rule="free-text target = referenced document not collected (or unresolved)")
        mt, ff = str(d.get("mime_type", "")), str(d.get("file_format", ""))
        ok = (mt == "application/pdf") == (ff == "pdf")
        add(d, "file_format", "C06_format_mime", "pass" if ok else "flag", f"{ff} / {mt}")
        caps = [f"{m.group(1)} {m.group(2)}" for m in CAP.finditer(str(d.get("project_scale", "")))]
        add(d, "project_scale", "C07_capacity_mentions", "info", "; ".join(caps[:12]) or "none parsed",
            rule="machine extraction from agent-assessed project_scale text; not verified against document")
        if ff == "pdf":
            pc = d.get("page_count")
            add(d, "page_count", "C08_pages", "pass" if isinstance(pc, int) else "flag", str(pc))
            probe = str(d.get("text_layer_probe", ""))
            if probe.startswith("little-or-no") or probe.startswith("sparse"):
                add(d, "text_layer_probe", "C08_extraction_characteristic", "info", probe[:120])
        add(d, "document_type", "C09_vocab", "pass" if d.get("document_type") in vocab else "flag", d.get("document_type", ""))
    summ = collections.Counter((r["check"], r["result"]) for r in rows)
    out = {"schema": "run2.machine_checks.v1", "register": os.path.relpath(a.register, ROOT), "documents": len(docs),
           "summary": {f"{k[0]}|{k[1]}": v for k, v in sorted(summ.items())}, "rows": rows}
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps(out["summary"], indent=0))


if __name__ == "__main__":
    main()
