#!/usr/bin/env python3
"""Run 2 resource accounting from local agent transcripts -> reports/resource_usage_run2.json

Counts per subagent (deduplicated by API message id): input, cache-creation, cache-read and output tokens, turns,
tool calls by tool name, first/last timestamp. Account-level allowance telemetry is NOT available to the run; the
owner-reported starting figure is recorded as a historical, account-wide value only.

Usage: python3 resource_usage.py <session transcript dir> [--coordinator <main transcript .jsonl>]
"""
import argparse
import collections
import glob
import json
import os
import re
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def family(m):
    m = (m or "").lower()
    for f in ("opus", "sonnet", "haiku", "fable"):
        if f in m:
            return f
    return "unknown"


def scan(path):
    seen = {}
    tools = collections.Counter()
    first = last = None
    fam = collections.Counter()
    for line in open(path, errors="replace"):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        ts = r.get("timestamp")
        if ts:
            first = first or ts
            last = ts
        if r.get("type") != "assistant":
            continue
        msg = r.get("message") or {}
        mid = msg.get("id") or r.get("uuid")
        u = msg.get("usage")
        if u:
            seen[mid] = u
        fam[family(msg.get("model"))] += 1
        for c in msg.get("content") or []:
            if isinstance(c, dict) and c.get("type") == "tool_use":
                tools[re.sub(r"^mcp__([^_]+(?:_[^_]+)*)__", r"mcp:\1:", c.get("name", ""))] += 1
    tot = collections.Counter()
    for u in seen.values():
        for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"):
            tot[k] += int(u.get(k) or 0)
    return {"api_messages": len(seen), "tokens": dict(tot), "tool_calls": dict(tools.most_common()),
            "model_family": fam.most_common(1)[0][0] if fam else "unknown", "first_ts": first, "last_ts": last}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcripts")
    ap.add_argument("--coordinator")
    a = ap.parse_args()
    agents = []
    for p in sorted(glob.glob(os.path.join(a.transcripts, "subagents", "**", "agent-*.jsonl"), recursive=True)):
        meta = {}
        mp = p.replace(".jsonl", ".meta.json")
        if os.path.exists(mp):
            try:
                meta = json.load(open(mp))
            except json.JSONDecodeError:
                pass
        wf = os.path.basename(os.path.dirname(p)) if "/workflows/" in p else None
        label = None
        if wf:
            for line in open(os.path.join(os.path.dirname(p), "journal.jsonl")):
                j = json.loads(line)
                if j.get("agentId") and j["agentId"] in p and j.get("label"):
                    label = j["label"]
        s = scan(p)
        s.update({"agent_id": os.path.basename(p)[6:-6], "workflow": wf, "label": label or meta.get("description")})
        agents.append(s)
    tot = collections.Counter()
    for s in agents:
        tot.update(s["tokens"])
    out = {"schema": "run2.resource_usage.v1", "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "subagents": agents, "subagent_count": len(agents), "subagent_token_totals": dict(tot),
           "account_allowance": {"telemetry_available": False,
                                 "owner_reported_at_assignment_prep": "about 78% weekly allowance remaining, about 5 h to reset (historical, account-wide)"}}
    if a.coordinator and os.path.exists(a.coordinator):
        out["coordinator"] = scan(a.coordinator)
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    with open(os.path.join(ROOT, "reports", "resource_usage_run2.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"subagents": len(agents), "subagent_token_totals": dict(tot),
                      "coordinator_tokens": out.get("coordinator", {}).get("tokens")}))


if __name__ == "__main__":
    main()
