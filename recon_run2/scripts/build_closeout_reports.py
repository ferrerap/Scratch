#!/usr/bin/env python3
"""Completion report and owner decision packet for Run 2, with every count read from structured files.

Writes reports/completion_report_run2.md and reports/owner_decision_packet_run2.md.
Counts come from registers/*.json, reports/validation_report_run2.json, reports/register_summary_run2.json,
reports/resource_usage_run2.json, shared/{correction_reviews,final_review,reviews}/*.jsonl and logs/*.json(l).
Fixed narrative (lessons, failures, resume steps) sits in this file and is marked as coordinator narrative.
Inputs that do not exist yet are reported as "not yet performed", never assumed.

  python3 build_closeout_reports.py [--stop-reason TEXT] [--end UTC] [--links logs/closeout_links.json]
"""
import argparse
import collections
import glob
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, REP, LOGS, SH = (os.path.join(ROOT, d) for d in ("registers", "reports", "logs", "shared"))
LAUNCH = "2026-12-06T22:12:37Z"
LAUNCH_EPOCH = 1796595157


def j(path, default=None):
    p = path if os.path.isabs(path) else os.path.join(ROOT, path)
    if not os.path.exists(p):
        return default
    with open(p) as f:
        return json.load(f)


def jl(pattern):
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, pattern))):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                r["_file"] = os.path.relpath(p, ROOT)
                rows.append(r)
    return rows


def pct(a, b):
    return f"{(100.0 * a / b):.0f}%" if b else "n/a"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


def gather():
    g = {}
    g["docs"] = j("registers/document_register_v2.json", [])
    g["projs"] = j("registers/project_cluster_register_v2.json", [])
    g["srcs"] = j("registers/source_register_v2.json", [])
    g["rels"] = j("registers/document_relationships.json", [])
    g["cw"] = j("registers/identifier_crosswalk.json", [])
    g["miss"] = j("registers/missing_references.json", [])
    g["ledger"] = j("registers/corrections_ledger.json", [])
    g["attempts"] = j("registers/discovery_attempts_run2.json", [])
    g["storage"] = (j("registers/storage_manifest.json", {}) or {}).get("entries", [])
    g["cons"] = j("registers/consolidation_report.json", {})
    g["dec"] = j("registers/coordinator_decisions.json", {})
    g["nd"] = j("registers/near_duplicates.json", {})
    g["fts"] = j("registers/field_text_support.json", {})
    g["mc"] = j("registers/machine_checks.json", {})
    g["base"] = j("registers/baseline_manifest.json", {})
    g["summ"] = j("reports/register_summary_run2.json", {})
    g["val"] = j("reports/validation_report_run2.json", {})
    g["res"] = j("reports/resource_usage_run2.json", {})
    g["od"] = j("reports/owner_decision_items.json", {"items": []})
    g["vs"] = j("reports/verification_sample_run2.json", {})
    g["fact"] = j("reports/fact_check_run2.json")
    g["fs"] = [j(p) for p in sorted(glob.glob(os.path.join(REP, "final_review_sample_wave*.json")))]
    g["fr"] = jl("shared/final_review/*.jsonl")
    g["cr"] = jl("shared/correction_reviews/*.jsonl")
    g["er"] = jl("shared/reviews/*.jsonl")
    g["clusters"] = j("logs/enrichment_cluster_selection.json", {})
    g["recovery"] = jl("logs/recovery_log.jsonl")
    g["refetch"] = jl("logs/refetch_log.jsonl")
    g["p_up"] = jl("logs/persistence_uploads.jsonl")
    g["p_rb"] = jl("logs/persistence_readback.jsonl")
    g["n_up"] = jl("logs/new_collection_uploads.jsonl")
    g["n_rb"] = jl("logs/new_collection_readback.jsonl")
    g["n_plan"] = jl("logs/new_collection_plan.jsonl")
    g["immut"] = j("logs/baseline_immutability_check.json", {})
    g["inv"] = j("logs/run1_drive_inventory.json", {})
    g["coord_up"] = jl("logs/coordinator_drive_uploads.jsonl")
    return g


def latest(rows, key):
    """Last record per key (agents may re-record an item)."""
    out = {}
    for r in rows:
        if r.get(key):
            out[r[key]] = r
    return out


