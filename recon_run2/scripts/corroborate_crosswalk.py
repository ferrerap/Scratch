#!/usr/bin/env python3
"""Deterministic text corroboration of identifier-crosswalk seeds -> registers/crosswalk_text_corroboration.json

For every seed in registers/crosswalk_seed.jsonl (identifiers copied from Run 1 register fields, UNVERIFIED), search
the extracted text of the documents associated with the same entity (project) in document_register_v2.json for the
identifier string, tolerant only of spacing/hyphen/case variation. A hit upgrades the seed to 'seed_text_corroborated'
(machine evidence: document id + snippet). No hit leaves it 'seed_unverified' (absence of a string match is not
evidence against the identifier). If the full value does not match, the most specific digit-bearing token (>= 5
alphanumerics, e.g. 'P201700679' from 'San Bernardino County CUP P201700679') is tried and a hit is labelled the weaker
'seed_core_token_corroborated' with the matched token. Values shorter than 4 alphanumeric characters are not matched (too ambiguous).

Text basis: text_cache/<DOC>.txt (pdftotext -layout of the first 60 pages, or markup-stripped HTML/XML/text), created
on demand by near_duplicates.extract() from local byte-verified copies.

Usage: python3 corroborate_crosswalk.py
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
R = os.path.join(ROOT, "registers")
sys.path.insert(0, HERE)
import near_duplicates as nd  # noqa: E402


def pattern(value):
    v = str(value).strip()
    core = re.sub(r"[^A-Za-z0-9]", "", v)
    if len(core) < 4:
        return None
    toks = [re.escape(t) for t in re.split(r"[\s\-–_./]+", v) if t]
    body = r"[\s\-–_./]*".join(toks)
    return re.compile(r"(?<![A-Za-z0-9])" + body + r"(?![A-Za-z0-9])", re.I)


def main():
    seeds = [json.loads(l) for l in open(os.path.join(R, "crosswalk_seed.jsonl")) if l.strip()]
    with open(os.path.join(R, "document_register_v2.json")) as f:
        docs = json.load(f)
    by_proj = collections.defaultdict(list)
    for d in docs:
        by_proj[d.get("project_id")].append(d)
    text = {}

    def get_text(d):
        if d["doc_id"] not in text:
            p = nd.local_file(d) or (os.path.join(ROOT, d["run2"]["storage"]["local_path"])
                                     if d.get("run2", {}).get("storage", {}).get("local_path") else None)
            text[d["doc_id"]] = nd.extract(d, p) if p and os.path.exists(p) else ""
        return text[d["doc_id"]]

    out, stats = {}, collections.Counter()
    for s in seeds:
        rx = pattern(s.get("identifier_value", ""))
        if rx is None:
            out[s["seed_id"]] = {"status": "seed_unverified", "reason": "value_too_short_to_match"}
            stats["too_short"] += 1
            continue
        pool = by_proj.get(s.get("entity_id"), [])
        if s.get("source_doc_id"):
            pool = [d for d in docs if d["doc_id"] == s["source_doc_id"]] + pool
        hits = []
        for d in pool:
            t = get_text(d)
            m = rx.search(t) if t else None
            if m:
                a, b = max(0, m.start() - 80), min(len(t), m.end() + 80)
                hits.append({"doc_id": d["doc_id"], "snippet": re.sub(r"\s+", " ", t[a:b]).strip()})
        tok = None
        if not hits:  # weaker fallback: most specific digit-bearing token (>=5 alphanumerics), word-bounded
            cands = sorted((t for t in re.findall(r"[A-Za-z0-9][A-Za-z0-9\-]*[0-9][A-Za-z0-9\-]*", str(s.get("identifier_value", "")).split("(")[0])
                            if len(re.sub(r"[^A-Za-z0-9]", "", t)) >= 5), key=len, reverse=True)
            if cands:
                tok = cands[0]
                trx = pattern(tok)
                for d in pool:
                    t = get_text(d)
                    m = trx.search(t) if t else None
                    if m:
                        a, b = max(0, m.start() - 80), min(len(t), m.end() + 80)
                        hits.append({"doc_id": d["doc_id"], "snippet": re.sub(r"\s+", " ", t[a:b]).strip()})
            if hits:
                out[s["seed_id"]] = {"status": "seed_core_token_corroborated", "matched_token": tok, "matched_documents": len(hits),
                                     "first_doc_id": hits[0]["doc_id"], "snippet": hits[0]["snippet"][:240],
                                     "other_doc_ids": [h["doc_id"] for h in hits[1:6]]}
                stats["core_token_corroborated"] += 1
                continue
        if hits:
            out[s["seed_id"]] = {"status": "seed_text_corroborated", "matched_documents": len(hits),
                                 "first_doc_id": hits[0]["doc_id"], "snippet": hits[0]["snippet"][:240],
                                 "other_doc_ids": [h["doc_id"] for h in hits[1:6]]}
            stats["corroborated"] += 1
        else:
            out[s["seed_id"]] = {"status": "seed_unverified", "reason": "no_string_match_in_associated_document_text",
                                 "documents_searched": len(pool), "documents_with_text": sum(1 for d in pool if text.get(d["doc_id"]))}
            stats["no_match"] += 1
    res = {"schema": "run2.crosswalk_text_corroboration.v1",
           "method": "case/spacing/hyphen-tolerant exact string match of the identifier value in extracted text of documents associated with the same entity",
           "text_basis": "text_cache (pdftotext -layout, first 60 pages; markup-stripped HTML/XML/text)", "stats": dict(stats), "seeds": out}
    with open(os.path.join(R, "crosswalk_text_corroboration.json"), "w") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print(json.dumps({"seeds": len(seeds), **stats}))


if __name__ == "__main__":
    main()
