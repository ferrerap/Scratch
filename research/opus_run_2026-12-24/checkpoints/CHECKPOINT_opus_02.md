# Checkpoint 2, Opus run 2026-12-24

Written 07:21 UTC. Replaces checkpoint 1 as the place to resume from. Run started 06:39, hard stop 13:38, closeout by 13:05 (all UTC).
Status: RUNNING.

## Question
How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity? Three lines: (1) do gains reach the bottom half, (2) can we predict where profit incentives harm people, (3) which aligning rules last.

## Results so far
**Line 1: audited and corrected. File: L1_diffusion_findings_v3.md (replaces v1, v2); audit: AUDIT_L1.md.**
- Holds: the US bottom half lagged average growth in 1980-2019 on every source, by 0.29 to 0.74 points a year. The US after-tax share fall is the largest of 24 rich countries over that span.
- Fragile: much of it came by 1985. On Auten-Splinter data it is small after 1985 and gone after 2000.
- Withdrawn: "average growth explains 91% to 96% of differences between countries". The test was nearly mechanical and could not fail.

**Line 2: first test passed, but weak as evidence. No findings file yet; output in data/L2_test_results.csv.**
- Rule A (harm where the payer is not the user, nothing enforces the outcome, and users cannot judge it) scored 0.69 balanced accuracy over 168 studies (chance 0.5; sector 0.53 to 0.59; treatment type 0.58 to 0.65). This meets the bar fixed in advance.
- Serious doubt: coders recognised most studies and their own guesses scored 0.94. On rows neither recognised (36 studies) Rule A scored 0.52.
- Found after seeing the data: among unpaid outcomes, harm was 56% where the provider gains by neglect and 7% where not. Measuring without consequences made no difference (48% and 47%). Under pay-for-performance, unpaid outcomes got better about as often as worse (30% and 29%).
- A holdout test with predictions fixed in advance is under way (05_L2_HOLDOUT_PLAN.md).

**Line 3: first synthesis. File: L3_rule_durability_findings.md (a corrected copy is in the bundle; the Drive copy from 07:14 lacks the note on criminal fines).**
- About 20% of dollar amounts in the US Code are protected from inflation (interval 15% to 25%). The typical unprotected one was set in 1996 and has lost 53%.
- Prediction that erosion favours payers: contradicted (36% protected against 17%), mostly because one general law covers civil fines.
- That law failed in 2026: it needs the October price index, which the shutdown prevented (OMB memo M-26-11, opened).
- "Hidden carbon charges outlast visible ones" is not supported once Canada is left out.

## In progress
- Holdout collection: workflow wf_83f7b8aa-019, three lanes, 367 candidates (data/L2_holdout_candidates.csv).
- Audit of 48 result codes from the first Line 2 set: workflow wf_170f67be-eb8.

## Next steps, in order
1. Copy holdout1-3.csv from the session scratch folder; run code/L2_holdout_blind.py; two blind coders with the same codebook as the first round (prompt in the plan, section "Blind coding"); run code/L2_holdout_test.py data.
2. Apply the sign audit; rerun the first test with corrected signs; write L2_contractibility_findings.md.
3. Second blind reader for "visible to households" and an audit of the 16 carbon reversals.
4. Research Decision Memo, final checkpoint, handoff.

## Decisions since checkpoint 1
- Added a population test of drift, because the first list of parameters was hand-picked.
- Added the holdout, because recall made the first Line 2 test uninformative.
- Rejected: reporting Line 2 as "supported" on the formal rule alone.

## Resources (observed subagent tokens)
Evidence assembly 619,543; blind coding 542,711; drift coding 680,810; Line 1 audit 209,272. Two workflows still running. Never more than three agents at once. No quota percentage is visible to the session.

## Resume
Everything is in this folder and in git branch claude/stoic-allen-mdiqx4, folder research/opus_run_2026-12-24. If the holdout files are gone, rebuild from data/L2_holdout_candidates.csv. The US Code file is re-downloadable (link in L3 findings).
Authorization needed: none. Public sources only; nothing earlier was changed or deleted.