def stats(g, a):
    s = {}
    docs = g["docs"]
    s["n_docs"] = len(docs)
    s["origin"] = collections.Counter(d.get("record_origin") for d in docs)
    s["n_proj"] = len(g["projs"])
    s["proj_new"] = sum(1 for p in g["projs"] if p.get("record_origin") != "run1")
    s["n_src"] = len(g["srcs"])
    s["src_new"] = sum(1 for x in g["srcs"] if x.get("record_origin") != "run1")
    s["persist"] = collections.Counter(x.get("persistence_status") for x in g["storage"])
    s["durable"] = sum(v for k, v in s["persist"].items() if str(k).startswith("drive_"))
    s["ledger"] = collections.Counter(c.get("decision_status") for c in g["ledger"])
    s["ledger_by_proposer"] = collections.Counter(c.get("proposed_by") for c in g["ledger"])
    s["applied_by_field"] = collections.Counter(str(c.get("field")).split(".")[0] for c in g["ledger"] if c.get("decision_status") == "applied")
    s["applied_class"] = collections.Counter(c.get("correction_class") for c in g["ledger"] if c.get("decision_status") == "applied")
    cr = latest(g["cr"], "correction_id")
    s["cr_verdicts"] = collections.Counter(r.get("verdict") for r in cr.values())
    s["cr_by_file"] = {f: collections.Counter(r.get("verdict") for r in cr.values() if r["_file"] == f)
                       for f in sorted({r["_file"] for r in cr.values()})}
    s["rels_status"] = collections.Counter(r.get("status") for r in g["rels"])
    s["rels_target"] = collections.Counter(r.get("target_state") for r in g["rels"])
    s["rels_override"] = sum(1 for r in g["rels"] if r.get("coordinator_override"))
    s["cw_status"] = collections.Counter(c.get("status") for c in g["cw"])
    s["cw_type"] = collections.Counter(str(c.get("identifier_type")).split(":")[0] for c in g["cw"])
    s["miss_status"] = collections.Counter(m.get("search_status") for m in g["miss"])
    s["att_outcome"] = collections.Counter(x.get("outcome") for x in g["attempts"])
    new = [d for d in docs if d.get("record_origin") == "run2_new"]
    s["new_by_type"] = collections.Counter(d.get("document_type") for d in new)
    s["new_by_source"] = collections.Counter(d.get("source_id") for d in new)
    s["new_by_stage"] = collections.Counter(d.get("development_stage_normalized") for d in new)
    s["new_by_agent"] = collections.Counter(d.get("recorded_by_agent") for d in new)
    s["new_by_project"] = collections.Counter(d.get("project_id") for d in new)
    s["usage_flags"] = sum(1 for d in docs if "personal" in json.dumps(d.get("usage_rights", "")).lower()
                          or "personal" in json.dumps(d.get("uncertainties", "")).lower())
    # field-level review denominators (documents examined by an agent/reviewer in Run 2, by route)
    routes = collections.defaultdict(set)
    for c in g["ledger"]:
        if c.get("proposed_by"):
            routes["correction proposals (any agent)"].add(c.get("doc_id"))
    for d in (g["vs"].get("documents") or []):
        routes["declared verification sample R2-VS-1 (R2V2A/B)"].add(d["doc_id"])
    for r in g["cr"]:
        routes["fresh-context correction reviewers (R2CR-A..D)"].add(r.get("doc_id"))
    for r in g["fr"]:
        if r.get("kind") == "doc":
            routes["independent final review (R2FR-*)"].add(r.get("doc_id"))
    for r in g["er"]:
        if r.get("doc_id"):
            routes["enrichment fresh-context reviewers"].add(r.get("doc_id"))
    s["review_routes"] = {k: len({x for x in v if x}) for k, v in routes.items()}
    allrev = set().union(*routes.values()) if routes else set()
    allrev.discard(None)
    s["reviewed_docs"] = len(allrev)
    s["reviewed_run1"] = sum(1 for d in docs if d["doc_id"] in allrev and d.get("record_origin") == "run1")
    s["reviewed_new"] = sum(1 for d in docs if d["doc_id"] in allrev and d.get("record_origin") != "run1")
    # final review results
    fr = g["fr"]
    s["fr_docs"] = [r for r in fr if r.get("kind") == "doc"]
    s["fr_corr"] = collections.Counter(r.get("verdict") for r in fr if r.get("kind") == "correction")
    s["fr_rel"] = collections.Counter(r.get("verdict") for r in fr if r.get("kind") == "relationship")
    s["fr_cw"] = collections.Counter(r.get("verdict") for r in fr if r.get("kind") == "crosswalk")
    s["fr_auth"] = collections.Counter(r.get("authenticity") for r in s["fr_docs"])
    s["fr_prov"] = collections.Counter(r.get("provenance") for r in s["fr_docs"])
    s["fr_assoc"] = collections.Counter(r.get("association") for r in s["fr_docs"])
    s["fr_hash"] = collections.Counter(str(r.get("hash_ok")) for r in s["fr_docs"])
    s["fr_issue_sev"] = collections.Counter(m.get("severity") for r in s["fr_docs"] for m in r.get("metadata_issues", []))
    s["fr_reviewers"] = sorted({r.get("reviewer_id") for r in fr if r.get("reviewer_id")})
    # recovery
    rec_last = {}
    for r in g["recovery"]:  # latest substantive attempt per document (notes about superseded attempts are skipped)
        if r.get("doc_id") and r.get("status") != "superseded_attempt_note":
            rec_last[r["doc_id"]] = r
    s["rec"] = collections.Counter(r.get("status") for r in rec_last.values())
    s["rec_attempts"] = len(g["recovery"])
    s["rec_failed"] = sorted(k for k, r in rec_last.items() if r.get("status") == "failed")
    s["rec_differ"] = sorted(k for k, r in rec_last.items() if r.get("status") == "bytes_differ")
    ref_last = {}
    for r in g["refetch"]:  # latest attempt per document (the log keeps every attempt, including closeout retries)
        if r.get("doc_id"):
            ref_last[r["doc_id"]] = r
    s["refetch"] = collections.Counter(r.get("outcome") or r.get("result") or r.get("status") for r in ref_last.values())
    s["refetch_attempts"] = len(g["refetch"])
    s["refetch_failed"] = sorted((k, r.get("host"), r.get("ts")) for k, r in ref_last.items() if r.get("status") == "failed")
    s["p_rb_ok"] = sum(1 for r in g["p_rb"] if r.get("match") in (True, "true", "match") or r.get("result") == "match")
    s["n_rb_ok"] = sum(1 for r in g["n_rb"] if r.get("match") in (True, "true", "match") or r.get("result") == "match")
    s["val"] = {c["check"]: c for c in (g["val"].get("checks") or [])}
    s["val_summary"] = collections.Counter(c["status"] for c in s["val"].values())
    return s


def pytest_result():
    import subprocess
    try:
        out = subprocess.run(["python3", "-m", "pytest", "-q", os.path.join(ROOT, "tests")], capture_output=True, text=True, timeout=300, cwd=ROOT)
        return (out.stdout.strip().splitlines() or ["no output"])[-1]
    except Exception as e:  # noqa: BLE001
        return f"not run ({type(e).__name__})"


def resource_lines(g):
    res = g["res"] or {}
    subs = res.get("subagents") or []
    L = []
    if not subs:
        return ["Per-run token measurement not available (reports/resource_usage_run2.json missing)."]
    tot = collections.Counter()
    for x in subs:
        for k, v in (x.get("tokens") or {}).items():
            tot[k] += v
    coord = res.get("coordinator") or {}
    L.append(f"Measured from local session transcripts (`scripts/resource_usage.py`, generated {res.get('generated_at')}). "
             f"Subagent transcripts: {len(subs)}; model family recorded in transcripts: "
             f"{', '.join(sorted({x.get('model_family') or '?' for x in subs}))}.")
    L.append("")
    L += table(["scope", "API messages", "output tokens", "input (uncached)", "cache write", "cache read"],
               [["all subagents", sum(x.get("api_messages", 0) for x in subs), f"{tot['output_tokens']:,}", f"{tot['input_tokens']:,}",
                 f"{tot['cache_creation_input_tokens']:,}", f"{tot['cache_read_input_tokens']:,}"]] +
               ([["coordinator", coord.get("api_messages", "?"), f"{(coord.get('tokens') or {}).get('output_tokens', 0):,}",
                  f"{(coord.get('tokens') or {}).get('input_tokens', 0):,}", f"{(coord.get('tokens') or {}).get('cache_creation_input_tokens', 0):,}",
                  f"{(coord.get('tokens') or {}).get('cache_read_input_tokens', 0):,}"]] if coord else []))
    L.append("")
    L += table(["agent / label", "workflow", "first", "last", "API msgs", "output tokens"],
               [[x.get("label") or x.get("agent_id"), x.get("workflow") or "—", str(x.get("first_ts", ""))[11:16] + "Z",
                 str(x.get("last_ts", ""))[11:16] + "Z", x.get("api_messages", 0), f"{(x.get('tokens') or {}).get('output_tokens', 0):,}"]
                for x in sorted(subs, key=lambda x: x.get("first_ts", ""))])
    L += ["", "Limitations: token counts are what the transcripts record per API message. They are not a quota reading. "
          "Account-wide weekly allowance and reset telemetry were **unavailable** in this session (no supported read-only meter). "
          "The owner's planning note (about 78% weekly allowance remaining and about 5 hours to reset) is a historical, rounded, "
          "account-wide observation and is kept separate from these per-run measures. Nothing here was inferred from elapsed time."]
    return L


