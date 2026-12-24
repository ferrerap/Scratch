# Checkpoint 1, Opus run 2026-12-24

Written 07:03 UTC. Run started 06:39 UTC, hard stop 13:38 UTC, closeout begins 13:05 UTC at the latest.
Status: RUNNING. This file is meant to be enough to resume from on its own.

## Question and scope
How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity? This run works on three lines (reasons in 01_LINES_OF_INQUIRY.md):
1. Do gains from growth reach the bottom half, and is the US unusual?
2. Can a simple rule (who pays, is the outcome paid or enforced, can users judge it) predict where stronger profit incentives harm people?
3. Which aligning rules last, and how do they fail?

## Done
- **Line 1, first pass (computed by the coordinator, not yet audited).** File: L1_diffusion_findings_v2.md.
  - US bottom-half income grew at 0.45 to 0.78 of the average rate after tax, 1980 to 2019, depending on the data source. All three sources agree on the direction; the size is disputed.
  - After 2000 two of three sources say the shortfall continued; Auten-Splinter says it largely stopped.
  - Across 24 rich countries the median bottom-half share barely moved after tax. The US is worst or second worst.
  - Differences in average growth explain most of the differences in bottom-half growth, but this falls to 57% to 69% without South Korea, Ireland and Luxembourg.
- **Line 3, evidence tables (one coder, not yet audited).** File: L3_durability_evidence.md. 117 carbon-pricing instruments, 16 OECD wealth-tax spells, soda taxes, congestion charges, US un-indexed parameters.
  - Visible consumer carbon charges were reversed 7 of 29 times against 9 of 88 for others, but without Canada 3 of 22 against 7 of 73. The earlier dossier claim that firm-level caps survive where visible charges fail is not supported in the full population.
  - Un-indexed US rules lost 36% to 81% of real value (an illustrative list, not a population).
- **Line 2, data assembled.** 440 outcome rows from about 180 studies in two files. Plan fixed 06:47 UTC, amendments 07:03 UTC (03_L2_PLAN_AMENDMENTS.md).

## In progress
- Line 2 blind coding: two coders, three batches each, at most three agents at once. Workflow run wf_f8146bd6-785. Output goes to the session scratch folder and is copied to data/L2_codes_{A,B}_{1,2,3}.csv.

## Not started
- Run code/L2_contractibility_test.py on the codes; write the Line 2 findings.
- Independent audit of Line 1 numbers, Line 2 sign codes and Line 3 ended cases.
- Second blind reader for the "household visible" code in Line 3.
- Research Decision Memo.

## Known limits so far
- No finding of this run has been independently checked yet. Uploads returned matching file sizes; contents are being read back from this checkpoint on.
- Assemblers knew the results when writing setting descriptions, so wording could leak. Many studies were seen as abstracts only.
- Sites that refused access (NBER, CBO, Oxford, IMF, BLS and others) were not worked around.

## Resources (observed)
- Evidence-assembly workflow: 3 agents, 619,543 subagent tokens, 300 tool calls, about 17.5 minutes.
- Subscription limit: status "allowed", weekly window resets 2026-12-28 04:00 UTC, overage off (read early in the run). No percentage is shown to the session.
- No paid API, no purchased resets, no model change.

## Decisions
- Did not follow the older checkpoint's "verify dossiers 02 to 14 first"; testing the claims that carry most weight was judged more valuable.
- Cost, volume and placebo rows are left out of the main Line 2 sample, with the all-rows version reported alongside.

## How to resume
1. Read this file, 02_L2_ANALYSIS_PLAN.md and 03_L2_PLAN_AMENDMENTS.md.
2. Get data and code from evidence_bundle_01_data_and_code.zip in this folder, or git branch claude/stoic-allen-mdiqx4, folder research/opus_run_2026-12-24.
3. If data/L2_codes_* files are missing, rebuild the blinded input with code/L2_make_blind.py (fixed seed) and repeat the coding.
4. Run: python3 -I code/L2_contractibility_test.py data
5. Continue with "Not started" in order.

Authorization needed: none now. New runs, model changes or wider scope need the owner's approval.
Data handling: public sources only; no private data; nothing earlier was changed or deleted.
