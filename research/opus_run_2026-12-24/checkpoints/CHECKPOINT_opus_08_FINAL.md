# Final checkpoint and Fable handoff, Opus run 2026-12-24

Written 09:36 UTC. Start here; this replaces checkpoints 1 to 7 as the place to resume from. Run started 06:39 UTC and stopped early because more AI-coded evidence would add little.
**Status: this run is closed. The investigation is not complete.**

## Question
How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?

## Read in this order
1. RESEARCH_DECISION_MEMO.md in this folder: the four answers and the priorities.
2. L2_findings_v3.md and REDTEAM_L2.md: the main finding and the strongest attack on it.
3. L5_remove_conflict_findings.md, L4_safeguards_findings.md, L3_rule_durability_findings_v2.md, L1_diffusion_findings_v3.md.
4. FACTCHECK_L245.md and FACTCHECK_L13.md. They checked an earlier draft; the errors they list were corrected in the memo and Line 5 file.

## State of each line
- **1, sharing of growth.** US bottom-half after-tax growth lagged the average by 0.29 to 0.74 points a year, 1980 to 2019. In the median rich country the gap is near zero.
- **2, when profit does harm.** More likely where the provider gains by neglect: 46% against 14%. One test fixed in advance passed outside health care (0.78). Weak spots: full texts there 0.63 (p = 0.08), first sample 0.57 (p = 0.15), no clear lead over the coders' own guess.
- **3, which rules last.** About 20% of dollar amounts in US law are protected from inflation; the typical unprotected one has lost 53%.
- **4, safeguards.** Consequences 68%, information 53%, p = 0.065: not established.
- **5, removing the conflict.** Decision improved in 76% of 41 studies; welfare in 35% of 17, worse in 29%.

## Do not reuse
Findings files superseded by later versions: L1 v1 and v2, L2_contractibility_findings and its v2, L3 v1. Withdrawn claims: "growth explains 91 to 96%"; "the older rule does not predict"; the 0.65 quality score; "hidden caps outlast visible charges" as a finding.

## Exact next steps for Fable
1. **Human check of the key judgement.** Take 60 random non-cost rows from data/L2_holdout_studies.csv and data/L2_confirm_studies.csv. Show two people only setting_neutral, outcome_neutral and good_direction. For treatment_direction = weakens, ask about the reverse change. Question: "Would the provider earn or keep more by doing less on this outcome?" Compare with gain_from_neglect in L2_holdout_codes_A/B.csv and L2_confirm_codes_A/B.csv, matched through the two key files. Fix the pass mark first (suggested: 80% agreement).
2. **Reversed conflict.** Write a plan before searching. Collect studies that moved between volume, flat and mixed pay. Before seeing results, predict separately for outcomes hurt by doing too much and by doing too little.
3. **Effect sizes** for the Line 5 studies and for audits with penalties. Start from effect_size_text in L5_rows1.csv, L5_rows2.csv and L4_rows.csv.
4. **Link to shared prosperity.** Match high-conflict sectors to the bottom half's household spending.

## Rules that proved necessary
- Write predictions and test code before collecting. Test on studies the coders do not recognise.
- Hide results from coders, and check the wording of descriptions for hints.
- Give every line an independent audit and the main line a hostile review.
- Tell agents to stop when a site refuses access. Known slips: in Line 4, open copies found elsewhere were used for up to four studies, and one blocked page was opened with another tool (it only affected an exclusion). In Line 5, one paper was fetched by another route, then deleted and replaced by its public abstract.

## Files
- This Drive folder, plus evidence_bundle_08_final.zip: all data, code, outputs, plans, findings and checkpoints.
- Git: branch claude/stoic-allen-mdiqx4, folder research/opus_run_2026-12-24.
- WORK_LEDGER.md: work packages, observed usage, proposed register rows.
- Nothing is running. Nothing exists only in the session.
- Earlier research, checkpoints and the evidence register were not changed.

## Authorization needed before Fable starts
None for tasks 2 to 4 within a subscription budget. Task 1 needs two people, which is the owner's decision.
