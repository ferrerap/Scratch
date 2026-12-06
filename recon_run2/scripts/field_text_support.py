#!/usr/bin/env python3
"""Deterministic field text-support check -> registers/field_text_support.json

Question answered per document: do the register values of `docket_or_filing_ids` and `project_scale` actually appear
in the document's own extracted text, or were they taken from metadata (search hits, URLs, eLibrary fields), from
another document, or derived? This separates text-observed values from values with another basis, as the
assignment asks (observed text vs derived inference vs machine-computed vs unknown). It does NOT judge correctness:
a value missing from the text may still be right (assigned after filing, stated in a companion document, on a page
beyond the text basis, or in an image-only page).

Rules (transparent, no model judgment):
  docket_or_filing_ids  each entry -> its identifier-like tokens (digit-bearing, >= 5 alphanumerics, e.g. ER23-182-000,
                        24-05041, 14-035-86); the entry is `observed` if its most specific token matches the text with
                        case/spacing/hyphen tolerance (same matcher as corroborate_crosswalk.pattern).
  project_scale         every <number><unit> pair (MW, MWac, MWdc, MWh, kW, kWh, GW) -> `observed` if the same number
                        (commas optional, trailing .0 optional) is followed by the same unit family (MW|megawatt,
                        MWh|megawatt-hour, kW|kilowatt, ...) within the text.
Status per field: all_observed | partly_observed | none_observed | no_checkable_values | text_unavailable.
text_unavailable = no local copy or < 150 words of extractable text (scans, spreadsheets, archives).
Text basis: text_cache (pdftotext -layout of the first 60 PDF pages; markup-stripped HTML/XML/text); documents longer
than 60 pages are marked `beyond_text_basis` and a miss there is weaker still.

Usage: python3 field_text_support.py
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
from corroborate_crosswalk import pattern  # noqa: E402

UNIT_FAMILY = {"mwh": r"(?:MWh|MW-h|megawatt[\s-]*hours?)", "kwh": r"(?:kWh|kilowatt[\s-]*hours?)",
               "mw": r"(?:MW(?!h)|MWac|MWdc|MW\s*\(?AC\)?|MW\s*\(?DC\)?|megawatts?)", "kw": r"(?:kW(?!h)|kilowatts?)",
               "gw": r"(?:GW(?!h)|gigawatts?)"}
SCALE_RX = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?\s*[-~]?\s*(MWh|MWac|MWdc|MW|kWh|kW|GW)(?![A-Za-z])")
TOKEN_RX = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-]*[0-9][A-Za-z0-9\-]*")


def unit_key(u):
    u = u.lower()
    return "mw" if u in ("mw", "mwac", "mwdc") else u


def scale_pairs(value):
    out = []
    for m in SCALE_RX.finditer(str(value or "")):
        whole, frac, unit = m.group(1).replace(",", ""), m.group(2), unit_key(m.group(3))
        frac = (frac or "").rstrip("0")
        out.append((whole, frac, unit, m.group(0).strip()))
    return out


def scale_regex(whole, frac, unit):
    w = whole
    if len(w) > 3:  # optional thousands separators
        head, rest = w[:len(w) % 3 or 3], w[len(w) % 3 or 3:]
        w = re.escape(head) + "".join(r",?" + re.escape(rest[i:i + 3]) for i in range(0, len(rest), 3))
    num = w + (r"\." + re.escape(frac) + r"0*" if frac else r"(?:\.0+)?")
    return re.compile(r"(?<![\d.,])" + num + r"\s*[-‐]?\s*" + UNIT_FAMILY[unit] + r"(?![A-Za-z])", re.I)


def id_tokens(entry):
    toks = [t.strip("-") for t in TOKEN_RX.findall(str(entry).split("(")[0])]
    return sorted((t for t in toks if len(re.sub(r"[^A-Za-z0-9]", "", t)) >= 5), key=len, reverse=True)


def status(obs, miss):
    if not obs and not miss:
        return "no_checkable_values"
    return "all_observed" if not miss else ("none_observed" if not obs else "partly_observed")


def check_doc(d, text):
    res = {}
    if len(text.split()) < 150:
        for f in ("docket_or_filing_ids", "project_scale"):
            res[f] = {"status": "text_unavailable"}
        return res
    ids = d.get("docket_or_filing_ids") or []
    if isinstance(ids, str):
        ids = [ids]
    obs, miss = [], []
    for e in ids:
        toks = id_tokens(e)
        if not toks:
            continue
        rx = pattern(toks[0])
        (obs if rx and rx.search(text) else miss).append(str(e)[:120])
    res["docket_or_filing_ids"] = {"status": status(obs, miss), "observed": obs, "not_in_extracted_text": miss}
    obs, miss = [], []
    for whole, frac, unit, raw in scale_pairs(d.get("project_scale")):
        (obs if scale_regex(whole, frac, unit).search(text) else miss).append(raw)
    res["project_scale"] = {"status": status(obs, miss), "observed": obs, "not_in_extracted_text": miss}
    return res


def main():
    import near_duplicates as nd
    with open(os.path.join(R, "document_register_v2.json")) as f:
        docs = json.load(f)
    out, stats = {}, collections.defaultdict(collections.Counter)
    for d in docs:
        p = nd.local_file(d) or (os.path.join(ROOT, d["run2"]["storage"]["local_path"])
                                 if d.get("run2", {}).get("storage", {}).get("local_path") else None)
        text = nd.extract(d, p) if p and os.path.exists(p) else ""
        r = check_doc(d, text)
        try:
            pages = int(str(d.get("page_count") or "0").split()[0])
        except ValueError:
            pages = 0
        if pages > 60:
            r["beyond_text_basis"] = True
        out[d["doc_id"]] = r
        for f in ("docket_or_filing_ids", "project_scale"):
            stats[f][r[f]["status"]] += 1
    res = {"schema": "run2.field_text_support.v1", "method": __doc__.split("\n\n")[2],
           "text_basis": "text_cache (pdftotext -layout, first 60 pages; markup-stripped HTML/XML/text)",
           "interpretation": "not_in_extracted_text means the value has another basis (metadata, another document, derivation, "
                             "image-only or later pages); it is not evidence that the value is wrong",
           "stats": {k: dict(v) for k, v in stats.items()}, "documents": out}
    with open(os.path.join(R, "field_text_support.json"), "w") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print(json.dumps(res["stats"]))


if __name__ == "__main__":
    main()
