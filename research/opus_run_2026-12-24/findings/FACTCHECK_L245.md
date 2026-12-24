# Fact-check: Lines 2, 4 and 5

Checked against stored CSV files and outputs in opus_run_2026-12-24. "Recomputed" means from the CSV with separate code; p-values and intervals come from stored outputs unless noted.

**Side effect to know about:** rerunning the stored script L5_final_test.py rewrote data/L5_final_scored.csv in the run folder at 09:33:43 UTC. The content is identical to the committed version (same git hash); only the file time changed.

60 claims checked.

| # | File | Claim | Source | Verdict | Corrected value or note |
|---|---|---|---|---|---|
| 1 | Memo | Got worse 46% with conflict vs 14% without | L2 three scored files, recomputed | Correct | 0.46 / 0.14, study-weighted, 383 outcomes |
| 2 | Memo | 156 studies the coders did not recognise | same | Correct | 36 + 81 + 39 |
| 3 | Memo | Without conflict, 54% improved | same | Correct | 0.54 |
| 4 | Memo | Primary test in fresh sample outside health: 0.78, fixed in advance | L2_confirm_scored.csv; plan 07 | Correct | 0.775, 39 studies, 85 rows |
| 5 | Memo | "Far better" than the earlier rule on 156 studies | L2_pool_all; REDTEAM_L2 | Overclaim | 0.68 vs 0.55 pooled afterwards. In the third sample 0.78 vs 0.67; red team gives lead interval -0.07 to 0.29 |
| 6 | Memo | Profit does harm "mainly where neglect pays" | L2 pool; labels output | Overclaim | First set 0.57 (p=0.15) and third-sample full texts 0.63 (p=0.08) are not mentioned |
| 7 | Memo | Holds for quality outcomes | stress/L2_labels_output.txt (read, not rerun) | Correct, pooled | 0.66, 88 studies; holdout alone 0.61 |
| 8 | Memo | Does not predict deaths/complications in mostly health sample | same | Correct | 0.54, p=0.30 |
| 9 | Memo | Older rule: no signal in mostly health studies, modest elsewhere | L2_pool_all | Correct | 0.51 (p=0.37); 0.67 (p=0.002) |
| 10 | Memo | Private equity: question does not separate good from bad | L2_holdout_output.txt | Correct, small | 0.55, 10 studies |
| 11 | Memo | Measured outcomes without consequences fared no better | L2 codes, recomputed | Correct as a count | Harm 0.32 measured vs 0.33 unmeasured (holdout + third); 0.34 vs 0.31 all three |
| 12 | Memo | Status "Contradicted": measuring is enough | L2 v3; L4_rows | Overclaim | Comparison across settings, "not proof of cause" in L2 v3. Line 4: published results improved 53%, private feedback 51% |
| 13 | Memo | Coders in every sample were the same kind of model | findings | Consistent, not testable from data |  |
| 14 | Memo | Removing a conflict: decision improved in 76% of 41 studies | L5_rows minus duplicates, recomputed | Correct | 0.76, 41 studies, 55 rows |
| 15 | Memo | Described as studies of removing a conflict | L5_rows notes | Overclaim | 12 of 41 rest on a reverse change or contrast with the sign flipped (my count from the notes). The share improved is about the same with or without them |
| 16 | Memo | Welfare improved in 35% of 17 | L5_final_scored.csv, recomputed | Correct | 0.353; worse 0.294 |
| 17 | Memo | Decision fixed "more reliably than the result" | L5_final_output.txt | Overclaim | Like-for-like gap 25 points, p=0.06, interval -0.51 to 0.01 |
| 18 | Memo | 3 of 4 worse health studies swapped volume pay for flat pay | L5_rows R1-082, R1-091, R2-008 | Wrong for Quebec | Quebec was mixed pay: per diem plus on average 41% of the fee. Medicaid row is flagged by its collector as a swap of conflicts, pay change seen only in search text |
| 19 | Memo | Mixed payment "was not tested here" | L5_rows R1-082 to R1-088 | Wrong | Echevin 2025 (mixed compensation) and Dumont 2008 both test it; Echevin found rehospitalisation +17.8% and deaths +6.2% |
| 20 | Memo | Removal more promising in finance and pollution than health | L5_final_scored.csv | Correct, thin | Finance 3 of 4 improved; pollution-type 2 of 2; health 1 of 8 |
| 21 | Memo | Safeguards with consequences 68% vs information 53%, p=0.065 | L4_rows.csv; L4_output.txt | Correct | 0.68 (53) vs 0.53 (68); p read from output |
| 22 | Memo | Audits with penalties 80%, comparison unplanned | L4_rows.csv, recomputed | Correct | 0.80, 30 studies; only 1 is about health |
| 23 | Memo | Leaving alternative copies out of Line 4 does not change verdict | L4_output.txt | Correct | gap 0.16, p=0.051, 4 studies |
| 24 | Memo | Lines 2, 4, 5 audits agreed at least 91% each time | all audit files, recomputed | Correct | 48/48, 39/40, 40/41; 36/38 (one of the two misses is "unknown"); 32/35; 87/90 |
| 25 | Memo | Lines 2, 4, 5 count studies, not size | code | Correct |  |
| 26 | Memo | "Poorer countries, outside Chinese hospitals" unanswered | country columns | Wrong as worded | Line 4 has India 6, Brazil 5, Uganda 3, Indonesia 3 and others; Line 2 third sample has Bolivia, Madagascar, Ghana, Tanzania, Uganda. Not analysed separately |
| 27 | Memo | US, Chinese and European studies dominate | country columns | Broadly correct | Line 5: US 26, China 10 of 62 |
| 28 | Memo | Line 5 health results rest on 8 studies, seen after the data | final output; plan 10 | Correct |  |
| 29 | Memo | 41 conflict-removal studies need effect sizes | L5_rows | Imprecise | 41 is studies with a targeted decision; 57 non-disclosure studies in all |
| 30 | Memo | Hostile referee recomputed scores, three corrections | REDTEAM_L2; L2 v3 | Correct | The memo does not say the referee is an AI agent |
| 31 | L5 | 62 studies, 149 rows | L5_rows minus duplicates | Correct |  |
| 32 | L5 | Plan 09 fixed before searching | plan 09; file times | Partly wrong | The second route (24 named reforms) was added after the OpenAlex list was seen, before screening; it supplies 23 of the 41 studies |
| 33 | L5 | Plan 10 fixed before the follow-up check | plan 10 | Correct | It was written after seeing Line 5 totals and rows, which the plan says |
| 34 | L5 | Decision: 76% (64% to 87%), worse 2% | L5_output.txt; share recomputed | Correct |  |
| 35 | L5 | Welfare: 35% improved, 29% worse, 17 studies | recomputed | Correct |  |
| 36 | L5 | Shift or lost access: worse in 23 of 29 | L5_output.txt | Correct | Counts a study if any such row is worse |
| 37 | L5 | Outcomes sorted by two readers who saw no results | plan 10; index file has no effects | Consistent |  |
| 38 | L5 | R1 on each route 81% and 72%; 78% without doubtful | L5_output, _strict | Correct |  |
| 39 | L5 | R2: 34% vs 76%; about ten rows are spending | L5_final_scored.csv | Correct | 10 of 27 rows |
| 40 | L5 | On welfare alone the gap is 25 points, p=0.06 | L5_final_output.txt | Correct, baseline hidden | Baseline is 60% (39 studies, blind label, includes side rows), not the 76% shown above it |
| 41 | L5 | R4: 76% vs 78% | L5_output.txt | Correct | 32 vs 9 studies |
| 42 | L5 | Across Lines 4 and 5: welfare 59%, behaviour 58%, p=0.88 | final output | Correct |  |
| 43 | L5 | Line 4: welfare 67%, behaviour 57%, p=0.17 | final output | Correct |  |
| 44 | L5 | "The shortfall is confined to conflict removal" | L5_final_scored.csv, recomputed | Wrong as stated | Planned question F2 (same studies): welfare 38% vs behaviour 64%, 25 studies, lower in 9, higher in 2. Line 4 alone 42% vs 62%. Line 4 health 54% vs 60% |
| 45 | L5 | Health: 1 of 8 improved, 4 of 8 worse | recomputed | Correct | Without the studies marked doubtful: 0 of 5 improved, 2 worse |
| 46 | L5 | The one health improvement is a simulated ban | R1-080 | Correct | It measures consumer surplus, not health |
| 47 | L5 | Other sectors: 5 of 9 improved, 1 worse | recomputed | Correct |  |
| 48 | L5 | Examples: auditors, loan defaults, flat-fee portfolios | R1-033, R2-032, R2-019 | Correct | Loan study moved from salary to volume pay (flipped); flat-fee clients chose to switch |
| 49 | L5 | Three worse studies replaced volume pay with "salary, per-diem or fixed payment" | R1-082, R1-091, R2-008 | Incomplete | Quebec kept part of the fee |
| 50 | L5 | "Flat pay reverses the conflict" | same | Overclaim | Headed "not tested" but then stated as fact |
| 51 | L5 | Fourth study compares physician-owned cardiac hospitals | R1-064 | Correct | Reverse contrast, flipped |
| 52 | L5 | Chinese mark-up ban: other spending offset most of the drug saving | R1-019 to R1-059, R2-015 to R2-017 | Broadly correct | Total cost unchanged in most, higher in two, lower for outpatients in one |
| 53 | L5 | 58 of 62 moderate; half abstracts only | L5_output.txt | Correct | 30 of 62 abstracts |
| 54 | L5 | 10 of 20 audited decisions debatable | L5_audit.csv | Correct |  |
| 55 | L5 | Nulls: almost none precise | final_audit files | Correct | 3 of 27; 14 no, 10 unknown |
| 56 | L5 | Two on one Beijing pilot, two on one Quebec reform; two finance ban studies disagree | L5_rows | Correct | Wang and Zeng; Echevin and Dumont; BVI and Sebastian |
| 57 | L5 | Agreement 32 of 35 and 87 of 90 | audit files, recomputed | Correct | 4 further rows could not be judged |
| 58 | L5 | "Differences concern which direction counts as good" | L5_audit; final_audit comments | Wrong for the second audit | True for the first three. The second three concern the measure used, a marginal effect and the comparison arm |
| 59 | L5 | Outcome labels 96% agreement | final_kind_A, _B | Correct | 0.96 |
| 60 | L5 | No usable study for investor-paid ratings, Australian advice reform, US recruiters | L5_reform1.csv, L5_reform2.csv | Correct | No hit kept in any of the three, first results page only |
