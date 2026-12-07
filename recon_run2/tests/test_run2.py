"""Run 2 acquisition / consolidation tooling tests (pytest). No network access; uses temporary files only.

Run:  python3 -m pytest -q tests/
"""
import hashlib
import io
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))

import split_transport  # noqa: E402
import build_seeds  # noqa: E402
import refetch_verify  # noqa: E402
import machine_checks  # noqa: E402
import decide_corrections  # noqa: E402


# ---------------- byte-split transport ----------------
@pytest.mark.parametrize("size,part", [(0, 10), (1, 10), (10, 10), (11, 10), (12345, 1000), (7_000_001, 7_000_000)])
def test_split_reassemble_roundtrip(tmp_path, size, part):
    src = tmp_path / "DOC-abcdef123456__sample.bin"
    data = os.urandom(size)
    src.write_bytes(data)
    mpath, man = split_transport.split(str(src), str(tmp_path / "parts"), part_bytes=part)
    assert man["original_sha256"] == hashlib.sha256(data).hexdigest()
    assert man["doc_id"] == "DOC-abcdef123456"
    assert sum(p["length"] for p in man["parts"]) == size
    assert all(p["length"] <= part for p in man["parts"])
    buf = io.BytesIO()
    whole, total, problems = split_transport._check(man, str(tmp_path / "parts"), out=buf)
    assert problems == []
    assert buf.getvalue() == data and total == size
    assert json.load(open(mpath))["part_count"] == len(man["parts"])


def test_split_detects_corrupt_part(tmp_path):
    src = tmp_path / "x.bin"
    src.write_bytes(os.urandom(2500))
    _, man = split_transport.split(str(src), str(tmp_path / "p"), part_bytes=1000)
    p2 = tmp_path / "p" / man["parts"][1]["filename"]
    b = bytearray(p2.read_bytes())
    b[0] ^= 0xFF
    p2.write_bytes(bytes(b))
    _, _, problems = split_transport._check(man, str(tmp_path / "p"))
    assert any("mismatch" in x for x in problems)


def test_split_detects_missing_part(tmp_path):
    src = tmp_path / "x.bin"
    src.write_bytes(os.urandom(2500))
    _, man = split_transport.split(str(src), str(tmp_path / "p"), part_bytes=1000)
    os.remove(tmp_path / "p" / man["parts"][0]["filename"])
    _, _, problems = split_transport._check(man, str(tmp_path / "p"))
    assert any("missing part" in x for x in problems)


def test_default_part_fits_connector_cap():
    # base64 expansion 4/3 must stay under the 10 MB per-call connector cap
    assert split_transport.DEFAULT_PART * 4 / 3 < 10_000_000


# ---------------- identifier seed classification ----------------
def test_classify_identifiers():
    hits = dict((t, v) for t, v in build_seeds.classify("CEC docket 09-AFC-06C and SCH No. 2009091001"))
    assert hits.get("cec_docket", "").upper() == "09-AFC-06C"
    assert "sch_ceqa" in hits


def test_classify_no_false_hit_on_plain_text():
    assert build_seeds.classify("solar project in Riverside County") == []


# ---------------- re-fetch method routing ----------------
def test_method_for_routes():
    assert refetch_verify.method_for("https://elibrary.ferc.gov/eLibrary/filedownload?fileid=ABC") == "ferc_post"
    assert refetch_verify.method_for("https://example.org/a/b.zip#member.pdf") == "zip_member"
    assert refetch_verify.method_for("https://example.org/doc.pdf") == "get"
    assert refetch_verify.method_for("ftp://example.org/doc.pdf") is None


# ---------------- date normalization (companion field) ----------------
@pytest.mark.parametrize("raw,iso", [("2019-09-19", None), ("June 3, 2014", "2014-06-03"), ("6/3/2014", "2014-06-03"),
                                     ("2026-10-16 (from filename)", "2026-10-16"), ("2014-06-03T10:00:00Z", "2014-06-03"),
                                     ("2014-06-03 and 2014-07-01", None), ("unknown", None)])
