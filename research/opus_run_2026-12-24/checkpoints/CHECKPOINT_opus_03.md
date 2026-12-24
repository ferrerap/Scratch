# Checkpoint 3, Opus run 2026-12-24

Written 07:42 UTC. Replaces checkpoint 2 as the place to resume from. Run started 06:39, hard stop 13:38, closeout by 13:05 (all UTC).
Status: RUNNING.

## Question
How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?

## Results so far
**Line 1, do gains reach the bottom half? Audited, corrected.** L1_diffusion_findings_v3.md
- US bottom half lagged average growth by 0.29 to 0.74 points a year in 1980-2019. Size and timing are disputed; much of it came by 1985.
- Withdrawn: "average growth explains over 90% of differences between countries".

**Line 2, when does profit do harm? Main result in, holdout sign audit pending.** L2_contractibility_findings.md
- The dossiers' contractibility rule fails on studies the coders did not remember (0.51 balanced accuracy; chance is 0.50).
- "Does the provider earn more by doing worse on this outcome?" does predict: harm in 44% against 12% of outcomes (0.69). It holds inside single studies (19 against 3).
- Measuring an outcome without consequences did not protect it (29% against 31% harm).
- Where no conflict exists, unpaid outcomes mostly improved (62% better, 11% worse).

**Line 3, which rules last? Audited.** L3_rule_durability_findings_v2.md
- About 20% of dollar amounts in US law are protected from inflation; the typical unprotected one has lost 53%.
- One general statute explains why fines are better protected than tax limits. It failed in 2026 because it depends on one price index and has no fallback.
- "Hidden carbon charges outlast visible ones" is not supported (second coder and fate check agree).

## In progress
- Line 4, what fixes a conflict once it exists? Plan 06_L4_SAFEGUARDS_PLAN.md (fixed 07:41, before searching). 289 candidates in data/L4_candidates.csv. Workflow wf_bdc3ceb8-737, output rows1-3.csv and screen1-3.csv in the session scratch folder.
- Audit of 40 holdout result codes: workflow wf_6a48dd98-f75.

## Next steps, in order
1. Apply the holdout sign audit to Line 2.
2. Merge Line 4 rows; test predictions S1 to S3; audit a sample; write L4 findings.
3. Research Decision Memo, final checkpoint, handoff for Fable.

## Decisions since checkpoint 2
- Line 4 was added because it is the question whose answer would most change the design advice.
- One suspected synthetic paper (candidate h171) was dropped before coding. 27 borderline studies were flagged before coding; leaving them out does not change Line 2.

## Resources (observed subagent tokens)
Evidence assembly 619,543; first blind coding 542,711; drift coding 680,810; Line 1 audit 209,272; first sign audit 274,324; carbon audit 362,980; holdout collection 974,387; holdout coding 211,857. Total 3,875,884, with two workflows still running. Never more than three agents at once. No quota percentage is visible to the session.

## Resume
Everything is in this folder, in evidence_bundle_03 and in git branch claude/stoic-allen-mdiqx4, folder research/opus_run_2026-12-24. If the scratch files are gone, rerun Line 4 from data/L4_candidates.csv using the classes and rules in the plan.
Authorization needed: none. Public sources only; nothing earlier was changed or deleted.
