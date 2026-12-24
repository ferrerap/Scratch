# Checkpoint 4, Opus run 2026-12-24

Written 08:07 UTC. Short update; read checkpoint 3 first for the question, results and decisions. Hard stop 13:38, closeout by 13:05 (UTC).
Status: RUNNING.

## Changed since checkpoint 3
- **Line 2 result codes audited.** 39 of 40 sampled holdout codes match an independent reading (48 of 48 in the first set). The main result, that harm follows where the provider gains by neglect, moves from 0.69 to 0.67 with the reader's codes. For 7 of 40 it was unclear whether the reform strengthened the incentive; without them 0.68. L2_contractibility_findings_v2.md on Drive has this.
- **Line 4 partly collected.** Finished lanes are in data/L4_partial. Workflow wf_bdc3ceb8-737 is still running. Analysis code (code/L4_analyse.py) was written before any Line 4 result was read.

## Next steps, in order
1. When all three lanes finish: join rows1-3.csv into data/L4_rows.csv, run code/L4_analyse.py data, audit a sample, write the findings against S1 to S3 in 06_L4_SAFEGUARDS_PLAN.md.
2. Research Decision Memo, final checkpoint, handoff for Fable.

## Resources (observed subagent tokens)
4,155,002 so far (3,875,884 at checkpoint 3 plus 279,118 for the holdout audit). Line 4 still running. No quota percentage is visible.

## Resume
Git branch claude/stoic-allen-mdiqx4, folder research/opus_run_2026-12-24, or evidence_bundle_04 in this folder. If the scratch files are gone, finish the missing Line 4 lanes from data/L4_candidates.csv (every third candidate from 1, 2 or 3 makes a lane).
Authorization needed: none. Public sources only; nothing earlier was changed or deleted.
