# Hostile review of F1 to F4

**Verdict in one paragraph.** The arithmetic is sound: both F2 scripts reproduce, I found no bug that changes a headline, and pass marks were applied as written. Interpretation is weaker. F1 holds. F2's pass is thin, and its sector claims rest on few rows. F3's upper figure comes from an implausible bound. F4 is not independent: it ran in the same session as the work it reviews.

"My check" marks my own after-the-fact calculations. F2 was edited during review; I used the 05:40 version.

| Severity | File | What is wrong | Evidence | Fix |
|---|---|---|---|---|
| MUST FIX | F4 | "Independent review" omits that the reviewer is the same session with the model switched | 00_LAUNCH_RECORD: "same session and files as the 24 December run" | Retitle "second-model review, same session" |
| MUST FIX | F4, F3 | "Independent cross-check: consistent" and "range is roughly confirmed" are circular. 0.75 is also above 0.7, not "at the top of that range" | 24 December L1 findings already gave 0.29 and 0.74 from the same two sources | Say "same sources, reproduced" |
| MUST FIX | F3 | "Between a third and a half" depends on the 46% bound, which exceeds the 40.4% for Medicare plus **all** non-cash transfers | F3b_build.py pairs the 1979 minimum with the 2019 maximum (5,495 = 1,632 + 3,863), leaving no food aid | "About a third, probably no more than 40%" |
| MUST FIX | F2 | "In health care the question predicted which outcomes improved" rests on one row flagged as hinting | My check: without z148, 0.63 (p = 0.039) becomes 0.59 (p = 0.11) | Remove from the Answer |
| MUST FIX | F2 | "Outside health care, the question works in both directions" is too strong. Four of the 9 "pays less" outcomes are company efficiency (z012, z103, z104, z140), near the excluded spending outcomes | My check, without them: improvement 0.60 (p = 0.11), harm 0.69 (p = 0.014), overall main test 0.58 (p = 0.09) | Claim harm only; disclose this |
| MUST FIX | F2 | "The worry that flat pay breeds neglect looks overstated in health care" is not carried | Unplanned split, 16 studies, 52% unclear. The plan's condition was "rarely harmed"; 25% is not rare | "Not settled" |
| SHOULD FIX | F2 | An unfavourable planned result is left out: the "coin toss" mechanical rule scored 0.609 (p = 0.089) for harm, level with the headline 0.610 | F2_output.txt, T2. My check, same 35 studies: question 0.608 | Report it |
| SHOULD FIX | F2 | "Changing what a provider is paid for moves harm" is causal and general | My check, other sectors, both coders "more": 45% worse, 31% better | "Harm was more common where…" |
| SHOULD FIX | F2 | Strongest unaddressed alternative: outcome type. "Pays less" rows are largely efficiency and overuse; "pays more" rows are quality and service | F2_scored.csv | Add as main rival |
| SHOULD FIX | F2 | The amendment is called "fixed before any coding", but it enlarged the sample after seeing only 11 health harm rows | 12b, "What was seen" | Disclose |
| SHOULD FIX | F2 | The pass depends on averaging the coders | My check: coder A alone 0.599 (p = 0.065); B alone 0.621 (p = 0.024) | Add to fragility table |
| SHOULD FIX | F1 | "All 13 clear disagreements ran one way" follows figures for all 429 outcomes but holds only in the test frame | F1_rows.csv: across all rows, 15 disagreements, 14 one way, harm 47% (13 and 38% in the frame) | State the frame |
| SHOULD FIX | F1 | Interim look undisclosed: coder A's holdout was scored before the other three code files existed | F1_partial_output.txt, committed 05:04; resumed 05:08 | Disclose |
| SHOULD FIX | F4 | Correctness "Pass" is broad: study recording is unassessed, some figures untraced | F4's own text | Pass for calculations only |
| SHOULD FIX | F4 | Routing advice generalises from one maximum-effort coder, one file | F4 table; my check: 0.670 (maximum), 0.675 (High) | "One case; suggests" |
| NOTE | F2 | Price-cap and rate-of-return ranks and blend averaging are not in the plan | F2_test.py, ORD | Disclose |
| NOTE | F2 | The "independent reader" was an Opus agent, like the collectors | STATE_NOTES 05:26 | Say so |
| NOTE | F3 | The amendment's forecast (at least a third) goes unreported; the 31% bound leaves it open | 13b | Add |
| NOTE | F4 | "Eleven figures": the list has ten items | F4 text | Recount |
| NOTE | F1 | 322 of 323 holdout rows scored; the plan's coder-instruction caveat is missing | F1_output.txt; plan 11 | Add both |

**F4 marks.** Completeness, Judgement and Efficiency are justified by what F4 cites. Autonomy is acceptable. Reasoning rests on the reviewer's reading. Correctness should be narrowed. The sibling-model limit is stated honestly; the shared session is not.

**Blinding.** I read over 60 of 120 settings. Mild leaks only: outcomes split by subgroup or timing suggest contrasts (z009/z010, z126/z127), and some settings spell out the incentive ("keeps what it saves", z012, z103). The coder instruction does not state the hypothesis, but coders gave the neglect code and forecast in one pass, so the two are not independent.

**Numbers checked** (approximate)
- F1: 39 traced, 38 match (the "13" needs its frame).
- F2: 95 traced, all match.
- F3: 40 traced, all match data files or agents' summaries, except the "confirmed" range.
- F4: 25 traced; mismatches are "eleven" and the 0.75 placement.

**Not checked**
- Source papers and workbooks; F4's nine-output rerun.
- Memo figures 46%/14%, 54%, 0.63, 0.57 and 32%/33%.
- F1_rescore.py was read, not rerun.
