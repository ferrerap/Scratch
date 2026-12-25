# Final checkpoint and update, Fable run 2026-12-25

Launch 04:09 UTC. New work stopped 04:44 UTC. Agents stopped 05:00 UTC. Start here to resume; this file is self-contained.

**Status: stopped early by the run's own usage rule. The investigation is not complete, and the planned tests of this run have not been run.**

## In short
- **Why it stopped.** At 04:43 UTC the session's weekly-limit status changed from "allowed" to a warning. The launch record says to stop on any status other than "allowed", so that the subscription is protected and no paid overage is used. Overage was not in use at 05:00 UTC.
- **One partial result.** A Fable coder redid yesterday's key judgement on the larger test sample. The main finding held: 0.67 with its codes against 0.70 with the Opus codes, on a scale where 0.50 is chance. This is not the planned test, which needs two coders and both samples.
- **Yesterday's numbers reproduce.** All nine stored analysis outputs came out identical from the stored data and code.
- **Collected, not tested:** 120 fresh studies for the reversed-conflict test. The blind file, coder instruction and scoring code are saved.
- **Ready to use:** the kit for the human check.

## The partial result (F1)
Plan: 11_F1_CROSS_MODEL_RECODE_PLAN.md. Output: data/F1_partial_output.txt. Code: code/F1_partial_onecoder.py.

| Measure, holdout sample (79 studies, 229 outcomes) | Fable coder | Opus coders |
|---|---|---|
| Agreement on "gains by neglect" with each Opus coder | 89% and 90% | 94% with each other |
| Prediction score for harm | 0.67 (range 0.59 to 0.74, p = 0.0005) | 0.70 |
| Harm found where the answer was yes, and where it was no | 46% and 16% | 45% and 13% |
| Coder's own guess of the result, same score | 0.65 | 0.67 |

- The Fable coder said yes less often: 39% of outcomes against 45%.
- On 17 outcomes both Opus coders said yes and the Fable coder said no. Harm was found in 41% of them, close to the rate for agreed yes answers. So the Fable coder's extra caution cost a little accuracy.
- The Fable coder recognised 4 studies; the Opus coders had flagged 20 outcomes.
- As yesterday, the question did no better than the coder's own guess.
- **Limits.** One coder, one sample. The coder was stopped before handing in, so the file is as it stood at the cut-off; it is complete for this sample. Fable and Opus are related models and can share blind spots. This does not replace the human check.

## Reversed conflict (F2): collected, not coded, not tested
Plan: 12_F2_REVERSED_CONFLICT_PLAN.md and 12b (amendment 1, made before any coding).

- 120 studies of a change in what a provider is paid for: 80 in health care, 40 in other sectors (utilities, piece-rate work, lawyers, transport, contracting, sales).
- 364 recorded outcomes; 211 have a good direction. Among those the sources report harm for 63, benefit for 69 and no clear change for 79. These are raw counts, not a test.
- 103 of 120 studies were read from the abstract only.
- No blind code exists and no test has been run. Nothing can be concluded yet.
- Not done: the second batch for other sectors, the blind coding, the recheck of recorded directions.

## Access-rule slips by collectors
- Other sectors: after two sites refused, the collector asked one of them again and tried other hosts for the same papers. Neither study was used.
- Health, second batch: links for two papers led to publishers that had already refused. Nothing was obtained.

## Independent review of the 24 December run (routing protocol, section 4): partial
| Dimension | Mark | Evidence |
|---|---|---|
| Correctness | Pass for computation; partly checked for the key judgement | 9 of 9 stored outputs reproduce line for line. One second-model coder replicates the key judgement on one sample. Source-level accuracy was not rechecked today |
| Completeness, reasoning, judgement, autonomy, efficiency | Not assessed | Review stopped with the run |
| Overall | Not assessed | |

Note for the record: code/L5_analyse.py in the 24 December folder needs a second argument (the file of rows to drop) to reproduce its stored output. Its usage line does not say so.

## Work ledger
| Package | Model | Status | Observed tokens | Time |
|---|---|---|---|---|
| F2 health collector, batch 1 | Opus | Done, 40 studies | 284,679 | 8 min |
| F2 health collector, batch 2 | Opus | Done, 40 studies | 217,091 | 9 min |
| F2 other-sectors collector, batch 1 | Opus | Done, 40 studies | 179,878 | 15 min |
| F1 coder A | Fable | Stopped at 41 min; larger sample complete | not reported | 41 min |
| F1 coder B | Fable | Stopped at 32 min; nothing written | not reported | 32 min |
| F3, F2 coding and audit, hostile review | | Not started | | |

- Session counters, as reported by the tool: list-price equivalent 120.86 US dollars at 04:09, 152.98 at 04:43, 165.03 at 05:00. This is an estimate, not a charge. The share of the weekly allowance used is not visible.
- Routing observations, single cases only: Opus collectors were fast and cheap. Fable coders at the session's maximum effort were slow and did not finish in 41 minutes; yesterday two Opus coders used about 106,000 tokens each on the same file.

## Proposed evidence-register rows (for the owner to accept or reject)
| Claim | Status proposed | Evidence |
|---|---|---|
| The 24 December analysis outputs reproduce from stored data | Verified by deterministic rerun | this file |
| The main finding survives a second model's judgement | Partly supported: one coder, one sample | data/F1_partial_output.txt |
| Reversed conflict | Untested; data collected | data/F2_rows.csv |

## Exact next steps
0. **Owner decides** when to continue and at what effort. The weekly window resets on 28 December 04:00 UTC. Running coders at High effort would cut usage; the agent may not change effort on its own.
1. **Finish F1.** Keep data/F1_holdout_codes_secondmodel_A.csv as coder A's first file. With code/F1_coder_instruction.md, run a fresh coder for coder A's second file and a fresh coder B for both files. Then:
   `python3 -I code/F1_rescore.py ../opus_run_2026-12-24/data DIR_A DIR_B data/F1_rows.csv > data/F1_output.txt`
   The verdict rule is in plan 11 and is printed by the script.
2. **F2.** If the second other-sectors batch is wanted, collect it first and rebuild the blind file with code/F2_blind_make.py. Then give a copy of data/F2_blind.txt to two fresh coders with code/F2_coder_instruction.md, save their files as data/F2_codes_A.csv and data/F2_codes_B.csv, and run:
   `python3 -I code/F2_test.py data > data/F2_output.txt`
   Have an independent reader recheck 40 rows drawn with seed 20261225 from the rows of data/F2_rows.csv that have a good direction.
3. **F3.** Follow 13_F3_SHARED_PROSPERITY_LINK_PLAN.md.
4. **Human check.** Give human_check_kit/ to two people. Score with code/F1b_kit_score.py.
5. Write findings, have them attacked by a fresh reviewer, update the Research Decision Memo, publish a final checkpoint.

## Lessons for the next run
- Tell collectors that a link which redirects to a site that already refused counts as the same site.
- Check the usage status before starting each agent, not only at checkpoints.

## Files
- Drive folder fable_run_2026-12-25 and git branch claude/stoic-allen-mdiqx4, folder research/fable_run_2026-12-25.
- evidence_bundle_fable_01.zip: plans, code, data, kit and checkpoints of this run.
- Nothing is running. Nothing exists only in the session.
- The 24 December folder and all earlier research were not changed.