def test_propose_iso(raw, iso):
    if machine_checks.iso_ok(raw):
        assert iso is None
    else:
        assert machine_checks.propose_iso(raw) == iso


# ---------------- correction applicability guard ----------------
def _doc():
    return {"title": "t", "docket_or_filing_ids": ["A"], "location": {"state": "CA"}, "project_id": "PRJ-X",
            "document_type": "order_or_decision", "development_stage": "permitting"}


def test_applicability_scalar_and_instruction():
    decide_corrections.VOCAB.update({"document_type": {"order_or_decision", "regulatory_filing"},
                                     "development_stage": {"permitting", "operations"}})
    v, _ = decide_corrections.applicability({"field": "title", "proposed_value": "New title"}, _doc())
    assert v == "New title"
    v, why = decide_corrections.applicability({"field": "title", "proposed_value": "append: extra"}, _doc())
    assert v is None and "instruction" in why


def test_applicability_list_and_dict():
    v, _ = decide_corrections.applicability({"field": "docket_or_filing_ids", "proposed_value": "['A', 'B']"}, _doc())
    assert v == ["A", "B"]
    v, _ = decide_corrections.applicability({"field": "docket_or_filing_ids", "proposed_value": "A; B"}, _doc())
    assert v is None
    v, _ = decide_corrections.applicability({"field": "location.county", "proposed_value": "Riverside"}, _doc())
    assert v == "Riverside"
    v, _ = decide_corrections.applicability({"field": "location", "proposed_value": "state: CA"}, _doc())
    assert v is None


def test_applicability_vocabulary_and_project_status():
    decide_corrections.VOCAB.update({"document_type": {"order_or_decision", "regulatory_filing"}})
    v, _ = decide_corrections.applicability({"field": "document_type", "proposed_value": "regulatory_filing (subtype: x)"}, _doc())
    assert v == "regulatory_filing"
    v, _ = decide_corrections.applicability({"field": "document_type", "proposed_value": "brand_new_type"}, _doc())
    assert v is None
    v, _ = decide_corrections.applicability({"field": "project_id", "proposed_value": "not_applicable: multi_project_dataset"}, _doc())
    assert v is None
    v, why = decide_corrections.applicability({"field": "title", "proposed_value": "x"}, None)
    assert v is None and "not found in Run 1 or Run 2 records" in why


# ---------------- development-stage companion normalization ----------------
import consolidate_r2  # noqa: E402

VOC = ["permitting", "early_development", "interconnection_study", "interconnection_agreement", "operations", "construction",
       "financing", "multiple", "unknown", "offtake_commercial", "commissioning", "repowering_or_decommissioning"]


@pytest.mark.parametrize("raw,norm", [("construction", "construction"), ("operating", "operations"),
                                      ("construction / pre-COD (operations expected Q2 2020)", "construction"),
                                      ("operating (Yellow Pine I) / construction (Yellow Pine II)", "multiple"),
                                      ("pre-construction (PPA approval; Scheduled COD 2016)", "offtake_commercial"),
                                      ("pre-construction", "unknown"), ("interconnection study / pre-LGIA", "interconnection_study"),
                                      ("", "unknown"), ("n/a", "unknown"), ("decommissioning", "repowering_or_decommissioning")])
def test_normalize_stage(raw, norm):
    assert consolidate_r2.normalize_stage(raw, VOC) == norm


# ---------------- crosswalk text corroboration pattern ----------------
import corroborate_crosswalk  # noqa: E402


def test_crosswalk_pattern_tolerates_spacing_and_rejects_substrings():
    rx = corroborate_crosswalk.pattern("CACA-048811")
    assert rx.search("Right-of-Way Grant No. CACA–048811. The total")
    assert rx.search("caca 048811")
    assert not rx.search("CACA-0488112")
    assert corroborate_crosswalk.pattern("Q81") is None
    rx2 = corroborate_crosswalk.pattern("09-AFC-06C")
    assert rx2.search("Docket Number: 09-AFC-06C Project") and not rx2.search("09-AFC-06CX")


