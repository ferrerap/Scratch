# F2 findings: the "reversed conflict" test

Fable run, 2026-12-25. Plan and pass marks: 12_F2_REVERSED_CONFLICT_PLAN.md and its amendment, fixed before any coding. Planned output: data/F2_output.txt. Checks added after seeing it: data/F2_output_unplanned.txt, labelled as unplanned below.

## The question
A provider can be paid per item, per case, per person or by salary. When that basis changes, does one question predict which results suffer: **does the new basis make it pay better than before to let this outcome slip?**

## Answer
**It passed the pre-set mark, but only just, and almost all of the signal is outside health care.** In health care the question predicted which outcomes improved, not which got worse.

## What was tested
- Collectors who were not told the prediction found 154 field studies of a change in payment basis: 80 in health care and 74 in other sectors (lawyers, contractors, utilities, sales staff, piece-rate workers and others).
- 120 studies had at least one outcome with a clear good direction, 255 outcomes in all. Two blind coders answered the question for each outcome without seeing results. They agreed on 90% (kappa 0.82).
- By plan, the main test left out activity and spending outcomes and every study a coder recognised. The coders recognised about half the studies, many of them classics. That left **53 studies and 86 outcomes**.

## Main result
Scores run from 0.50 (chance) to 1.00 (perfect). The p-value is the chance of a score at least this high if the question had no predictive value.

| Test, 53 studies | Score | p |
|---|---|---|
| **Main test:** harm, predicted by "neglect now pays more" | **0.61** (range 0.52 to 0.70) | 0.033 |
| Improvement, predicted by "neglect now pays less" | 0.66 | 0.0015 |
| The coders' own forecast of harm | 0.68 | 0.001 |
| The coders' own forecast of improvement | 0.71 | 0.0005 |

The pass mark was 0.60 with p below 0.05 and at least 30 studies.

| Coders' answer | Outcomes (studies) | Got worse | Improved |
|---|---|---|---|
| Both: neglect now pays more | 56 (36) | 40% | 24% |
| Neither said "more" | 26 (20) | 16% | 60% |
| Both: neglect now pays less | 17 (15) | 9% | 73% |

## Where it holds and where it does not

| | Health care, 32 studies | Other sectors, 21 studies |
|---|---|---|
| Harm, predicted by "pays more" | 0.53, p = 0.36. Harm 38% against 32% | 0.75, p = 0.005. Harm 44% against 3% |
| Improvement, predicted by "pays less" | 0.63, p = 0.039. Improved 47% against 19% | 0.70, p = 0.007. Improved 88% against 37% |

- **Hard results show no signal.** For deaths, complications, readmissions, defects and the like, the score is 0.52 (25 studies, p = 0.44). Half of those outcomes showed no clear change.
- **Flatter pay cut activity, as expected.** After a move to a coarser basis, activity fell in 46 of 89 results and rose in 20. After a move to a finer basis it rose in 23 of 38.
- **Flatter pay did not reliably harm the outcomes at risk.** Outcomes that suffer when a provider does too little got worse in 28% of cases after a move to coarser pay, improved in 31% and showed no clear change in 41% (41 outcomes, 25 studies). In health care alone the figures are 25%, 23% and 52% (unplanned split, 16 studies).
- **Outcomes that suffer when a provider does too much improved** in 88% of cases after a move to coarser pay. That rests on 8 outcomes in 6 studies.
- **The simple mechanical rule is no better than a coin toss.** "Coarser pay harms what suffers from too little and helps what suffers from too much" matched 58% of clear results (26 studies, range 38% to 77%).

## Two descriptive results to follow up
- **Other changes at the same time.** Where a coder expected harm, the outcome got worse in 25% of cases when the payment change came with some other change, against 52% when none was stated (18 and 22 studies). An unplanned test gives p = 0.085, or p = 0.004 if recognised studies are kept (23% against 53%). The other changes are a mixed bag: care management, competition, new working methods, a few pay-for-results schemes. Few are safeguards, so this does not show that safeguards work.
- **Blended pay.** Where the new basis was a blend and a coder expected harm, 67% got worse (8 outcomes, 6 studies), against 36% for a pure basis. Too few to conclude.

## An exploratory look at why health care differs
This was not planned. Studies were sorted by a keyword rule on their recorded design, with recognised studies kept so that there were enough cases.

| | Studies | Harm where predicted | Harm elsewhere | Score |
|---|---|---|---|---|
| Health care, randomised or with a comparison group | 30 | 29% | 13% | 0.57, p = 0.18 |
| Health care, no comparison group | 17 | 46% | 44% | 0.51, p = 0.51 |
| Other sectors, randomised or with a comparison group | 24 | 53% | 16% | 0.68, p = 0.022 |

A third of the health-care studies had no comparison group. They reported harm for almost half of all outcomes, whatever the prediction. Among the better-designed health-care studies the pattern points the predicted way but is not established. This is a lead for the next test, not a finding.

## How fragile the main result is
| Change | Score | p |
|---|---|---|
| Leave out the 2 outcomes whose wording a coder flagged as hinting (planned) | 0.59 | 0.08 |
| Keep recognised studies, 105 studies (planned) | 0.62 | 0.002 |
| Only studies read in full, 9 studies (planned) | 0.58 | 0.46 |
| Drop recognised outcomes one by one, not whole studies (unplanned) | 0.57 | 0.10 |
| Drop any one study (unplanned) | 0.60 to 0.64 | |
| Same test with a stricter shuffle, which swaps predictions only between studies with the same number of outcomes (unplanned) | 0.61 | 0.027 |

## What this means
- **Outside health care, the question works in both directions.** Changing what a provider is paid for moves harm to the results the new basis makes cheap to neglect, and improves the results it stops rewarding neglect of.
- **In health care, this test gives no support to yesterday's explanation** for the bad results after conflicts were removed: that a reward for doing too much was replaced by a reward for doing too little. Outcomes did get worse in about a third of cases, but the question did not tell which.
- **The worry that flat pay breeds neglect looks overstated in health care.** Activity fell, yet the outcomes at risk got worse about as often as they got better.
- **The question again did no better than the coders' own forecast.** As on 24 December, its value is as a simple rule, not as a better predictor than informed judgement.

## Checks
- An independent reader re-read 40 recorded outcomes. Of the 38 it could settle, 37 matched the collectors' record and none was opposite. Most were read from the same abstracts, so this checks the recording, not the papers' fuller results.
- Every recorded result is consistent with its recorded direction (all 255 outcomes).

## Limits
- Most studies were read only as abstracts. Only 9 studies in the main test were read in full.
- Collectors and coders are AI models of related families. The coders recognised half the studies and may half-remember others.
- The main test passed narrowly. The other results are descriptive and are not corrected for the number of comparisons.
- Results are counted as better or worse, not by size. Published studies lean towards clear effects.
- The mechanical rule could not be applied to 31 of the 86 outcomes. For 17 the direction of the move was unclear (a blend, or a change within one basis). For 14 the coders disagreed on the kind of outcome or could not name it.
- Collector slips are logged in the checkpoint. One collector exceeded its limit on rewording queries and took 3 studies too many for one query. In one batch a collector asked a refusing site again and tried other hosts for two papers; neither study was used. In another, two links led to publishers that had already refused; nothing was obtained.