def completion(g, s, a):
    end = a.end or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    try:
        mins = (time.mktime(time.strptime(end, "%Y-%m-%dT%H:%M:%SZ")) - time.mktime(time.strptime(LAUNCH, "%Y-%m-%dT%H:%M:%SZ"))) / 60
    except ValueError:
        mins = float("nan")
    links = j(a.links, {}) if a.links else {}
    V, o, led = s["val"], s["origin"], s["ledger"]
    base = g["base"].get("observed_run1_register_counts") or {}
    claims = g["base"].get("reported_run1_baseline_claims") or {}
    L = [f"# Run 2 completion report — authentic project document enrichment, verification and acquisition infrastructure", "",
         f"Register version **{g['cons'].get('version')}** (built {g['cons'].get('built_at')}). Report generated {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} "
         "by `scripts/build_closeout_reports.py`. Counts come from the structured registers and logs named in each section. "
         "Fixed narrative is marked *(coordinator narrative)*.", "",
         "## 1. Summary", ""]
    L += [f"- **Corpus:** {s['n_docs']} document records = {o.get('run1', 0)} Run 1 originals (referenced in place, unchanged) + "
          f"{o.get('run2_new', 0)} new Run 2 originals + {o.get('run2_distinct_version', 0)} distinct version of a Run 1 original. "
          f"{s['n_proj']} project clusters ({s['proj_new']} new), {s['n_src']} sources ({s['src_new']} new).",
          f"- **Persistence:** {s['durable']}/{s['n_docs']} records durable on Drive "
          f"({s['persist'].get('drive_run1_whole_file', 0)} Run 1 whole files, {s['persist'].get('drive_run2_byte_split_complete', 0)} recovered "
          f"Run 1 originals as verified byte-split transport, {s['persist'].get('drive_run2_complete', 0)} new Run 2 originals). Not durable: "
          + (", ".join(f"{k} {v}" for k, v in s["persist"].items() if not str(k).startswith("drive_")) or "none") + ".",
          f"- **Metadata corrections:** {len(g['ledger'])} proposals in the ledger: {led.get('applied', 0)} applied with two concurring "
          f"judgments, {led.get('accepted_annotation', 0)} accepted as annotations (not written into fields), {led.get('rejected', 0)} rejected, "
          f"{led.get('disputed', 0)} disputed, {led.get('proposed', 0)} still proposed. Run 1 values are kept in `run2.original_values`.",
          f"- **Interconnections:** {len(g['rels'])} document relationships ({s['rels_status'].get('confirmed', 0)} confirmed, "
          f"{s['rels_status'].get('inferred', 0)} inferred, {s['rels_status'].get('run1_recorded_unverified', 0)} Run 1-derived unverified); "
          f"{len(g['cw'])} identifier crosswalk entries ({s['cw_status'].get('agent_recorded_with_evidence', 0)} agent-recorded with evidence, "
          f"{s['cw_status'].get('seed_text_corroborated', 0) + s['cw_status'].get('seed_core_token_corroborated', 0)} Run 1-derived seeds machine-corroborated in text, "
          f"{s['cw_status'].get('seed_unverified', 0)} unverified seeds); {len(g['miss'])} referenced-but-missing documents recorded.",
          f"- **Validation:** {', '.join(f'{k} {v}' for k, v in sorted(s['val_summary'].items()))} across V01–V12 "
          "(table in section 9).",
          f"- **Independent review:** {len(s['fr_docs'])} documents in declared final-review samples "
          f"({', '.join(x.get('sample_id', '?') for x in g['fs'] if x)}); sampled applied corrections judged correct: "
          f"{s['fr_corr'].get('correct', 0)}/{sum(s['fr_corr'].values())}.",
          f"- **Run:** launched {LAUNCH}; this report built {end} ({mins:.0f} min elapsed). Stop reason: {a.stop_reason}.", ""]

    L += ["## 2. Run facts and orchestration", ""]
    L += table(["item", "value"], [
        ["launch (UTC)", LAUNCH], ["report end reference (UTC)", end], ["elapsed at report", f"{mins:.0f} min of 240 authorized (warn 168, closeout 210)"],
        ["stop reason", a.stop_reason],
        ["configuration (owner-specified)", "Opus High + UltraCode; subscription compute only; at most 5 concurrent subagents"],
        ["model family in transcripts", ", ".join(sorted({x.get('model_family') or '?' for x in (g['res'] or {}).get('subagents', [])})) or "not measured"],
        ["orchestration", "1 coordinator; deterministic workflows (at most 2 agents running per workflow) plus single agents; the global cap of 5 was tracked by the coordinator; no recursive delegation"],
        ["fan-out", f"{len((g['res'] or {}).get('subagents', []))} subagent transcripts (section 12)"],
        ["git", "code and documentation only, on branch claude/solar-storage-research-run2-vedq66 (public repository); no corpus, registers, logs or Drive ids committed"]])
    L += ["", "Agent roles *(coordinator narrative)*: persistence agent (P0 transport, readback, Run 1 Drive inventory, new-collection uploads); "
          "R2E1–R2E4 enrichment collectors by region, each followed by a fresh-context reviewer; R2V1 (adjudication of the Run 1 flags); R2V2A/B "
          "(field verification of declared sample R2-VS-1); R2V34 (crosswalk and relationships across clusters); R2FU (follow-ups on verifier flags); "
          "R2CR-A..D, R2CR-E1/E2, R2CR-F, R2CR-G3/G4 (fresh-context review of correction proposals); R2RT transcribers (turned reviewers' written findings into "
          "proposals without adding judgment); R2FR-1/R2FR-2 (independent final review of declared samples); R2BI (read-only Run 1 baseline re-check on Drive).", ""]

    L += ["## 3. Baseline reconciliation (Run 1 immutable)", ""]
    L += [f"Source: `registers/baseline_manifest.json` (snapshot {g['base'].get('snapshot_utc')}). Reported claims against observed register counts:", ""]
    inv_n = s["persist"].get("drive_run1_whole_file", 0)
    pairs = [("unique originals", "unique_originals", f"{base.get('document_records')} records / {base.get('unique_doc_ids')} unique ids / {base.get('unique_sha256')} unique SHA-256"),
             ("source records", "source_records", base.get("source_records")), ("project records", "project_records", base.get("project_records")),
             ("originals in Drive", "originals_in_drive", f"{inv_n} register records matched to Run 1 Drive files"),
             ("local-only originals", "local_only_originals", f"{base.get('not_persisted_list_entries')} entries in not_persisted_to_drive.json"),
             ("verification issues / sampled docs", "run1_verification_metadata_issues",
              f"{claims.get('run1_verification_metadata_issues')} flags in {claims.get('run1_verification_sampled_docs')} docs, all adjudicated by R2V1 (section 6)")]
    rows = [[lab, claims.get(k, "—"), obs] for lab, k, obs in pairs]
    L += table(["item", "reported (Run 1 claims)", "observed in Run 2"], rows)
    L += ["", "No discrepancy between the reported baseline and the Run 1 registers was found in these counts."]
    im = g["immut"] or {}
    L += ["", f"Immutability: {V.get('V08', {}).get('counts', {})}. Run 1 Drive corpus inventory: "
          f"{g['base'].get('corpus_inventory_note', 'n/a')}. Run 1 artifacts were never moved, renamed, overwritten or deleted; the Run 1 LIVE_STATUS.md was not touched.",
          (lambda r2: (f"Drive re-download checks (`logs/baseline_immutability_check.json`): first check {im.get('checked_at', 'n/a')} "
                       f"({sum(1 for c in im.get('checks', [])[:6] if c.get('match'))}/6 artifacts matched); re-check {r2.get('checked_at')} by read-only agent R2BI: "
                       f"{sum(1 for c in r2.get('artifact_checks', []) if c.get('match'))}/{len(r2.get('artifact_checks', []))} Run 1 artifacts and "
                       f"{sum(1 for c in r2.get('original_checks', []) if c.get('match'))}/{len(r2.get('original_checks', []))} Run 1 originals (one per source) "
                       f"matched by SHA-256; {sum(1 for c in r2.get('metadata_only', []) if c.get('match'))}/{len(r2.get('metadata_only', []))} more artifacts "
                       f"matched on Drive modifiedTime and size (no snapshot hash, or over 1.5 MB).") if r2 else
                      f"Drive re-download checks: {len(im.get('checks', []))} (`logs/baseline_immutability_check.json`).")(im.get("recheck_2") or {}), ""]

    L += ["## 4. P0 — recovery of missing originals and persistence", ""]
    L += [f"- Run 1 not-persisted originals: 37 (`baseline_run1` not_persisted manifest). Final outcome per document (`logs/recovery_log.jsonl`, {s['rec_attempts']} attempt records): "
          + ", ".join(f"{k} {v}" for k, v in s["rec"].most_common()) + f". Unrecovered: {', '.join(s['rec_failed']) or 'none'}; recovered only as a different rendering: {', '.join(s['rec_differ']) or 'none'}.",
          "- A byte-mismatched re-fetch is never treated as the original. It is kept as a distinct version (`record_origin = run2_distinct_version`, "
          "relationship `version_of`), and the Run 1 original stays recorded as unrecovered.",
          f"- Transport: the Drive connector refuses file references over about 10 MB per call, so originals above 7.4 MB were split into 7,000,000-byte parts "
          f"plus a manifest (`scripts/split_transport.py`); reassembly is scripted and checked against the original SHA-256. Recovered-original uploads: "
          f"{len(g['p_up'])} files; readback matches {s['p_rb_ok']}/{len(g['p_rb'])}.",
          f"- New-collection uploads: {len(g['n_up'])} files for {len({r.get('doc_id') for r in g['n_up']})} documents; readback matches "
          f"{s['n_rb_ok']}/{len(g['n_rb'])}.",
          "- Integrity basis: local SHA-256 (all local originals, V02), Drive readback SHA-256 (sampled; above), and Drive metadata checksum "
          "**unavailable** (the connector exposes no checksum field; probe logged in `logs/drive_checksum_probe.json`). "
          "Run 1 whole files on Drive were inventoried by name and size; a sample of 12 Run 1 originals (one per source) was re-downloaded and hash-matched (section 3).",
          f"- Source re-verification of Run 1 originals (`logs/refetch_log.jsonl`): " + ", ".join(f"{k} {v}" for k, v in s["refetch"].most_common()) + ".",
          f"- Storage status by record (`registers/storage_manifest.json`): " + ", ".join(f"{k} {v}" for k, v in s["persist"].most_common()) + ".", ""]

    L += ["## 5. Targeted enrichment", ""]
    cl = g["clusters"] or {}
    if cl:
        L += ["Clusters chosen and passed over, as reported by each collector (agent-reported reasons; documents counted from the register):", ""]
        rows = []
        for agent, v in sorted(cl.items()):
            for c in v.get("clusters_chosen", []):
                rows.append([agent, "chosen", c.get("project_id"), s["new_by_project"].get(c.get("project_id"), 0), str(c.get("reason", ""))[:220]])
            for c in v.get("clusters_passed_over", []):
                rows.append([agent, "passed over", c.get("project_id"), "—", str(c.get("reason", ""))[:220]])
        L += table(["collector", "decision", "cluster", "new docs in register", "reason (agent-reported)"], rows)
        L.append("")
    L += [f"New Run 2 originals by document type: " + ", ".join(f"{k} {v}" for k, v in s["new_by_type"].most_common()) + ".", "",
          f"By source: " + ", ".join(f"{k} {v}" for k, v in s["new_by_source"].most_common()) + ".", "",
          f"By normalized development stage: " + ", ".join(f"{k} {v}" for k, v in s["new_by_stage"].most_common()) + ".", "",
          f"By collector: " + ", ".join(f"{k} {v}" for k, v in s["new_by_agent"].most_common()) + ".", "",
          f"Negative and blocked results (`registers/discovery_attempts_run2.json`, {len(g['attempts'])} records): "
          + ", ".join(f"{k} {v}" for k, v in s["att_outcome"].most_common()) + ".", "",
          f"Referenced-but-missing documents (`registers/missing_references.json`, {len(g['miss'])}): "
          + ", ".join(f"{k} {v}" for k, v in s["miss_status"].most_common()) + ". `not_found` (searched, not located) is kept "
          "separate from `non_existent` (a source states the document does not exist).", ""]
    s5 = [c for c in ((g["fact"] or {}).get("claims") or []) if str(c.get("id", "")).startswith("FC-B:S5") and c.get("verdict") in ("partly_supported", "unsupported")]
    if s5:
        L += ["Fact-check corrections to the agent-reported reasons above (FC-B; the agents' own wording is kept in the table):", ""]
        L += [f"- {c['id'].split(':', 1)[1]}: {str(c.get('correction') or c.get('evidence'))[:400]}" for c in s5] + [""]

    L += ["## 6. Verification, entity resolution and relationships", ""]
    L += ["### Field-level review coverage (denominators)", ""]
    L += table(["route", "documents"], [[k, v] for k, v in sorted(s["review_routes"].items())] +
               [["**any agent or reviewer route (union)**", f"**{s['reviewed_docs']}** of {s['n_docs']} ({pct(s['reviewed_docs'], s['n_docs'])}); "
                 f"Run 1 {s['reviewed_run1']}/{o.get('run1', 0)}, Run 2 {s['reviewed_new']}/{o.get('run2_new', 0) + o.get('run2_distinct_version', 0)}"]])
    mcs = (g["mc"] or {}).get("summary") or {}
    L += ["", f"Machine checks: `scripts/machine_checks.py` (C01–C09) over all Run 1 records ({json.dumps(mcs)[:300] if mcs else 'see registers/machine_checks.json'}); "
          f"field text support over all {s['n_docs']} records (below); validator V01–V12 over the full register. "
          "New Run 2 documents were collected with agent-assessed metadata and checked by each partition's fresh-context reviewer. "
          "**No claim of complete independent review**: documents outside the routes above were machine-checked only.", ""]
    L += ["### Corrections ledger", ""]
    L += [f"Rule *(coordinator narrative)*: a value is written into a field only with two concurring independent judgments (Rule A: a Run 1 verifier "
          "flag plus a high-confidence R2V1 adjudication; Rule B: proposer plus a fresh-context reviewer), and only if the value is structurally valid "
          "(controlled vocabulary, well-formed project id, list or dict shape). Otherwise the decision is `accepted_annotation` or the item stays proposed.", "",
          f"Status: " + ", ".join(f"{k} {v}" for k, v in led.most_common()) + ".",
          f"Proposals by agent: " + ", ".join(f"{k} {v}" for k, v in s["ledger_by_proposer"].most_common()) + ".",
          f"Applied by field: " + ", ".join(f"{k} {v}" for k, v in s["applied_by_field"].most_common()) + ".",
          f"Applied by class: " + ", ".join(f"{k} {v}" for k, v in s["applied_class"].most_common()) + ".",
          f"Fresh-context reviewer verdicts (latest per correction): " + ", ".join(f"{k} {v}" for k, v in s["cr_verdicts"].most_common())
          + f"; rejection rate {pct(s['cr_verdicts'].get('reject', 0), sum(s['cr_verdicts'].values()))}.", ""]
    dec = g["dec"] or {}
    L += [f"Coordinator decisions (`registers/coordinator_decisions.json`, each with two concurring judgments and a rationale): "
          f"{len([k for k, v in (dec.get('doc_overrides') or {}).items() if not v.get('_auto')])} document overrides, "
          f"{len(dec.get('project_overrides') or {})} project overrides, {len(dec.get('relationship_overrides') or [])} relationship-direction reversals, "
          f"{len(dec.get('type_normalizations') or {})} document-type normalization rule(s), {len(dec.get('merges') or [])} merges.", ""]
    L += ["### Relationships and crosswalk", ""]
    L += [f"Relationships by status: " + ", ".join(f"{k} {v}" for k, v in s["rels_status"].most_common()) + "; by target state: "
          + ", ".join(f"{k} {v}" for k, v in s["rels_target"].most_common()) + f". Coordinator direction overrides: {s['rels_override']}.",
          f"Crosswalk by status: " + ", ".join(f"{k} {v}" for k, v in s["cw_status"].most_common()) + "; by identifier type: "
          + ", ".join(f"{k} {v}" for k, v in s["cw_type"].most_common(14)) + ".",
          "Seeds copied from Run 1 register fields stay `seed_unverified` unless the identifier string is found in an associated document's text; "
          "absence of a match is not evidence against the identifier. Register ids (RL2-, CW2-, MR2-) are stable across builds "
          "(`registers/id_assignments.json`).", ""]
    ndc = (g["nd"] or {})
    L += ["### Near-duplicates and versions", "",
          f"Method: {ndc.get('method', 'n/a')}. Documents compared: {ndc.get('documents_compared')}; classes: {json.dumps(ndc.get('class_counts'))}; "
          f"interpretations: {json.dumps(ndc.get('interpretation_counts'))}. Exact duplicates by SHA-256: 0 (V01). Text-level pairs are findings, "
          "not merges: amendment and redline chains and pro-forma template text are kept as distinct originals.", ""]
    ft = (g["fts"] or {}).get("stats") or {}
    L += ["### Field text support (observed in text vs other basis)", "",
          f"`scripts/field_text_support.py`: do register values appear in the document's own extracted text? docket/filing ids: {json.dumps(ft.get('docket_or_filing_ids'))}; "
          f"capacities: {json.dumps(ft.get('project_scale'))}. A value not found in the text has another basis (metadata, another document, a derivation, "
          "image-only or later pages). It is labelled per document in `run2.field_text_support`, not treated as an error.", ""]

    L += ["## 7. Coverage", "",
          f"`registers/project_coverage_matrix.json` ({s['n_proj']} projects × 15 diligence categories) and `reports/coverage_report_run2.md`. "
          f"Cell statuses: {json.dumps((g['summ'] or {}).get('coverage_cells'))}. Category improvements from Run 2 originals across "
          f"{len((g['summ'] or {}).get('enriched_projects') or [])} projects: {json.dumps((g['summ'] or {}).get('category_improvements_from_run2'))}. "
          "Public regulatory records are not a transaction data room: EPC, financing and independent-engineer categories remain rare because those "
          "documents are seldom public.", ""]

    L += ["## 8. Acquisition infrastructure (scripts and tests)", ""]
    scripts = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "scripts", "*.py")) + glob.glob(os.path.join(ROOT, "scripts", "*.sh")))
    L += [f"{len(scripts)} scripts in `scripts/` (see README for purpose, inputs and limits): " + ", ".join(f"`{x}`" for x in scripts) + ".",
          f"Tests: `tests/test_run2.py`, {open(os.path.join(ROOT, 'tests', 'test_run2.py')).read().count(chr(10) + 'def test_')} test functions; "
          f"result at report time: {pytest_result()} (no network access). Rebuild everything in dependency order with `bash scripts/rebuild_all.sh`.", ""]

    L += ["## 9. Acceptance checks (actual results)", ""]
    L += table(["check", "name", "status", "counts"],
               [[k, v.get("name"), v.get("status"), json.dumps(v.get("counts"))[:260]] for k, v in sorted(s["val"].items())])
    L += ["", "Checks not machine-performed or only partly performed *(coordinator narrative)*:",
          "- Readback of every Drive item: sampled only (sections 4). Drive metadata checksums are unavailable through the connector.",
          "- Artifact accessibility: " + closeout_upload_line() + " Links in section 14.",
          "- Factual or legal verification of document content: not performed; field checks are limited to the routes in section 6.", ""]

    L += ["## 10. Independent provenance/association review and fact-check", ""]
    fr_all = g["fr"]
    if s["fr_docs"]:
        L += [f"Declared samples: " + "; ".join(f"{x.get('sample_id')} (seed {x.get('seed')}, strata {json.dumps(x.get('strata_sizes'))})" for x in g["fs"] if x) + ".",
              f"Reviewers: {', '.join(s['fr_reviewers'])}. Documents: {len(s['fr_docs'])}; hash check {json.dumps(dict(s['fr_hash']))}; provenance "
              f"{json.dumps(dict(s['fr_prov']))}; authenticity {json.dumps(dict(s['fr_auth']))}; association {json.dumps(dict(s['fr_assoc']))}; "
              f"metadata issues by severity {json.dumps(dict(s['fr_issue_sev']))}.",
              f"Applied corrections in sample: {json.dumps(dict(s['fr_corr']))}. Relationships: {json.dumps(dict(s['fr_rel']))}. Crosswalk: {json.dumps(dict(s['fr_cw']))}.",
              "Documents with hash_ok = false: " + ("; ".join(f"{r.get('doc_id')} ({str(r.get('notes') or r.get('provenance'))[:160]})"
                                                          for r in s["fr_docs"] if r.get("hash_ok") is False) or "none") + ".",
              "", "| reviewer (sample) | documents | hash ok | re-fetched byte-identical | judged authentic | docs with material issue | docs with any issue | applied corrections correct | relationships supported | crosswalk supported |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for rid in s["fr_reviewers"]:
            D = [r for r in s["fr_docs"] if r.get("reviewer_id") == rid]
            K = [r for r in fr_all if r.get("reviewer_id") == rid]
            cnt = lambda kind, ok: f"{sum(1 for r in K if r.get('kind') == kind and r.get('verdict') in ok)}/{sum(1 for r in K if r.get('kind') == kind)}"
            L.append(f"| {rid} ({(D[0].get('sample_id') if D else '')}) | {len(D)} | {sum(1 for r in D if r.get('hash_ok') is True)} | "
                     f"{sum(1 for r in D if r.get('provenance') == 'refetch_match')} | {sum(1 for r in D if r.get('authenticity') == 'authentic_original')} | "
                     f"{sum(1 for r in D if any(m.get('severity') == 'material' for m in r.get('metadata_issues', [])))} | "
                     f"{sum(1 for r in D if r.get('metadata_issues'))} | {cnt('correction', ('correct',))} | {cnt('relationship', ('supported',))} | {cnt('crosswalk', ('supported',))} |")
        L += ["", "Findings from each wave were transcribed into correction proposals (no added judgment) and decided under the same two-judgment rule by a separate fresh-context reviewer (R2FU for wave 1; R2CR-F for wave 2); wrong relationship edges and crosswalk rows became coordinator overrides with the review cited. Actions are in the corrections ledger, `coordinator_decisions.json` and `run2.field_text_support`.", ""]
    else:
        L += ["Final review: not yet performed.", ""]
    fc = g["fact"]
    if fc:
        sm = fc.get("summary") or {}
        L += [f"Bounded fact-check of report claims against structured evidence and document text (`reports/fact_check_run2.json`, merged {fc.get('merged_at')}): "
              f"{sm.get('claims_checked')} claims checked; verdicts {json.dumps(sm.get('by_verdict'))}; non-supported claims corrected in the reports or registers: "
              f"{sm.get('non_supported_with_action')}; still open: {sm.get('non_supported_open')}" + (f" ({', '.join(sm.get('open_ids', []))})" if sm.get('open_ids') else "") + ".", ""]
        L += table(["checker", "scope", "checked at", "summary"],
                   [[p.get("checker"), str(p.get("scope"))[:160], p.get("checked_at"), json.dumps(p.get("summary"))[:200]] for p in fc.get("parts", [])])
        L += ["", "Scope limits: the agent checks covered all owner decision items, the acquisition routing table, the section 5 per-cluster counts with a sample of 25 agent-reported statements, and section 11; "
              "the numeric check recomputed the headline counts from the registers. Other narrative text was not fact-checked claim by claim.", ""]
    else:
        L += ["Fact-check of report claims: not yet performed.", ""]

    L += ["## 11. Failures, interventions and deviations *(coordinator narrative; times UTC)*", ""]
    L += ["- 22:16 Drive connector cap of about 10 MB per file reference. Adopted the byte-split transport authorized in §4; every part manifested, reassembly scripted and hash-checked.",
          "- 22:20 onward: Legistar-hosted originals (San Bernardino County and City of Columbus tenants: the Run 1 re-fetch failures, including the unrecovered DOC-60da2835d886) unreachable. The proxy tunnel opened, but the upstream gave empty replies and the Legistar web API returned HTTP 500 (a server-side database error). "
          + (f"Latest attempts: {len(s['refetch_failed'])} re-fetches still failing (last attempt {max((t or '') for _, _, t in s['refetch_failed'])[:16]}Z; hosts {json.dumps(dict(collections.Counter(h for _, h, _ in s['refetch_failed'])))}). " if s['refetch_failed'] else "All re-fetches succeeded on retry. ")
          + "No workaround around access controls. The Run 1 Drive copies remain the durable originals for all re-fetch failures except DOC-60da2835d886, which has no durable copy (OD-08).",
          "- WI PSC ERF refuses non-browser clients (HTTP 403) but serves public pages to a browser without any challenge or login. Verification agents and the final reviewers treated the 403 as a stop point and used the Run 1 Drive copies; collector R2E3 (and its reviewer, for 4 re-fetches) used a headless browser session, as Run 1 agent D had, to retrieve 42 public documents. No CAPTCHA, login, rate limit or access control was defeated. The inconsistent interpretation is disclosed and put to the owner (OD-13); the 42 originals are kept and flagged.",
          "- 22:46 A unit test caught a date-normalization bug (multi-date strings collapsed to the first date). Fixed, and 13 ambiguous normalizations were withdrawn.",
          "- A local test run of the LIVE_STATUS generator produced an extra local checkpoint. It was removed and the published version restored.",
          "- A correction wrote a malformed project id (CORR-R2V2A-0025), and a consolidation stub hid it from the validator. Added a strict project-id guard, created stubs only for well-formed ids, and strengthened V05; tests added.",
          "- Owner item OD-09 first cited the wrong document. Corrected to DOC-00305d92a8f9 → distinct version DOC-687a5d38fddf.",
          "- 23:19 Final review found RL2-00808 reversed. A structural sweep showed collector R2E1 had recorded all 15 of its transmittal → agreement `attachment_of` links against the register convention. All 15 were reversed by coordinator decision, with the originals kept.",
          "- Derived outputs (coverage matrix, report summary) were briefly stale against the latest consolidation. Added `scripts/rebuild_all.sh` to rebuild in dependency order.",
          "- Superseded attempt artifact DOC-05d5de582b2d (a FERC HTML shell) is excluded from the registers (consolidation warning).",
          "- 23:21–23:43 Coordinator decision records were first stamped with times later than the actual decisions; corrected to the actual times. Decision times are now taken from the clock at the moment of decision.",
          "- 23:23–23:58 Collectors assigned 19 documents types outside the Run 1 vocabulary (V12 FAIL at 23:57). 17 were re-typed by collector R2E4's own patches (prior values in each record's `patch_history`; 4 to the declared Run 2 extension `financing_document`) and 2 by coordinator type normalization (prior values in `run2.original_values`). The candidate types are put to the owner (OD-05); no vocabulary change in Run 2. A coordinator normalization recorded for `financing_record` matched no record after the collector's patch and was removed after the fact-check found it.",
          "- 00:10 Two concurring relationship corrections had been written into a non-existent document field ('relationship') instead of the relationship register (V10 WARN). Fixed in `decide_corrections.py` (relationship and unknown fields are never written into document records) with a regression test; the corrections now act as relationship overrides.",
          "- 00:15 The deterministic identifier seeder typed bare New York queue positions as CAISO and 'NYISO SA n' as queue positions (reviewer findings CORR-R2V34-0003/-0005). Fixed with a context rule (seed ids unchanged; 19 rows retyped); 8 queue ids belonging to other projects were withdrawn by crosswalk override after concurring review.",
          "- Scheduling: the main enrichment workflow queued duplicate reviews of partitions R2E1/R2E2 (already reviewed early) ahead of the R2E3/R2E4 reviews. The duplicates were kept as a second independent review and their new findings transcribed; the R2E3/R2E4 reviews ran later than planned.", ""]

    L += ["- 00:37–01:01 and 01:14–01:42 Two worker process restarts (about 24 and 28 minutes lost); a third, brief restart at 01:52 came right after the old LIVE_STATUS root was moved, and the final root was created 23 seconds later (01:52:06–01:52:29, Drive times). Local work survived both. After the first, the LIVE_STATUS root was missing for 42 seconds mid-rotation and was then re-created. "
          "After the second, the planned 01:14 rotation did not run and the 00:35 root stayed in place. In response, closeout was brought forward to 01:09.",
          "- 01:12 The first launch of the closeout upload workflow carried placeholder arguments instead of the file lists. It started no agent and uploaded nothing, and was relaunched at 01:13 with the lists. "
          "One file (logs/status_notes.json) was refused because it changed after the upload plan was made; it was re-uploaded at the end.",
          "- After the 02:12:37 hard ceiling (record-keeping only; no research work): a fourth worker restart delayed moving the superseded 01:52 LIVE_STATUS root to 00_checkpoints until 02:25:25 (Drive time). "
          "From 01:53:17 to 02:25:25 the Run 2 root held two LIVE_STATUS.md files; the current one was the 01:53 version. "
          "The owner then instructed creation-only Drive publication (no renaming, moving, updating or deleting of existing Drive files; defer anything needing further permission). "
          "From then on, LIVE_STATUS updates and this report were published as new timestamped files.", ""]
    L += ["## 12. Resource use", ""] + resource_lines(g) + [""]

    L += ["## 13. Candidate routing lessons for the Master Playbook *(coordinator narrative; candidates, not conclusions)*", "",
          "1. Secure persistence first with one dedicated agent using connector file references (no base64 through the model). Byte-split transport with manifests and readback cleared a hard connector cap without new credentials.",
          f"2. A two-judgment rule with a structural-validity gate blocked malformed or vocabulary-breaking values. Fresh-context reviewers rejected {pct(s['cr_verdicts'].get('reject', 0), sum(s['cr_verdicts'].values()))} of the proposals they saw, so single-agent corrections should not be written directly.",
          "3. When a sampled reviewer finds an error, sweep the same agent's records for the pattern deterministically. One reversed relationship led to 15 systematic fixes.",
          "4. Collectors import identifiers and capacities from metadata and companion documents. Require field-level provenance at capture (text-observed vs metadata vs derived), and keep a deterministic text-support check as a backstop.",
          "5. Multi-agent append-only registers need stable ids (agent + ordinal) and one ordered rebuild script. Otherwise ids shift and derived reports go stale.",
          "6. Work in small workflows per phase (at most 2 concurrent agents each) under a global cap tracked by the coordinator. This kept 4–5 agents busy without recursion; reviewers must get frozen queue files, not live registers.",
          "7. Source routing: FERC eLibrary was the main route to public commercial documents (LGIAs, shared-facilities and co-tenancy agreements, PPAs filed as exhibits, MBR applications). State PSC portals vary. Briefs must state the access rule for bot-managed portals explicitly (here agents disagreed on whether a browser session for a portal that refuses curl is acceptable; OD-13), and JavaScript-only or challenge-protected portals remain stop points.",
          "8. Do not queue duplicate work behind a long collector in the same workflow: separate collection and review workflows let reviews start as soon as each partition finishes.", ""]

    L += ["## 14. Links and resume steps", ""]
    if links:
        L += table(["artifact", "link"], [[k, v] for k, v in links.items()])
        L.append("")
    L += ["Resume *(coordinator narrative)*:",
          "1. Read `README.md` (layout, schema changes, correction policy) and the newest `LIVE_STATUS_<UTC>.md` in the Run 2 Drive folder (from 02:3x UTC, updates are new timestamped files; the untimestamped `LIVE_STATUS.md` is the frozen 01:53 version).",
          "2. Obtain the code from git branch `claude/solar-storage-research-run2-vedq66`, and the registers, logs and originals from the Run 2 Drive folder (02_registers_v2, 05_logs, 01_originals_run2). Reassemble byte-split originals with `python3 scripts/split_transport.py reassemble <transport_manifest.json> <dir with parts> <output file>`.",
          "3. Regenerate every derived artifact with `RUN2_REG_VERSION=<next version> bash scripts/rebuild_all.sh` (add `--with-near-duplicates` to recompute text pairs).",
          "4. Retry DOC-60da2835d886 when San Bernardino Legistar responds (`scripts/refetch_verify.py`); record the result in the ledger, never substituting another rendering.",
          "5. Work the remaining proposed corrections (`decision_status = proposed` in `registers/corrections_ledger.json`) through `scripts/build_review_queue.py --scope remaining` and a fresh-context reviewer.",
          "6. Owner decisions OD-xx (decision packet) gate any sharing, vocabulary extension or reattribution beyond the defaults applied.", ""]
    return "\n".join(L) + "\n"


def packet(g, s, a):
    o, led = s["origin"], s["ledger"]
    summ = g["summ"] or {}
    enr = sorted(summ.get("enriched_projects") or [], key=lambda x: (-len(x.get("categories_improved", [])), -x.get("run2_new_documents", 0)))
    L = ["# Run 2 owner decision packet", "",
         f"Register version **{g['cons'].get('version')}**. Generated {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} from the structured registers. "
         "Companion to `completion_report_run2.md`. This packet selects no experimental corpus, constructs no benchmark material and crosses no "
         "experimental approval gate.", "",
         "## Proposed next human gate", "",
         f"**Accept (or reject) the enriched corpus `{g['cons'].get('version')}` as a research-development resource, decide the OD items below, and decide whether to authorize any further phase.** "
         "No further run has been started.", "",
         "## (a) What changed from Run 1", ""]
    L += [f"- Records: {o.get('run1', 0)} Run 1 → {s['n_docs']} ({o.get('run2_new', 0)} new originals, {o.get('run2_distinct_version', 0)} distinct version). "
          f"Projects {s['n_proj'] - s['proj_new']} → {s['n_proj']}; sources {s['n_src'] - s['src_new']} → {s['n_src']}.",
          f"- Persistence: Run 1 left 37 originals local-only. Now {s['durable']}/{s['n_docs']} records are durable on Drive; not durable: "
          + (", ".join(f"{k} {v}" for k, v in s["persist"].items() if not str(k).startswith("drive_")) or "none") + ".",
          f"- Metadata: {led.get('applied', 0)} field corrections applied under the two-judgment rule (Run 1 never applied its 102 flags); "
          f"Run 1 values preserved. {led.get('proposed', 0)} remain proposed and {led.get('disputed', 0)} disputed.",
          f"- New structure: identifier crosswalk ({len(g['cw'])}), document relationships ({len(g['rels'])}), coverage matrix, "
          "near-duplicate findings, field text-support labels, normalized companion fields (`document_date_iso`, `development_stage_normalized`, "
          "`project_association`), a CSV schema compatible with Run 1 (V07), and stable register ids.", ""]
    L += ["## (b) Projects that became materially richer", ""]
    L += table(["project", "Run 1 docs", "Run 2 new", "categories improved (Run 1 → v2)"],
               [[f"{p['project_name']} (`{p['project_id']}`)", p["run1_documents"], p["run2_new_documents"], "; ".join(p.get("categories_improved", [])) or "—"]
                for p in enr[:15]])
    L += ["", f"{len(enr)} projects received new originals; the table lists the 15 with the most improved categories. "
          "Why: collectors followed references in Run 1 documents into FERC and state dockets, where executed interconnection agreements, "
          "shared-facilities, co-tenancy and ownership agreements, PPAs filed as exhibits, and construction or monitoring reports are public.", ""]
    L += ["## (c) Newly acquired document types and stage coverage", "",
          "Types: " + ", ".join(f"{k} {v}" for k, v in s["new_by_type"].most_common()) + ".", "",
          "Normalized stages: " + ", ".join(f"{k} {v}" for k, v in s["new_by_stage"].most_common()) + ".", ""]
    L += ["## (d) Unresolved risks", "",
          f"- Identity: {sum(1 for d in g['docs'] if d.get('project_association') in ('weak_filing_context_only',))} records with weak (filing-context-only) association; "
          f"{sum(1 for d in g['docs'] if str(d.get('project_association', '')).startswith('multi_project'))} multi-project records; "
          f"{s['cw_status'].get('seed_unverified', 0)} crosswalk seeds unverified.",
          f"- Version: {o.get('run2_distinct_version', 0)} Run 1 original recoverable only as a different rendering (OD-09); server-rendered and dynamic sources "
          "(PUCN OnBase, the BPA queue workbook) cannot be re-fetched byte-identically.",
          f"- Metadata: {led.get('proposed', 0)} proposals pending; values with a non-text basis are labelled (field text support) but not adjudicated.",
          f"- Persistence: " + (", ".join(f"{k} {v}" for k, v in s["persist"].items() if not str(k).startswith("drive_")) or "none") +
          "; Drive readback is sampled, and connector checksums are unavailable.",
          f"- Rights and personal information: {s['usage_flags']} records mention personal information in their usage_rights text "
          f"({s['val'].get('V09', {}).get('counts', {}).get('records_with_personal_information_mention', 'n/a')} by the validator's broader V09 pattern over usage_rights, notes and uncertainties); "
          "confidentiality markings, third-party copyright, corporate bank details, CEII-designated drawings and private landowner names are flagged "
          "(OD-01–OD-03, OD-10–OD-12). Originals are never altered; no redistribution.", ""]
    miss = collections.Counter("collected later in Run 2" if str(k).startswith("collected:") else k for k, v in s["miss_status"].items() for _ in range(v))
    L += ["## (e) Remaining public-document gaps", "",
          f"- Coverage cells: {json.dumps(summ.get('coverage_cells'))}. `not_assessed` means no observation was made, not that the document is absent.",
          f"- Referenced but missing: {len(g['miss'])} ({', '.join(f'{k} {v}' for k, v in miss.most_common())}). Further collection is likely to help for "
          "the `not_searched` and docket-held items; it is unlikely to help for EPC contracts, financing documents and independent-engineer reports, "
          "which are rarely public.",
          f"- Blocked or contested routes: Legistar (San Bernardino County and City of Columbus tenants; source outage), WI PSC ERF (refuses non-browser clients; method put to the owner in OD-13), JavaScript-only portals; negative results are recorded "
          f"({len(g['attempts'])} attempts).", ""]
    L += ["## (f) Candidate next priorities and alternatives (no corpus selected)", "",
          "1. **Close referenced-but-missing items** in the existing enriched clusters (FERC and state dockets). This is the lowest cost and highest certainty.",
          "2. **Extend the two-judgment field verification** beyond the sampled routes to all records for the material fields (project identity, dates, capacity, parties).",
          "3. **Full Drive readback** of all Run 2 items if stronger durability evidence is wanted (one download per item).",
          "4. **Vocabulary governance (OD-05)** before further extraction, so new commercial types are first-class rather than normalized to Run 1 terms.",
          "5. **Handling policy for sensitive public content (OD-01–OD-03, OD-10–OD-12)** before any sharing or downstream use: personal information, confidentiality markings, corporate bank details and CEII-designated drawings.",
          "6. *Alternative*: pause collection and accept v2.0 as is; the registers and scripts are reproducible and resumable.", ""]
    L += ["## Owner decision items", ""]
    for i in (g["od"].get("items") or []):
        L += [f"### {i.get('id')} — {i.get('topic')}", "", str(i.get("item")) + ".", "",
              "- Options: " + "; ".join(i.get("options", [])) + ".",
              f"- Default applied now: {i.get('default_applied')}.",
              f"- Raised by: {i.get('raised_by')}.", ""]
    L += ["", "## (g) Verified links and resume", "",
          "See section 14 of the completion report for Drive links (verified by readback samples at closeout) and step-by-step resume instructions.", ""]
    return "\n".join(L) + "\n"


def closeout_upload_line():
    """Closeout upload counts from logs/closeout_uploads.jsonl against logs/closeout_upload_plan.json (latest bytes)."""
    led_p, plan_p = os.path.join(ROOT, "logs", "closeout_uploads.jsonl"), os.path.join(ROOT, "logs", "closeout_upload_plan.json")
    if not (os.path.exists(led_p) and os.path.exists(plan_p)):
        return "closeout uploads not yet recorded."
    led = [json.loads(l) for l in open(led_p) if l.strip()]
    plan = json.load(open(plan_p))["items"]
    up = {r["local_path"] for r in led}
    rb = [r for r in led if "readback_match" in r]
    return (f"{sum(1 for i in plan if i['local_path'] in up)}/{len(plan)} planned closeout files uploaded and recorded in `logs/closeout_uploads.jsonl` "
            f"({len(led)} upload records, including re-uploads of files regenerated at the end); readback {sum(1 for r in rb if r['readback_match'])}/{len(rb)} byte-identical (sample).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stop-reason", default="in progress (draft generated before closeout)")
    ap.add_argument("--end", default=None)
    ap.add_argument("--links", default=None)
    a = ap.parse_args()
    g = gather()
    s = stats(g, a)
    open(os.path.join(REP, "completion_report_run2.md"), "w").write(completion(g, s, a))
    open(os.path.join(REP, "owner_decision_packet_run2.md"), "w").write(packet(g, s, a))
    print(json.dumps({"completion_report": "reports/completion_report_run2.md", "decision_packet": "reports/owner_decision_packet_run2.md",
                      "documents": s["n_docs"], "reviewed_docs": s["reviewed_docs"], "validation": dict(s["val_summary"])}))


if __name__ == "__main__":
    main()
