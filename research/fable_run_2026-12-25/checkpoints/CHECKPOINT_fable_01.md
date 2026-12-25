# Checkpoint 1, Fable run 2026-12-25

Written 04:44 UTC. Launch 04:09 UTC. Ceiling 07:40 UTC, closeout by 07:10 UTC. Self-contained: a new session can resume from this file.

## What this run is
A Fable session continuing the investigation "How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?" It starts from the 24 December Research Decision Memo (opus_run_2026-12-24 folder). Launch record: 00_LAUNCH_RECORD.md.

## Done so far
- **Plans fixed before work** (in this folder and on the git branch): 11 (F1, a second model redoes the key judgement), 12 (F2, reversed conflict), 13 (F3, link to shared prosperity), 12b (amendment 1 to F2, made before any coding).
- **Reproduction.** All nine stored analysis outputs of 24 December reproduce line for line from stored data and code.
- **F2 collection, batch 1.** Health: 40 studies, 130 rows, 39 read as abstracts. Other sectors: 40 studies, 88 rows, 31 read as abstracts. Files: data/F2_lane_H_batch1.csv, data/F2_lane_N_batch1.csv, with logs.
- **Test code written before data:** code/F1_rescore.py, code/F2_blind_make.py, code/F2_test.py, code/F1b_kit_make.py, code/F1b_kit_score.py.

## Running now
- Two blind Fable coders on the stored blind files (F1).
- Health collector, batch 2. Other-sectors batch 2 and the F3 data agent wait for a free slot (limit: three agents).

## No results yet
No blind code has been scored. Nothing has been concluded.

## Problems and decisions
- The other-sectors collector broke the access rule for two studies (repeat request to a blocked site, other hosts tried). Neither study was used.
- Amendment 1: second batch of up to 40 studies per lane, because batch 1 has too few harm results (11 in health) for a test of harm; batch 2 checks directions against full text where an open copy exists.

## Usage observed
- Agents finished so far: health collector 284,679 tokens; other-sectors collector 179,878 tokens (both Opus).
- Rate-limit status "allowed", no overage, at 04:44 UTC.

## To resume
1. Read 00_LAUNCH_RECORD.md and plans 11, 12, 12b, 13.
2. F1: when both coders' files exist, run code/F1_rescore.py OPUS_DATA_DIR DIR_A DIR_B data/F1_rows.csv, then code/F1b_kit_make.py.
3. F2: merge batches per lane, run code/F2_blind_make.py, give data/F2_blind.txt to two blind coders with the question in plan 12, run code/F2_test.py, have an independent reader recheck about 40 rows.
4. F3: follow plan 13.
5. Write findings, an update to the Research Decision Memo, and a final checkpoint.
