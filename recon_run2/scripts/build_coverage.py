#!/usr/bin/env python3
"""Project-level coverage matrix from OBSERVED documents in the v2 registers (not presumed completeness).

For each project x diligence category the status is one of:
  substantial              >= 2 observed documents mapped to the category
  partial                  exactly 1 observed document
  referenced_but_missing   0 documents, but a register record says a specific document exists/is referenced
                           (Run 2 missing_reference with search_status not_found/inaccessible/not_searched, or a Run 1
                           missing_document_categories entry naming the category)
  not_found                0 documents and a Run 2 search recorded not_found for the category (and nothing referenced)
  inaccessible             0 documents and the recorded obstacle is an access restriction (login/CAPTCHA/WAF/CEII/confidential)
  not_applicable           only where a register record states the category does not apply (never inferred)
  not_assessed             no observation either way
Each cell lists linked document IDs and the evidence used. Document->category mapping is a transparent rule table
(CATEGORY_RULES) over document_type / subtype / title keywords; a document can map to several categories.
Also reports per-project extraction characteristics, version lineage, numeric/temporal dependency signals and
cross-document reasoning opportunities. Public regulatory records are NOT a transaction data room: categories such
as EPC, financing and IE reports are rarely public, so 'not_assessed'/'not_found' there is expected.

Usage: python3 build_coverage.py -> registers/project_coverage_matrix.{json,csv}
"""
import collections
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "registers")

CATEGORIES = ["site_control", "land_use_permitting", "environmental_review", "interconnection_study",
              "interconnection_agreement", "offtake_ppa", "epc_construction", "equipment_technical_spec",
              "independent_engineering_technical", "financing_ownership_transactions", "tax_incentives",
              "cod_commissioning", "operations_compliance", "decommissioning", "regulatory_proceedings"]
TYPE_MAP = {
    "site_control_document": ["site_control"], "land_use_application": ["land_use_permitting"],
    "permit_application": ["land_use_permitting"], "permit_or_certificate": ["land_use_permitting"],
    "site_plan": ["land_use_permitting", "equipment_technical_spec"],
    "environmental_assessment": ["environmental_review"], "environmental_impact_statement": ["environmental_review"],
    "ceqa_document": ["environmental_review"], "biological_or_cultural_report": ["environmental_review"],
    "interconnection_study": ["interconnection_study"], "interconnection_queue_data": ["interconnection_study"],
    "interconnection_agreement": ["interconnection_agreement"], "construction_agreement": ["interconnection_agreement"],
    "power_purchase_agreement": ["offtake_ppa"], "ppa_amendment": ["offtake_ppa"], "energy_storage_agreement": ["offtake_ppa"],
    "epc_contract": ["epc_construction"], "construction_schedule": ["epc_construction"],
    "equipment_specification": ["equipment_technical_spec"], "equipment_supply_agreement": ["equipment_technical_spec"],
    "independent_engineer_report": ["independent_engineering_technical"], "engineering_report": ["independent_engineering_technical"],
    "financial_disclosure": ["financing_ownership_transactions"], "financing_document": ["financing_ownership_transactions"],
    "tax_abatement_application": ["tax_incentives"], "commissioning_record": ["cod_commissioning"],
    "compliance_report": ["operations_compliance"], "operations_report": ["operations_compliance"],
    "operational_report": ["operations_compliance"], "decommissioning_plan": ["decommissioning"],
    "regulatory_filing": ["regulatory_proceedings"], "order_or_decision": ["regulatory_proceedings"],
    "testimony": ["regulatory_proceedings"], "correspondence": ["regulatory_proceedings"],
    "procurement_document": ["offtake_ppa"],
}
KW = [  # (regex over title + subtype, category)
    (r"\b(lease|easement|right[- ]of[- ]way|ROW grant|option agreement|site control|deed|land purchase)\b", "site_control"),
    (r"\b(power purchase|PPA|offtake|renewable energy (credit|certificate) (purchase|agreement)|REC agreement|energy storage agreement|ESSTA|tolling)\b", "offtake_ppa"),
    (r"\bEPC\b|engineering,? procurement,? (and|&) construction|\bconstruction contract\b|build[- ]transfer|\bBTA\b|balance[- ]of[- ]plant", "epc_construction"),
    (r"\b(module|inverter|transformer|battery|BESS) (supply|specification|data ?sheet)\b|\bequipment (supply|specification)\b", "equipment_technical_spec"),
    (r"\b(independent engineer|IE report|technical report|engineering report)\b", "independent_engineering_technical"),
    (r"\b(section 203|EC\d{2}-|bill of sale|assignment and assumption|purchase and sale|membership interest|acquisition|financing|tax equity|loan|market[- ]based rate|MBR|EWG|exempt wholesale)\b", "financing_ownership_transactions"),
    (r"\b(abatement|chapter 313|ch\.? ?313|PILOT|tax (credit|incentive|appeal))\b", "tax_incentives"),
    (r"\b(commercial operation|COD|commissioning|in[- ]service|energization)\b", "cod_commissioning"),
    (r"\b(annual (report|eligibility)|compliance (report|filing)|monitoring report|operations? report|quarterly)\b", "operations_compliance"),
    (r"\b(decommissioning)\b", "decommissioning"),
    (r"\b(LGIA|SGIA|GIA|ISA|ICSA|interconnection (service )?agreement|shared facilities)\b", "interconnection_agreement"),
    (r"\b(system impact|facilities study|feasibility study|SRIS|SIS|cluster study|phase (I|II) study)\b", "interconnection_study"),
    (r"\b(EIS|environmental assessment|EIR|CEQA|NEPA|biological opinion|record of decision|FONSI)\b", "environmental_review"),
    (r"\b(CUP|conditional use|special use|zoning|siting|certificate of (public )?convenience|CPCN|article 10|94-c)\b", "land_use_permitting"),
]
MISS_KW = [(re.compile(rx, re.I), c) for rx, c in KW]
ACCESS = re.compile(r"login|captcha|waf|cloudflare|ceii|confidential|trade secret|redact|403|401|blocked|not public|withheld", re.I)


