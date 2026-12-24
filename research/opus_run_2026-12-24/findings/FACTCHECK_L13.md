# Fact-check: Research Decision Memo, Lines 1 and 3, plus the memo as a whole

Memo version checked: 09:32:26 UTC, 7,465 bytes. Read-only check; nothing in the run folder was changed.
"Recomputed" = I ran numbers from the CSVs or the saved raw files. "Traced" = matched to a findings or output file only.
Note: no findings/L3_*v2* file exists on disk. L3_rule_durability_findings.md calls itself version 2 and was used.

## Verdict
No wrong number was found for Lines 1 or 3. The faults are one false scope statement, several statements stronger than their support, missing caveats, undefined terms and three unfilled links.

## Line 1

| # | Memo claim | Result | Status |
|---|---|---|---|
| 1 | Gap 0.3 to 0.7 points a year, 1980-2019 | After tax: AS 0.29, survey 0.45, PSZ 0.74 | Correct, recomputed; memo does not say "after tax". Before tax: 0.65 (AS) to 1.01 (PSZ). PSZ cash after tax: 0.84 |
| 2 | Bottom half lagged the average | True on all sources from 1980 | Correct, recomputed. On AS from 2000 the bottom half is 0.04 ahead |
| 3 | US largest after-tax share fall of 24 | -0.74; next is Italy -0.24 (WID) | Correct, recomputed, 1980-2019 only. From 1985 the US is second on this measure (Korea first), third on disposable income |
| 4 | Size and timing disputed | Yes | Correct |
| 5 | Post-1985 gap: sources disagree | From 1985: PSZ 0.43, AS 0.12 | Correct, recomputed |
| 6 | "Over 90%" withdrawn | Was 0.91 before tax, 0.96 after | Correct, recomputed. The quoted sentence omits "in bottom-half growth" |
| 7 | Result almost automatic | Shuffled mean 0.83 and 0.88, lowest 0.71 and 0.75 | Correct, recomputed |

## Line 3

| # | Memo claim | Result | Status |
|---|---|---|---|
| 8 | About 20% protected | 19.9% weighted, 313 in-scope amounts of 360 sampled | Correct, recomputed |
| 9 | Typical unprotected amount lost about half | Median -53%, last set 1996 | Correct, recomputed |
| 10 | One general statute protects many fines | 23 of 91 sampled fines coded as covered; 32 of 33 tax-code fines unprotected | Correct; coverage is coder-assumed, agency practice not checked |
| 11 | Single index, no fallback | Statute text in the saved US Code uses the October CPI in both terms of the formula; no fallback in the passage read | Correct, checked in raw text |
| 12 | "Failed in 2026" | Findings: OMB cancelled the 2026 rise | Traced only; a text search found no saved copy of memo M-26-11. One annual rise was missed, earlier rises stand |
| 13 | Most fixed amounts lose value without a vote | About 80% unprotected | Correct for federal statutes. Not tested: whether the amounts still bind |
| 14 | Payer-side erosion prediction contradicted | 36% against 17%; gap 19 points, interval 6 to 33, p = 0.012 | Correct, recomputed; meets the contradiction rule in the plan |
| 15 | "Because of one general statute" | Without it: 8% against 13% | Supported, but exploratory. Tax-code payer amounts are protected less often (4% against 17%) |
| 16 | Hidden carbon charges outlast visible: not supported | 7/29 against 9/88, p = 0.07; without Canada 3/22 against 7/73, p = 0.69; second coder and audited fates 6/32 against 9/85, p = 0.35 | Correct, recomputed. The findings also say "not refuted" |

## Other lines, traced or spot-checked

| # | Claim | Status |
|---|---|---|
| 17-22 | 46%, 14%, 54%; 156 studies; 0.78 | Match L2_pool_all_output.txt |
| 23 | "Far better" than the older rule | 0.68 against 0.55 pooled afterwards; 0.78 against 0.67 in the fresh sample, where the red team put the lead at -0.07 to 0.29 |
| 24 | "Profit does harm mainly where neglect pays" | 69% of harm (study-weighted) falls in conflict rows, 23% in no-conflict rows. Fair |
| 25-28 | 76% of 41; 35% of 17; three of four; one kind of coder | Match. The 29% that got worse is not given |
| 29-32 | 68% against 53%, p = 0.065; 80%, unplanned | Match L4_output.txt |
| 33 | Deaths and complications not predicted | Match (0.54, p = 0.30). Pooled score is 0.62, p = 0.02 |
| 34 | Older rule: none in health, modest elsewhere | Match |
| 35 | Measuring without consequences | 32% against 33% harm: match, but a comparison of settings |
| 36 | Private equity | Match (0.55) |
| 37 | "Poorer countries, outside Chinese hospitals" | **False.** About 40 of 144 Line 4 studies are from India, Brazil, Uganda, Tanzania, Indonesia and others; Line 5 has Indian auditor studies |
| 38 | "The 41 conflict-removal studies" | Imprecise: 62 studies; 41 measured the decision, 17 welfare |
| 39 | Agreement at least 91% each time | Match: lowest is 32 of 35 |
| 40 | Referee forced three corrections | Match |
| 41 | Leaving out copied papers did not change Line 4 | Match (p = 0.051) |
| 42 | Line 5 health: 8 studies | Match |

## Memo as a whole
- **Four questions:** all answered, in order. Priorities give a reason and a condition that would change the view.
- **Completeness:** it says plainly that the investigation is not complete. Good.
- **Table against text:** no contradictions. The US growth finding has no "Supported" row. Carbon charges appear only in the table, with no number, link or explanation.
- **Terms a new reader cannot follow:** "Line 2, 4, 5" (never defined), "Fable", "the earlier dossiers", "studies the coders did not recognise", "score 0.78" (of what), "hostile referee".
- **Links:** L5_LINK, FINAL_LINK and BUNDLE_LINK are placeholders. Existing Drive links were not opened.

## Errors
1. Section 3, item 6: evidence from poorer countries is not limited to Chinese hospitals.
2. Three placeholder links.
3. Priority 3: "the 41 conflict-removal studies" should be 62, or say what the 41 are.

## Overclaims
1. "Partly because a new rule can create a new conflict" is stated as fact. The Line 5 file calls it "suggested by the data and not tested"; it rests on three studies.
2. "Fixes the decision more reliably than the result": on welfare the gap has p = 0.058, and Lines 4 and 5 together show none (p = 0.87).
3. "Contradicted: measuring is enough". Line 2 says this is not proof of cause, and in Line 4 information alone improved outcomes in 53% of studies.
4. "Far better than the earlier dossiers' rule": see row 23.
5. "Failed in 2026": one annual rise was cancelled.
6. "Harm follows": under a conflict 46% got worse, so harm is not the usual result.

## Omissions
1. The median rich country shows almost no after-tax shortfall (0.01 with public services, 0.13 on disposable income). The Line 1 file treats this as the main lesson for the project: a US problem, not a general one.
2. "Who gains" has no clear lead over the coders' own guess (0.72 against 0.70), and full texts in the fresh sample give 0.63, p = 0.08.
3. Welfare got worse in 29% of the 17 studies.
4. "After taxes and transfers", and dependence on the 1980 start, are missing from the US paragraph.
5. Tax-code fines are almost all unprotected, and coverage of other fines was assumed.
6. Definitions of the five lines, the score and Fable.

## Not checked
OMB memo itself, Drive links, survey microdata, coding of individual studies, and any web source.
