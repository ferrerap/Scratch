#!/usr/bin/env python3
"""Register-derived report sections for Run 2 (every number here is computed from registers/*.json).

Outputs
  reports/coverage_report_run2.md     project x category coverage, Run 1 -> Run 2 deltas, commercial categories, gaps
  reports/register_summary_run2.json  headline counts used by the completion report and owner decision packet

Usage: python3 build_reports.py
"""
import collections
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
R = os.path.join(ROOT, "registers")
sys.path.insert(0, HERE)
import build_coverage  # noqa: E402

COMMERCIAL = ["site_control", "offtake_ppa", "epc_construction", "equipment_technical_spec", "independent_engineering_technical",
              "financing_ownership_transactions", "cod_commissioning", "operations_compliance"]
RANK = {"substantial": 3, "partial": 2, "referenced_but_missing": 1, "inaccessible": 1, "not_found": 0, "not_applicable": 0, "not_assessed": 0}


def load(name, default=None):
    p = os.path.join(R, name)
    if not os.path.exists(p):
        return default
    with open(p) as f:
        return json.load(f)


def run1_only_status(docs, pid):
    pd = [d for d in docs if d.get("project_id") == pid and d.get("record_origin") == "run1"]
    c = collections.Counter()
    for d in pd:
        for cat in build_coverage.cats_for(d):
            c[cat] += 1
    return {cat: ("substantial" if c[cat] >= 2 else "partial" if c[cat] == 1 else "none") for cat in build_coverage.CATEGORIES}


