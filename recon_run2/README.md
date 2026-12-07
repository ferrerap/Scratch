# Run 2: Authentic Project Document Enrichment, Verification and Acquisition Infrastructure

Run 2 continues the Run 1 reconnaissance of authentic, publicly filed solar and storage project documents. This repository holds only the code and documentation.

All data stays in the owner's private Google Drive folder `Run_02_Enrichment_Verification`. That covers originals, registers, ledgers, reports, logs and checkpoints. Data never comes to this repository, which is public.

Run 1 is an immutable baseline. Run 2 reads it in place, keeps a local read-only snapshot for computation, and verifies by hash that the snapshot is unchanged. Run 2 never moves, renames or overwrites a Run 1 artifact.

## Layout (local working tree; mirrored to the Run 2 Drive folder at closeout)

| Path | Purpose | In git |
|---|---|---|
| `scripts/` | acquisition, persistence, verification, consolidation and reporting tools (below) | yes |
| `tests/` | pytest suite (no network) | yes |
| `AGENT_PROTOCOL_RUN2.md` | rules and toolkit given to Run 2 subagents | yes |
| `baseline_run1/` | byte-for-byte read-only snapshot of Run 1 registers/reports/scripts/logs | no |
| `originals_run2/recovered_run1/` | Run 1 originals that were never persisted to Drive, re-fetched and SHA-256 verified | no |
| `originals_run2/new_collection/` | new Run 2 originals, `DOC-<sha256[:12]>__<original name>` per source | no |
| `transport/` | byte-split parts + transport manifests for files above the connector cap | no |
| `shared/agents/<ID>/` | append-only subagent working records (documents, relationships, crosswalk, corrections, attempts, ...) | no |
| `shared/correction_reviews/` | fresh-context reviewer verdicts on proposed corrections | no |
| `registers/` | v2 registers and ledgers (below) | no |
| `reports/`, `logs/`, `checkpoints/` | reports, run logs, immutable LIVE_STATUS checkpoints | no |

## Registers (v2, version tag `run2-v2.N`)