def cats_for(d):
    out = set(TYPE_MAP.get(d.get("document_type"), []))
    txt = f"{d.get('title', '')} {d.get('document_subtype', '')}"
    for rx, c in MISS_KW:
        if rx.search(txt):
            out.add(c)
    return out


def main():
    docs = json.load(open(os.path.join(R, "document_register_v2.json")))
    projs = json.load(open(os.path.join(R, "project_cluster_register_v2.json")))
    miss = json.load(open(os.path.join(R, "missing_references.json"))) if os.path.exists(os.path.join(R, "missing_references.json")) else []
    rels = json.load(open(os.path.join(R, "document_relationships.json")))
    nd = json.load(open(os.path.join(R, "near_duplicates.json"))) if os.path.exists(os.path.join(R, "near_duplicates.json")) else {"pairs": []}
    mc = json.load(open(os.path.join(R, "machine_checks.json")))
    capm = {r["doc_id"]: r["observed"] for r in mc["rows"] if r["check"] == "C07_capacity_mentions"}
    by = {d["doc_id"]: d for d in docs}
    rows, cells = [], []
    for p in projs:
        pid = p["project_id"]
        ids = [i for i in p.get("document_ids_v2", []) if i in by]
        if not ids:
            continue
        pd = [by[i] for i in ids]
        catdocs = collections.defaultdict(list)
        for d in pd:
            for c in cats_for(d):
                catdocs[c].append(d["doc_id"])
        pmiss = [m for m in miss if m.get("project_id") == pid]
        run1_missing = p.get("missing_document_categories") or []
        run1_missing = run1_missing if isinstance(run1_missing, list) else [str(run1_missing)]
        prow = {"project_id": pid, "project_name": p.get("project_name"), "technology": p.get("technology"),
                "state": (p.get("location") or {}).get("state") if isinstance(p.get("location"), dict) else None,
                "record_origin": p.get("record_origin"), "documents": len(ids),
                "run2_new_documents": sum(1 for d in pd if d.get("record_origin") != "run1"),
                "sources": sorted({d.get("source_id") for d in pd}),
                "stages_observed": dict(collections.Counter(str(d.get("development_stage_normalized") or d.get("development_stage", "unknown")) for d in pd))}
        for c in CATEGORIES:
            dl = sorted(set(catdocs.get(c, [])))
            ev, status = [], "not_assessed"
            if len(dl) >= 2:
                status = "substantial"
            elif len(dl) == 1:
                status = "partial"
            else:
                mm = [m for m in pmiss if any(rx.search(str(m.get("description", ""))) and cc == c for rx, cc in MISS_KW)]
                r1 = [t for t in run1_missing if any(rx.search(str(t)) and cc == c for rx, cc in MISS_KW)]
                if mm:
                    sts = {str(m.get("search_status", "")) for m in mm}
                    if any(s in ("not_found",) for s in sts) and not any(s in ("inaccessible", "not_searched") for s in sts):
                        status = "not_found"
                    elif any(s == "inaccessible" for s in sts) or any(ACCESS.search(str(m.get("detail", "")) + str(m.get("description", ""))) for m in mm):
                        status = "inaccessible"
                    else:
                        status = "referenced_but_missing"
                    ev += [f"{m['missing_id']}: {str(m.get('description'))[:100]} [{m.get('search_status')}]" for m in mm]
                elif r1:
                    status = "inaccessible" if any(ACCESS.search(t) for t in r1) else "referenced_but_missing"
                    ev += [f"run1 missing_document_categories: {t[:120]}" for t in r1]
            prow[c] = status
            cells.append({"project_id": pid, "category": c, "status": status, "document_ids": dl, "evidence": ev,
                          "mapping": "CATEGORY_RULES (document_type map + title/subtype keywords); see build_coverage.py"})
        scans = [d["doc_id"] for d in pd if str(d.get("text_layer_probe", "")).startswith(("little-or-no", "sparse"))]
        sheets = [d["doc_id"] for d in pd if str(d.get("file_format", "")).lower() in ("xlsx", "xls", "csv", "xlsm")]
        drawings = [d["doc_id"] for d in pd if d.get("document_type") == "site_plan" or re.search(r"drawing|one-line|single-line|site plan|layout", str(d.get("title", "")), re.I)]
        idset = set(ids)
        lin = [r for r in rels if r.get("source_doc_id") in idset and r.get("relation") in ("amends", "supersedes", "version_of", "superseded_by", "supplements")]
        allrel = [r for r in rels if r.get("source_doc_id") in idset]
        vpairs = [x for x in nd.get("pairs", []) if x["doc_a"] in idset and x["doc_b"] in idset]
        caps = {v for i in ids for v in re.findall(r"\d[\d,\.]*\s*(?:MWac|MWdc|MW|MWh)", capm.get(i, ""), flags=re.I)}
        prow.update({
            "extraction_scanned_or_sparse_text": len(scans), "extraction_spreadsheets": len(sheets),
            "extraction_drawings_or_site_plans": len(drawings),
            "version_lineage_relationships": len(lin), "within_project_text_overlap_pairs": len(vpairs),
            "relationships_total": len(allrel),
            "relationships_confirmed_run2": sum(1 for r in allrel if r.get("status") == "confirmed"),
            "referenced_not_collected": sum(1 for r in allrel if str(r.get("target_state", "")).endswith("not_collected")),
            "distinct_capacity_expressions": len(caps),
            "numeric_temporal_dependency_signal": "yes" if len(caps) >= 3 or len(lin) >= 2 else ("some" if len(caps) == 2 or lin else "low"),
            "cross_document_reasoning_signal": "high" if (len(prow["sources"]) >= 2 and len(allrel) >= 10) else ("medium" if len(allrel) >= 4 else "low"),
            "categories_substantial": sum(1 for c in CATEGORIES if prow[c] == "substantial"),
            "categories_partial": sum(1 for c in CATEGORIES if prow[c] == "partial"),
        })
        rows.append(prow)
    rows.sort(key=lambda r: (-r["categories_substantial"] - 0.5 * r["categories_partial"], -r["documents"]))
    out = {"schema": "run2.project_coverage_matrix.v1", "categories": CATEGORIES,
           "status_definitions": {"substantial": ">=2 observed docs", "partial": "1 observed doc",
                                  "referenced_but_missing": "0 docs; a specific document is referenced/known but not collected",
                                  "not_found": "0 docs; Run 2 search recorded not found", "inaccessible": "0 docs; access restriction recorded",
                                  "not_applicable": "only where a record states it (never inferred)", "not_assessed": "no observation"},
           "caveat": "Public regulatory/permitting records are not a transaction data room; absence of EPC/financing/IE material mostly reflects public availability.",
           "projects": rows, "cells": cells}
    json.dump(out, open(os.path.join(R, "project_coverage_matrix.json"), "w"), indent=1)
    cols = ["project_id", "project_name", "technology", "state", "record_origin", "documents", "run2_new_documents"] + CATEGORIES + [
        "categories_substantial", "categories_partial", "extraction_scanned_or_sparse_text", "extraction_spreadsheets",
        "extraction_drawings_or_site_plans", "version_lineage_relationships", "within_project_text_overlap_pairs",
        "relationships_total", "relationships_confirmed_run2", "referenced_not_collected", "distinct_capacity_expressions",
        "numeric_temporal_dependency_signal", "cross_document_reasoning_signal", "sources", "stages_observed"]
    with open(os.path.join(R, "project_coverage_matrix.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([json.dumps(r.get(c)) if isinstance(r.get(c), (list, dict)) else r.get(c) for c in cols])
    tot = collections.Counter(c["status"] for c in cells)
    print(json.dumps({"projects": len(rows), "cell_status_counts": tot}))


if __name__ == "__main__":
    main()