def main():
    docs = load("document_register_v2.json", [])
    cov = load("project_coverage_matrix.json", {})
    rels = load("document_relationships.json", [])
    cw = load("identifier_crosswalk.json", [])
    miss = load("missing_references.json", [])
    corr = load("corrections_ledger.json", [])
    nd = load("near_duplicates.json", {})
    rep = load("consolidation_report.json", {})
    projs = cov.get("projects", [])
    cats = cov.get("categories", build_coverage.CATEGORIES)
    cells = cov.get("cells", [])

    by_cat = {c: collections.Counter() for c in cats}
    for x in cells:
        by_cat[x["category"]][x["status"]] += 1

    L = ["# Coverage report — Run 2 (register-derived)", "",
         f"Generated {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} from `project_coverage_matrix.json` "
         f"({len(projs)} projects × {len(cats)} categories) and `document_register_v2.json` ({len(docs)} records).", "",
         f"**Caveat.** {cov.get('caveat', '')} Cell statuses come from document types and title/subtype keywords "
         "(`build_coverage.py`), not from reading every document. 'not_assessed' means that no observation was made; it does not mean absence.", "",
         "Status definitions: " + "; ".join(f"`{k}` = {v}" for k, v in cov.get("status_definitions", {}).items()), "",
         "## Category summary (projects per status)", "",
         "| category | substantial | partial | referenced_but_missing | not_found | inaccessible | not_assessed |", "|---|---|---|---|---|---|---|"]
    for c in cats:
        b = by_cat[c]
        L.append(f"| {c} | {b['substantial']} | {b['partial']} | {b['referenced_but_missing']} | {b['not_found']} | {b['inaccessible']} | {b['not_assessed']} |")

    # Run 1 -> Run 2 deltas
    enriched = [p for p in projs if p.get("run2_new_documents")]
    L += ["", "## What Run 2 added (projects with new Run 2 originals)", "",
          "For each project below, the cells show category status computed from Run 1 records alone, then from the v2 register "
          "(Run 1 + Run 2). Only categories that changed are listed.", "",
          "| project | Run 1 docs | Run 2 new docs | categories improved (Run 1 → v2) |", "|---|---|---|---|"]
    improved_total = collections.Counter()
    enriched_detail = []
    for p in sorted(enriched, key=lambda x: -x["run2_new_documents"]):
        r1 = run1_only_status(docs, p["project_id"])
        ch = []
        for c in cats:
            before, after = r1[c], p.get(c)
            if RANK.get(after, 0) > {"substantial": 3, "partial": 2}.get(before, 0) and after in ("substantial", "partial"):
                ch.append(f"{c}: {before}→{after}")
                improved_total[c] += 1
        enriched_detail.append({"project_id": p["project_id"], "project_name": p["project_name"], "state": p.get("state"),
                                "technology": p.get("technology"), "run1_documents": p["documents"] - p["run2_new_documents"],
                                "run2_new_documents": p["run2_new_documents"], "categories_improved": ch,
                                "categories_substantial_v2": p.get("categories_substantial", 0),
                                "relationships_confirmed_run2": p.get("relationships_confirmed_run2", 0)})
        L.append(f"| {p['project_name']} (`{p['project_id']}`) | {p['documents'] - p['run2_new_documents']} | {p['run2_new_documents']} | "
                 f"{'; '.join(ch) or '—'} |")
    L += ["", "Category improvements across enriched projects: " +
          (", ".join(f"{c} {n}" for c, n in improved_total.most_common()) or "none"), ""]

    # commercial focus
    L += ["## Commercial and late-stage categories", "",
          "| category | projects substantial | projects partial | referenced but missing |", "|---|---|---|---|"]
    for c in COMMERCIAL:
        b = by_cat.get(c, collections.Counter())
        L.append(f"| {c} | {b['substantial']} | {b['partial']} | {b['referenced_but_missing']} |")

    # richest projects
    L += ["", "## Richest project clusters (by categories with ≥2 documents)", "",
          "| project | state | docs | Run 2 new | substantial | partial | stages observed (normalized) | relationships | version-lineage edges |",
          "|---|---|---|---|---|---|---|---|---|"]
    for p in sorted(projs, key=lambda x: (-x.get("categories_substantial", 0), -x["documents"]))[:20]:
        st = ", ".join(f"{k} {v}" for k, v in sorted(p.get("stages_observed", {}).items(), key=lambda kv: -kv[1])[:4])
        L.append(f"| {p['project_name']} | {p.get('state')} | {p['documents']} | {p.get('run2_new_documents', 0)} | "
                 f"{p.get('categories_substantial', 0)} | {p.get('categories_partial', 0)} | {st} | {p.get('relationships_total', 0)} | "
                 f"{p.get('version_lineage_relationships', 0)} |")

    # gaps
    L += ["", "## Referenced but missing (documents cited by collected documents, not obtained)", ""]
    mr = collections.Counter((m.get("project_id") or "?", m.get("search_status") or "unspecified") for m in miss)
    L.append(f"{len(miss)} missing-reference records. Reasons: " +
             ", ".join(f"{k} ({n})" for k, n in collections.Counter(k[1] for k in mr.elements()).most_common()) if miss else "none recorded")
    L += ["", "| project | referenced document | reason |", "|---|---|---|"]
    for m in miss[:40]:
        L.append(f"| {m.get('project_id', '?')} | {str(m.get('referenced_document') or m.get('description') or m.get('target') or '')[:110]} | "
                 f"{str(m.get('search_status') or '')[:40]}: {str(m.get('detail') or '')[:90]} |")
    if len(miss) > 40:
        L.append(f"| … | {len(miss) - 40} more in `missing_references.json` | |")

    L += ["", "## Unassigned or multi-project records", ""]
    un = [d for d in docs if d.get("project_id") in ("unknown", "unassigned", "", None)]
    L.append(f"{len(un)} records carry no single project association (datasets, queue workbooks, search exports or multi-project "
             f"filings); {sum(1 for d in docs if d.get('project_association') == 'multi_project_dataset')} are explicitly marked "
             "`project_association = multi_project_dataset`.")
    open(os.path.join(ROOT, "reports", "coverage_report_run2.md"), "w").write("\n".join(L) + "\n")

    summ = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "register_version": rep.get("version"),
            "documents": collections.Counter(d.get("record_origin") for d in docs),
            "documents_total": len(docs), "projects_total": len(projs),
            "projects_with_run2_new_documents": len(enriched),
            "run2_new_by_type": collections.Counter(d.get("document_type") for d in docs if d.get("record_origin") == "run2_new"),
            "run2_new_by_source": collections.Counter(d.get("source_id") for d in docs if d.get("record_origin") == "run2_new"),
            "run2_new_by_stage_normalized": collections.Counter(d.get("development_stage_normalized") for d in docs if d.get("record_origin") == "run2_new"),
            "coverage_cells": dict(collections.Counter(x["status"] for x in cells)),
            "category_improvements_from_run2": dict(improved_total),
            "enriched_projects": enriched_detail,
            "relationships": {"total": len(rels), "by_status": collections.Counter(r.get("status") for r in rels),
                              "by_relation": collections.Counter(r.get("relation") for r in rels)},
            "crosswalk": {"total": len(cw), "by_status": collections.Counter(c.get("status") for c in cw),
                          "by_type": collections.Counter(c.get("identifier_type") for c in cw)},
            "missing_references": len(miss),
            "corrections": collections.Counter(c.get("decision_status") for c in corr),
            "field_text_support": load("field_text_support.json", {}).get("stats"),
            "near_duplicates": ({k: nd.get(k) for k in ("documents_compared", "candidate_pairs", "class_counts", "interpretation_counts")} if isinstance(nd, dict) and nd else None),
            "persistence": rep.get("persistence_status")}
    with open(os.path.join(ROOT, "reports", "register_summary_run2.json"), "w") as f:
        json.dump(summ, f, indent=1, default=dict)
    print(json.dumps({"coverage_report": "reports/coverage_report_run2.md", "enriched_projects": len(enriched),
                      "category_improvements": dict(improved_total)}))


if __name__ == "__main__":
    main()