def test_applicability_project_id_strict():
    decide_corrections.PROJECT_IDS.update({"PRJ-X", "PRJ-Y"})
    d = _doc()
    assert decide_corrections.applicability({"field": "project_id", "proposed_value": "PRJ-X (context) + flag multi"}, d)[0] is None
    assert decide_corrections.applicability({"field": "project_id", "proposed_value": "PRJ-Y (per p.2)"}, d)[0] == "PRJ-Y"
    assert decide_corrections.applicability({"field": "project_id", "proposed_value": "PRJ-NOPE"}, d)[0] is None
    assert decide_corrections.applicability({"field": "project_id", "proposed_value": "Palen and Blythe"}, d)[0] is None
    assert decide_corrections.applicability({"field": "location.state", "proposed_value": "Illinois"}, d)[0] is None
    assert decide_corrections.applicability({"field": "location.state", "proposed_value": "IL"}, d)[0] == "IL"


def test_structured_ops():
    d = {"uncertainties": ["a"], "location": {"state": "NV", "county": "unknown", "other": "x"}}
    v, _ = decide_corrections.applicability({"field": "uncertainties", "proposed_value": "add: 'scanned image, no text layer'"}, d)
    assert v == ["a", "scanned image, no text layer"]
    v, _ = decide_corrections.applicability({"field": "location", "proposed_value": '{"state": "NV", "county": "Clark", "other": "near I-15"}'}, d)
    assert v == {"state": "NV", "county": "Clark", "other": "near I-15"}
    v, _ = decide_corrections.applicability({"field": "location", "proposed_value": "add 'T. 6 S., R. 21 E.'"}, d)
    assert v["other"] == "x; T. 6 S., R. 21 E." and v["state"] == "NV"
    v, _ = decide_corrections.applicability({"field": "location", "proposed_value": "state: NY (primary); note"}, d)
    assert v is None


# ---------------- stable register ids ----------------
def test_stable_ids_seed_preserves_published_and_survives_reordering(tmp_path):
    import consolidate_r2 as c
    path = str(tmp_path / "id_assignments.json")
    ck = lambda a, v: c._ck(a, v)  # noqa: E731
    # published register: B's row has RL2-00007, A's row RL2-00009
    existing = {"relationships": {ck("B", "x"): ["RL2-00007"], ck("A", "y"): ["RL2-00009"]}}
    ids = c.StableIds(path, existing)
    rows = [{"agent": "A", "v": "y"}, {"agent": "A", "v": "new1"}, {"agent": "B", "v": "x"}]
    pend = [(ids.key("relationships", r["agent"]), ck(r["agent"], r["v"]), r, "rel_id") for r in rows]
    ids.resolve("relationships", "RL2", pend, floor=3)
    ids.save()
    assert [r["rel_id"] for r in rows] == ["RL2-00009", "RL2-00010", "RL2-00007"]
    # next build: a new agent "A0" sorts first and B appends a row; existing ids must not move
    ids2 = c.StableIds(path, {})
    rows2 = [{"agent": "A0", "v": "z"}] + rows + [{"agent": "B", "v": "x2"}]
    for r in rows2:
        r.pop("rel_id", None)
    pend2 = [(ids2.key("relationships", r["agent"]), ck(r["agent"], r["v"]), r, "rel_id") for r in rows2]
    ids2.resolve("relationships", "RL2", pend2, floor=0)
    got = {(r["agent"], r["v"]): r["rel_id"] for r in rows2}
    assert got[("A", "y")] == "RL2-00009" and got[("B", "x")] == "RL2-00007" and got[("A", "new1")] == "RL2-00010"
    assert {got[("A0", "z")], got[("B", "x2")]} == {"RL2-00011", "RL2-00012"}


