# Checkpoint 3, Fable run 2026-12-25

Written 05:24 UTC. The run paused at 05:00 UTC on its usage rule and resumed at 05:08 UTC on the owner's instruction "Continue now". Ceiling 07:40 UTC, closeout by 07:10 UTC. Self-contained; replaces checkpoint 2 as the place to resume from.

## Results so far
- **F1, second judge: the main finding holds.** Two blind Fable coders redid the key judgement. Scores with their answers: 0.78 in the third sample (34 studies, p = 0.0005; pass mark 0.65) and 0.67 in the holdout (79 studies, p = 0.0005; pass mark 0.60). Fable and Opus coders agreed on 90% of outcomes (kappa 0.80). Findings: findings/F1_second_judge_findings.md. Output: data/F1_output.txt.
- **F3, link to shared prosperity: about a third.** Medicare and Medicaid at cost are 35.5% of the bottom half's income gain, 1980 to 2019 (all adults 15.1%). The advance expectation of "most" was wrong. The household-budget part is not available: two official sites refused automated access. Findings: findings/F3_shared_prosperity_link_findings.md.
- **Reproduction:** all nine stored outputs of 24 December reproduce.

## Running now
- F2, reversed conflict: 154 studies collected (80 health care, 74 other sectors), 426 recorded outcomes, 255 with a good direction. Two blind Fable coders are coding data/F2_blind.txt (255 outcomes in 120 studies). An independent reader is rechecking 40 recorded directions (sample in data/F2_audit_sample_collector.csv, drawn with seed 20261225).
- No F2 code has been scored. Nothing about F2 can be concluded yet.

## To resume if this session ends
1. F2 coders' files go to data/F2_codes_A.csv and data/F2_codes_B.csv (instruction: code/F2_coder_instruction.md). Then run: python3 -I code/F2_test.py data > data/F2_output.txt
2. Compare the recheck file with data/F2_audit_sample_collector.csv on effect_sign.
3. Write F2 findings, have all three findings attacked by a fresh reviewer, write the update to the Research Decision Memo, publish the final checkpoint and bundle.
4. Human check: kit in human_check_kit/ (60 items, plus 9 optional extra items where the two models disagreed).

## Usage observed
- Agents finished since launch (tokens): health collector 284,679 and 217,091; other-sectors collector 179,878 and 168,277; F3 data agent 120,117 (all Opus); F1 coder for the third sample 100,079; F1 coder B 143,618 (Fable, High effort). The two coders stopped at 05:00 did not report usage.
- Status at 05:06 UTC: weekly-limit warning, overage not in use.

## Slips to record
- Access: other-sectors collector, batch 1 (repeat request and other hosts for two papers, neither used); health collector, batch 2 (two links reached publishers that had refused; nothing obtained).
- Procedure: other-sectors collector, batch 2, exceeded the limit on query rephrasings (nothing included came from them) and took 3 studies over the per-query limit for one query.
