# Checkpoint 6, Opus run 2026-12-24

Written 08:55 UTC. Read checkpoint 3 for the question and Lines 1 and 3. Hard stop 13:38, closeout by 13:05 (UTC).
Status: RUNNING.

## Corrections to earlier files. These override checkpoints 3 to 5 and L2_contractibility_findings_v2.md
1. **Withdrawn: "the older rule does not predict".** It shows no detectable signal in the holdout, mostly health care (0.51), but a modest one in the third sample, outside health care (0.67, p = 0.003).
2. **Not reproducible: the 0.65 score for quality outcomes in the holdout.** It came from keyword labels that were not saved. The red team got 0.59 to 0.61 with their own keywords. A blind relabelling with a pass mark set in advance is running (08_L2_OUTCOME_TYPE_PLAN.md).
3. **Omitted earlier:** on first-round studies the coders did not recognise, the neglect question scored only 0.57 (p = 0.17, 36 studies).

## Line 2 now
- Third sample, outside health care, one primary test fixed in advance: **confirmed**. The neglect question scores 0.775 (95% interval 0.67 to 0.87, p = 0.0005) on 39 unrecognised studies. Harm 70% where the provider gains by neglect, 16% where not.
- Sign audit of that sample: 40 of 41 codes agree. With the auditor's signs 0.75. With the auditor's own judgement of who gains, made before opening sources, 0.84 on 29 studies.
- Wording hints: a blind reader found hints in 43% of rows. On rows without any, 0.71 (p = 0.01, 27 studies).
- Weak points: full texts 0.63 against abstracts 0.88; 68 of 107 rows borderline; within-study evidence too thin here (3 right, 1 wrong, 4 ties); no clear lead over the coders' own guess (0.72 against 0.70 pooled).
- Red-team report: findings/REDTEAM_L2.md.

## Line 4 now: L4_safeguards_findings.md
Consequences against information: 68% against 53%, p = 0.065. **Not established.** Audits with penalties stand out (80%), unplanned. Changing who pays: only two studies.

## Next steps, in order
1. Outcome-type labels: run code/L2_labels_test.py data, apply the pass mark, write L2 findings v3.
2. Research Decision Memo, final checkpoint, handoff for Fable.

## Resources (observed subagent tokens)
6,482,317 so far, one small workflow running (wf_0dc7b4ee-fb8). Never more than three agents at once. No quota percentage is visible.

## Resume
Git branch claude/stoic-allen-mdiqx4, folder research/opus_run_2026-12-24, or evidence_bundle_06 here. If the labels are missing, remake the input with code/L2_labels_make.py and have two blind readers label it as the plan says.
Authorization needed: none. Public sources only; nothing earlier was changed or deleted.