# ---------------- field text support ----------------
def test_field_text_support_scale_and_ids():
    import field_text_support as f
    assert [(w, fr, u) for w, fr, u, _ in f.scale_pairs("Daggett 3 ~300 MW PV + 149.0 MWh BESS; 1,200 kW")] == \
        [("300", "", "mw"), ("149", "", "mwh"), ("1200", "", "kw")]
    txt = "a facility with an expected nameplate capacity rating of 80 MW (AC) and 1,200 kilowatts; storage 149 megawatt-hours"
    assert f.scale_regex("80", "", "mw").search(txt)
    assert f.scale_regex("1200", "", "kw").search(txt)
    assert f.scale_regex("149", "", "mwh").search(txt)
    assert not f.scale_regex("8", "", "mw").search(txt)          # no partial-number match
    assert not f.scale_regex("80", "", "mwh").search(txt)        # unit family must agree
    assert f.id_tokens("FERC ER23-182-000 (eLibrary)") == ["ER23-182-000"]
    assert f.id_tokens("Utah PSC 14-035-86") == ["14-035-86"]
    d = {"docket_or_filing_ids": ["PUCN 24-05041"], "project_scale": "700 MW PV + 700 MW BESS"}
    words = " ".join(["filler"] * 200)
    r = f.check_doc(d, words + " Docket No. 24-05___ 700 MW of solar")
    assert r["docket_or_filing_ids"]["status"] == "none_observed"
    assert r["project_scale"]["status"] == "all_observed"
    assert f.check_doc(d, "too short")["project_scale"]["status"] == "text_unavailable"


# ---------------- relationship overrides from concurring proposals ----------------
def test_relationship_override_parsing():
    f = decide_corrections.relationship_override
    c = {"original_value": "DOC-b1e1423abacd references DOC-2c0f150bbd9b [inferred]", "proposed_value": "withdraw"}
    ro = f(c, "CORR-X-0001", "Rule B")
    assert ro["action"] == "withdraw" and ro["match"] == {"source_doc_id": "DOC-b1e1423abacd", "relation": "references",
                                                         "target": "DOC-2c0f150bbd9b"}
    c = {"original_value": "DOC-faa6d6009cac approval_of MISSING:Oberon II REC/RA agreement [confirmed]",
         "proposed_value": "relation=references; status=inferred"}
    ro = f(c, "CORR-X-0002", "Rule B")
    assert ro["set"] == {"relation": "references", "status": "inferred"}
    assert ro["match"]["target"] == "MISSING:Oberon II REC/RA agreement"
    assert f({"original_value": "free text", "proposed_value": "withdraw"}, "c", "w") is None
    assert f({"original_value": "DOC-b1e1423abacd references DOC-2c0f150bbd9b", "proposed_value": "status=bogus"}, "c", "w") is None


def test_relationship_correction_never_written_into_document_field():
    c = {"field": "relationship", "proposed_value": "relation=references",
         "original_value": "DOC-faa6d6009cac approval_of MISSING:x [confirmed]"}
    val, how = decide_corrections.applicability(c, {"doc_id": "DOC-faa6d6009cac", "relationships": []})
    assert val is None and "relationship register" in how
    val, how = decide_corrections.applicability({"field": "no_such_field", "proposed_value": "x"}, {"doc_id": "D"})
    assert val is None and "schema" in how


def test_seed_type_refinement_nyiso_context():
    import build_seeds
    f = build_seeds.refine_type
    assert f("PRJ-NY-CIDER-SOLAR", "caiso_queue_id", "Q811", "NYISO Q811") == "nyiso_queue_id"
    assert f("PRJ-CA-X", "caiso_queue_id", "CAISO Q294", "CAISO Q294") == "caiso_queue_id"
    assert f("PRJ-CA-X", "caiso_queue_id", "Q1313", "TOT811 (Q1313)") == "caiso_queue_id"
    assert f("PRJ-NY-CIDER-SOLAR", "nyiso_queue_id", "NYISO SA 2773", "NYISO SA 2773") == "service_agreement"
    assert f("PRJ-NY-X", "nyiso_queue_id", "NYISO Queue 721", "NYISO Queue 721") == "nyiso_queue_id"