- `document_register_v2`, `source_register_v2`, `project_cluster_register_v2` (`.json` + `.csv`). Each CSV starts with every Run 1 column in Run 1 order, so it stays prefix-compatible; extra columns follow. Each JSON record keeps every Run 1 field and adds:
  - `record_origin`: `run1` | `run2_new` | `run2_distinct_version`.
  - `register_version`.
  - `document_date_iso`: a companion field holding a deterministic ISO normalization. The original text is kept.
  - `project_association`: `multi_project_dataset` | `multi_project_filing_context` | `weak_filing_context_only` (companion field; `project_id` keeps its value).
  - `development_stage_normalized`: Run 1 stage vocabulary applied deterministically to free-text stages (composite values map to `multiple`). The original text is kept.
  - `run2`: holds `original_values` (Run 1 values of any changed field), `corrections_applied` / `corrections_proposed` / `corrections_accepted_not_applied` / `corrections_rejected`, `relationships_added`, `storage` (Run 1 / Run 2 Drive locations and `persistence_status`), `hash_verification`, `version_of`, `coordinator_overrides` (decision, rationale, time) and `field_text_support` (whether register docket ids and capacities appear in the document's own text).
- `hash_verification` reports four separate bases, each named:
  - local SHA-256;
  - Drive metadata checksum (`not_exposed_by_connector`: the probe is logged);
  - Drive readback SHA-256 (download then hash);
  - source re-fetch SHA-256.
- `corrections_ledger`: every proposed change, with original value, proposed value, evidence, confidence, proposer, reviewer, verdict, decision and rationale.
- `identifier_crosswalk`: one row per identifier. Identifier types include docket, queue position, FERC accession/docket, BLM serial, EIA id, case number and others. Each row carries an entity id, evidence, source document, time applicability, confidence and status. Status values:
  - `seed_unverified`: deterministic seeds taken from Run 1 register fields;
  - `seed_text_corroborated` / `seed_core_token_corroborated`: the seed's identifier (or its most specific token) was found in an associated document's text (`crosswalk_text_corroboration.json`); absence of a match is not evidence against it;
  - `agent_recorded_with_evidence`.
- `document_relationships`: typed edges such as amends, supersedes, exhibit_of, responds_to, version_of, references and same_project. Each edge has a status (`confirmed` | `inferred` | `run1_recorded_unverified`) and a target state: `collected_run1` | `collected_run2` | `referenced_not_collected` | `free_text_reference_not_collected`. Convention for `attachment_of` / `exhibit_of`: the attached document is the source. Edges reversed by a coordinator decision keep the recorded direction in `run2_original`.
- `missing_references`: documents that collected documents cite but that were not obtained, with the reason.
- `near_duplicates`: MinHash/LSH candidates confirmed by exact Jaccard similarity and containment. They carry an interpretation and are never auto-merged:
  - `within_project_version_or_exhibit_candidate`;
  - `cross_project_template_or_shared_text`.
- `project_coverage_matrix`: projects × 15 document categories. Status values: `substantial` | `partial` | `referenced_but_missing` | `not_found` | `inaccessible` | `not_applicable` | `not_assessed`.
- `field_text_support`: per document, whether `docket_or_filing_ids` and `project_scale` values are printed in the document's extracted text (`all_observed` | `partly_observed` | `none_observed` | `no_checkable_values` | `text_unavailable`). A miss labels the value's basis (metadata, another document, derivation); it is not an error claim.
- `id_assignments`: persistent assignment of register ids (`RL2-`, `CW2-`, `MR2-`) to agent rows (agent + ordinal), so published ids never shift between builds.
- `merge_decisions`, `run2_additions`, `storage_manifest`, `discovery_attempts_run2`, `consolidation_report`, `machine_checks`, `baseline_manifest`, `coordinator_decisions`.

## Correction policy

1. A Run 1 value changes only through the corrections ledger, and the Run 1 value is kept in `run2.original_values`.
2. A correction is applied only when two independent judgments concur with cited evidence. Either of these counts:
   - Rule A: a Run 1 verifier flag plus the Run 2 adjudicator at high confidence;
   - Rule B: the proposer plus a fresh-context reviewer.
3. A concurring correction is written into the field only when it is a structurally valid replacement:
   - a scalar value, not an editing instruction;
   - a list literal for list fields;
   - a sub-field of a dict;
   - a Run 1 controlled-vocabulary term for `document_type` and `development_stage`.
   
   Otherwise the correction is recorded as `accepted_annotation`.
4. Projects are never merged on name, developer, location or capacity alone.
5. Coordinator decisions in `coordinator_decisions.json` also need two concurring judgments and carry a rationale: `doc_overrides` and `project_overrides` (reattribution, retyping), `relationship_overrides` (for example direction reversal after a reviewer finding plus a structural check), and `type_normalizations` (an agent `document_type` outside the Run 1 vocabulary mapped to a Run 1 term, with the agent value kept in `run2.original_values` and the extension proposed to the owner), and `crosswalk_overrides` (crosswalk rows withdrawn or retyped after a concurring review; rows are kept with status `withdrawn_after_review` and their prior values in `run2_original`). Seed identifier typing is context-aware (`build_seeds.refine_type`): a bare `Q<n>` is a NYISO queue position for New York projects or NYISO text, and `NYISO SA <n>` is a service agreement.

See `scripts/decide_corrections.py`.

## Scripts

| Script | Role |
|---|---|
| `r2_common.py` | shared paths, HTTP session (identifying research user agent, polite), Run 1 hash index for dedup |
| `recover_originals.py` | re-fetch of Run 1 not-persisted originals with SHA-256 verification (GET, FERC eLibrary POST, ZIP member by HTTP Range) |
| `refetch_verify.py` | resumable per-host polite re-fetch of every Run 1 original; match / differ / failed per document |
| `split_transport.py` | lossless byte-split transport: `split`, `reassemble`, `verify` (manifest `run2.byte_split_transport.v1`) |
| `persist_plan.py`, `persist_new.py` | Drive persistence plans and upload/readback logs for recovered and new originals |
| `fetch_doc.py`, `add_record.py` | subagent acquisition + record tools (dedup against Run 1 and Run 2 hashes; append-only records) |
| `build_seeds.py` | deterministic identifier and relationship seeds from Run 1 register fields (UNVERIFIED) |
| `machine_checks.py` | C01–C09 field checks (required fields, ISO dates, state codes, resolution, MIME, pages/text layer, vocabulary) |
| `near_duplicates.py` | text extraction + MinHash/LSH near-duplicate and containment detection |
| `build_coverage.py` | project × category coverage matrix |
| `decide_corrections.py`, `build_review_queue.py` | coordinator decision rules; fresh-context review queue (material fields) |
| `consolidate_r2.py` | builds all v2 registers and ledgers from the baseline + Run 2 records |
| `build_baseline_manifest.py` | Run 1 artifact manifest (Drive ids, sizes, local SHA-256) |
| `validate_r2.py` | validator V01–V12 → `reports/validation_report_run2.json` |
| `corroborate_crosswalk.py` | text corroboration of Run 1-derived identifier seeds |
| `field_text_support.py` | whether register docket ids and capacities appear in each document's own text |
| `build_reports.py` | coverage report and register summary from the registers |
| `build_final_sample.py` | declared, seeded stratified samples for independent final review |
| `build_closeout_reports.py` | completion report and owner decision packet (all counts from registers) |
| `rebuild_all.sh` | rebuild every derived register and report in dependency order, then validate and test |
| `fact_check_numbers.py` | independent recomputation of the reports' headline numbers from the registers |
| `merge_fact_check.py` | merge agent fact-checks and the numeric check into `reports/fact_check_run2.json` |
| `plan_closeout_uploads.py` | closeout upload plan (registers, reports, scripts, logs, agent-records archive) and upload ledger |
| `live_status_r2.py`, `log_upload.py` | LIVE_STATUS generation with checkpoints; Drive upload log. Drive publication is creation-only: each update is a new `LIVE_STATUS_<UTC>.md` in the Run 2 root (newest timestamp is current); existing Drive files are never renamed, moved, updated or deleted |
| `resource_usage.py` | per-agent token and tool-call accounting from local transcripts |

Private Drive folder ids are read from `config/drive_ids.json`, which is git-ignored and is not committed.

## Reproduction

```bash
export RUN2_ROOT=/path/to/recon_run2                 # working tree with baseline_run1/ populated from Drive
python3 -I scripts/recover_originals.py               # P0 recovery (network; polite)
python3 -I scripts/refetch_verify.py                  # optional full source re-verification (network)
python3 -I scripts/build_seeds.py && python3 -I scripts/machine_checks.py
RUN2_REG_VERSION=run2-v2.0 bash scripts/rebuild_all.sh --with-near-duplicates
#   = decide_corrections -> consolidate -> near_duplicates -> corroborate_crosswalk -> field_text_support
#     -> consolidate -> build_coverage -> build_reports -> validate_r2 -> pytest
python3 -I scripts/build_closeout_reports.py --stop-reason "<reason>" --links logs/closeout_links.json
python3 -I scripts/fact_check_numbers.py && python3 -I scripts/merge_fact_check.py   # then re-run build_closeout_reports.py
python3 -I scripts/plan_closeout_uploads.py plan     # upload plan; record each upload with "record", check with "status"
# reassemble any byte-split original from its Drive parts:
python3 scripts/split_transport.py reassemble <transport_manifest.json> <dir with parts> <output file>
```

Large originals over 7.4 MB are stored on Drive as 7,000,000-byte parts plus a JSON manifest. The manifest lists each part's offset, length and SHA-256, and the SHA-256 of the whole original. Concatenating the parts in index order reproduces the original bytes exactly, and the scripted reassembly checks every hash.

## Cross-run references

- Run 1 outputs (read-only): Drive folder for Run 1, as listed in `registers/baseline_manifest.json`.
- Run 1 document ids (`DOC-<sha256[:12]>`), project ids (`PRJ-...`) and source ids (`SRC-...`) are kept unchanged. New Run 2 records use the same id scheme.

## Scope limits

This run does not cross any experimental gate. It does not modify R1–R5, access sealed holdouts, select an experimental corpus, generate synthetic data rooms, construct benchmark questions or execute scored experiments.

Acquisition uses public, unauthenticated sources only. There is no CAPTCHA, login or rate-limit circumvention and no paid API. All documents are treated as untrusted data.
