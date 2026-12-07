#!/usr/bin/env python3
"""Generate LIVE_STATUS.md for Run 2 from observed local state (logs, agent working registers, plan files)
plus coordinator-maintained notes in logs/status_notes.json ({phase, milestones[], agents[], blockers[], next[]}).

  python3 live_status_r2.py            -> writes LIVE_STATUS.md and checkpoints/LIVE_STATUS_<UTC>.md (local)
Counts are derived from files at generation time; anything an agent has only reported is labelled as such.

Drive publication (owner instruction, 2026-12-07 02:2xZ): file creation only. Each update is published as a NEW file
titled LIVE_STATUS_<UTC>.md in the Run 2 root folder; the newest timestamp is current. Existing Drive files are never
renamed, moved, updated or deleted (the untimestamped LIVE_STATUS.md created at 01:53Z is frozen). Record each upload
with scripts/log_upload.py and point logs/live_status_pointer.json at the newest file.
"""
import collections
import glob
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAUNCH = "2026-12-06T22:12:37Z"
LAUNCH_EPOCH = 1796595157
CEIL_MIN, CLOSE_MIN, WARN_MIN = 240, 210, 168


def jl(p):
    if not os.path.exists(p):
        return []
    out = []
    for line in open(p, encoding="utf-8"):
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def main():
    now = time.time()
    el = (now - LAUNCH_EPOCH) / 60
    ts = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(now))
    notes = json.load(open(os.path.join(ROOT, "logs", "status_notes.json"))) if os.path.exists(
        os.path.join(ROOT, "logs", "status_notes.json")) else {}
    rec = {}
    for r in jl(os.path.join(ROOT, "logs", "recovery_log.jsonl")):
        if r.get("status") in ("recovered_exact", "bytes_differ", "failed"):
            if rec.get(r["doc_id"]) != "recovered_exact":
                rec[r["doc_id"]] = r["status"]
    rc = collections.Counter(rec.values())
    plan = jl(os.path.join(ROOT, "logs", "persistence_plan.jsonl"))
    upl = {r["file"] for r in jl(os.path.join(ROOT, "logs", "persistence_uploads.jsonl"))}
    up_docs = collections.defaultdict(lambda: [0, 0])
    for p in plan:
        up_docs[p["doc_id"]][1] += 1
        if p["file"] in upl:
            up_docs[p["doc_id"]][0] += 1
    complete_docs = sum(1 for v in up_docs.values() if v[0] == v[1])
    rb = jl(os.path.join(ROOT, "logs", "persistence_readback.jsonl"))
    rf = collections.Counter()
    for r in jl(os.path.join(ROOT, "logs", "refetch_log.jsonl")):
        rf[r.get("status")] += 1
    agents = collections.defaultdict(collections.Counter)
    for p in glob.glob(os.path.join(ROOT, "shared", "agents", "*", "*.jsonl")):
        a = os.path.basename(os.path.dirname(p))
        agents[a][os.path.basename(p).replace(".jsonl", "")] += len(jl(p))
    new_docs = sum(c["documents"] for c in agents.values())
    reviews = sum(len(jl(p)) for p in glob.glob(os.path.join(ROOT, "shared", "reviews", "*.jsonl")))
    L = []
    L.append("# LIVE_STATUS — Run 2: Authentic Project Document Enrichment, Verification & Acquisition Infrastructure\n")
    L.append(f"**Updated:** {ts} · **Launch:** {LAUNCH} · **Elapsed:** {el:.0f} of {CEIL_MIN} min "
             f"(warn {WARN_MIN}, closeout trigger {CLOSE_MIN}) · **Phase:** {notes.get('phase', 'n/a')}\n")
    L.append("_Rolling status for remote inspection; not an approval gate. Counts below are derived from local logs/registers at "
             "generation time; agent-reported items are labelled. Run 1 artifacts are untouched (referenced in place)._\n")
    L.append("## P0 persistence (observed)\n")
    L.append(f"- Run 1 not-persisted originals: 37. Re-fetch outcome: recovered byte-exact **{rc.get('recovered_exact', 0)}**, "
             f"bytes differ (kept as distinct version) **{rc.get('bytes_differ', 0)}**, failed **{rc.get('failed', 0)}**.")
    L.append(f"- Byte-split transport to Drive (10 MB/call connector cap): planned files {len(plan)}, uploaded {len(upl & {p['file'] for p in plan})}; "
             f"documents fully uploaded {complete_docs}/{len(up_docs)}; readback checks {len(rb)} (matches {sum(1 for r in rb if r.get('match'))}).")
    L.append(f"- Source re-verification of Run 1 originals (re-fetch + SHA-256): " + ", ".join(f"{k} {v}" for k, v in rf.most_common()) + "\n")
    L.append("## Enrichment / verification records (observed in working registers)\n")
    L.append(f"- New Run 2 originals stored: **{new_docs}**; independent review verdict lines: {reviews}")
    if agents:
        L.append("\n| agent | docs | relationships | crosswalk | missing refs | corrections | attempts | sources | projects |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for a in sorted(agents):
            c = agents[a]
            L.append(f"| {a} | {c['documents']} | {c['relationships']} | {c['crosswalk']} | {c['missing_references']} | "
                     f"{c['corrections']} | {c['attempts']} | {c['sources']} | {c['projects']} |")
    L.append("")
    for key, title in (("agents", "Agent progress (coordinator view)"), ("milestones", "Milestones"),
                       ("verified_vs_provisional", "Verified vs provisional"), ("blockers", "Blockers / decisions deferred"),
                       ("next", "Next work")):
        if notes.get(key):
            L.append(f"## {title}\n")
            for x in notes[key]:
                L.append(f"- {x}")
            L.append("")
    L.append("## Telemetry\n")
    L.append("- Account-wide weekly usage/reset: **unavailable** (no supported read-only usage meter in this session). "
             "Owner-reported at planning: ~78% weekly allowance remaining, ~5 h to reset (historical, rounded, account-wide).")
    L.append("- Per-run usage: subagent token counts will be measured from local transcripts at closeout; workflow output-token "
             "counter (budget.spent) recorded when workflows return. Not inferred from elapsed time.\n")
    L.append("## Locations\n")
    with open(os.path.join(ROOT, "config", "drive_ids.json")) as f:  # git-ignored: private Drive folder ids
        cfg = json.load(f)
    L.append("- Drive Run 2 folder: https://drive.google.com/drive/folders/" + cfg["run2_root"])
    L.append("- Run 1 (immutable baseline): https://drive.google.com/drive/folders/" + cfg["run1_root"])
    txt = "\n".join(L) + "\n"
    open(os.path.join(ROOT, "LIVE_STATUS.md"), "w").write(txt)
    os.makedirs(os.path.join(ROOT, "checkpoints"), exist_ok=True)
    cp = os.path.join(ROOT, "checkpoints", f"LIVE_STATUS_{time.strftime('%Y-%m-%dT%H%MZ', time.gmtime(now))}.md")
    open(cp, "w").write(txt)
    print(cp)


if __name__ == "__main__":
    main()
