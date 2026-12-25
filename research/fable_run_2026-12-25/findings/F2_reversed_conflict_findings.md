# F2 findings: the "reversed conflict" test

Fable run, 2026-12-25. Plan and pass marks: 12_F2_REVERSED_CONFLICT_PLAN.md and its amendment. Planned output: data/F2_output.txt. Checks added after seeing it, including those a hostile reviewer asked for: data/F2_output_unplanned.txt. They are labelled as unplanned below.

## The question
A provider can be paid per item, per case, per person or by salary. When that basis changes, does one question predict which results suffer: **does the new basis make it pay better than before to let this outcome slip?**

## Answer
**It passed the pre-set mark, but only just, and the pass is fragile.** One part holds up: outside health care, outcomes got worse far more often where the new basis made neglect pay more. In health care the question did not predict harm.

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

## How fragile the main result is
Five of the nine variants below put the main test under its mark. Four keep it above.

| Change | Score | p |
|---|---|---|
| Leave out the 2 outcomes whose wording a coder flagged as hinting (planned) | 0.59 | 0.08 |
| Leave out 4 outcomes that measure a company's own efficiency (unplanned, reviewer's check) | 0.58 | 0.08 |
| Drop recognised outcomes one by one, not whole studies (unplanned) | 0.57 | 0.10 |
| Coder A's answers alone (unplanned, reviewer's check) | 0.60 | 0.055 |
| Coder B's answers alone (unplanned, reviewer's check) | 0.62 | 0.027 |
| Keep recognised studies, 105 studies (planned) | 0.62 | 0.002 |
| Only studies read in full, 9 studies (planned) | 0.58 | 0.46 |
| Drop any one study (unplanned) | 0.60 to 0.64 | |
| Stricter shuffle, swapping predictions only between studies with the same number of outcomes (unplanned) | 0.61 | 0.027 |

The four efficiency outcomes are technical efficiency, scale efficiency, company efficiency and productivity after a move to price caps or fixed prices. They sit close to the spending outcomes the plan excluded, and all four improved as predicted.

## Where it holds and where it does not

| | Health care, 32 studies | Other sectors, 21 studies |
|---|---|---|
| Harm, predicted by "pays more" | 0.53, p = 0.36. Harm 38% against 32% | 0.75, p = 0.005. Harm 44% against 3% |
| Improvement, predicted by "pays less" | 0.63, p = 0.039. Improved 47% against 19% | 0.70, p = 0.007. Improved 88% against 37% |

- **Harm outside health care is the robust part.** Without the four efficiency outcomes it still scores 0.69 (p = 0.014), and under the other variations tried it scores 0.73 to 0.77 (unplanned). It is a tilt, not a law: where both coders said neglect now paid more, 45% of outcomes got worse and 31% got better (21 outcomes, 13 studies).
- **Both improvement results are weak.** In health care the score falls to 0.59 (p = 0.11) without one outcome flagged as hinting. Outside health care it falls to 0.60 (p = 0.11) without the four efficiency outcomes.
- **Hard results show no signal.** For deaths, complications, readmissions, defects and the like, the score is 0.52 (25 studies, p = 0.44). Half of those outcomes showed no clear change.
- **Flatter pay cut activity, as expected.** After a move to a coarser basis, activity fell in 46 of 89 results and rose in 20. After a move to a finer basis it rose in 23 of 38.
- **Whether flatter pay harms the outcomes at risk is not settled.** Outcomes that suffer when a provider does too little got worse in 28% of cases after a move to coarser pay, improved in 31% and showed no clear change in 41% (41 outcomes, 25 studies). In health care alone the figures are 25%, 23% and 52% (unplanned split, 16 studies).
- **Outcomes that suffer when a provider does too much improved** in 88% of cases after a move to coarser pay. That rests on 8 outcomes in 6 studies.
- **A simple mechanical rule did as well as the coders' judgement.** The rule is: coarser pay harms what suffers from too little and helps what suffers from too much. Where it could be applied (35 studies) it scored 0.61 for harm (p = 0.09), and the coders' answers scored 0.61 on the same outcomes. Among clear results it matched 58% (26 studies, range 38% to 77%).

## The main rival explanation
**Outcome type.** The coders said "pays more" for 50 of the 62 quality and service outcomes, and "pays less" mostly for efficiency and overuse outcomes. Most changes also went the same way, towards coarser pay. So these data cannot tell "the incentive changed direction" apart from "quality suffers more often than efficiency after any payment reform". Only 10 outcomes come from moves towards finer pay. A test that can separate the two needs many more of those.

## An exploratory look at why health care differs
This was not planned. Studies were sorted by a keyword rule on their recorded design, with recognised studies kept so that there were enough cases.

| | Studies | Harm where predicted | Harm elsewhere | Score |
|---|---|---|---|---|
| Health care, randomised or with a comparison group | 30 | 29% | 13% | 0.57, p = 0.18 |
| Health care, no comparison group | 17 | 46% | 44% | 0.51, p = 0.51 |
| Other sectors, randomised or with a comparison group | 24 | 53% | 16% | 0.68, p = 0.022 |

A third of the health-care studies had no comparison group. They reported harm for almost half of all outcomes, whatever the prediction. Among the better-designed health-care studies the pattern points the predicted way but is not established. This is a lead for the next test, not a finding.

## Two descriptive results to follow up
- **Other changes at the same time.** Where a coder expected harm, the outcome got worse in 25% of cases when the payment change came with some other change, against 52% when none was stated (18 and 22 studies). An unplanned test gives p = 0.085, or p = 0.004 if recognised studies are kept (23% against 53%). The other changes are a mixed bag: care management, competition, new working methods, a few pay-for-results schemes. Few are safeguards, so this does not show that safeguards work.
- **Blended pay.** Where the new basis was a blend and a coder expected harm, 67% got worse (8 outcomes, 6 studies), against 36% for a pure basis. Too few to conclude.

## What this means
- **Outside health care, harm was far more common where the new payment basis made neglect pay more.** This is an association across studies. It does not show that the payment change caused the harm in any one case.
- **In health care nothing is established.** The question did not predict harm, and its prediction of improvement depends on one outcome.
- **This test gives no support to yesterday's explanation** for the bad results after conflicts were removed in health care: that a reward for doing too much was replaced by a reward for doing too little.
- **The question did no better than the coders' own forecast, or than the mechanical rule.** The forecast is not an independent yardstick, because each coder gave it in the same pass as the answer.

## Checks
- A second reader re-read 40 recorded outcomes. Of the 38 it could settle, 37 matched the collectors' record and none was opposite. The reader was an Opus agent, the same model as the collectors, and it mostly read the same abstracts. So this checks the recording, not the papers' fuller results.
- Every recorded result is consistent with its recorded direction (all 255 outcomes).
- A hostile reviewer reran both analysis scripts and reproduced the outputs. It found no error that changes a headline number. Its criticisms of the interpretation are taken up above.

## Departures from the plan
- **The sample was enlarged before coding.** The first health-care batch gave only 11 outcomes that got worse. A second batch was added in both sectors before any blind coding. The amendment records what had been seen.
- **Details settled in the test code, not in the plan text.** For the mechanical rule, price caps were ranked with pay per case and rate-of-return rules with pay per item, and blended bases were averaged. The code was written before the data.
- **Coders worked at High effort,** approved by the owner after the first coders at maximum effort ran too long.

## Limits
- Most studies were read only as abstracts. Only 9 studies in the main test were read in full.
- Collectors and coders are AI models of related families. The coders recognised half the studies and may half-remember others.
- A few settings in the blind file spell out the incentive, for example that the provider "keeps what it saves". Some outcomes split by subgroup or timing hint at a contrast.
- The results are not corrected for the number of comparisons.
- Results are counted as better or worse, not by size. Published studies lean towards clear effects.
- The mechanical rule could not be applied to 31 of the 86 outcomes. For 17 the direction of the move was unclear (a blend, or a change within one basis). For 14 the coders disagreed on the kind of outcome or could not name it.
- Collector slips are logged in the checkpoint. One collector exceeded its limit on rewording queries and took 3 studies too many for one query. In one batch a collector asked a refusing site again and tried other hosts for two papers; neither study was used. In another, two links led to publishers that had already refused; nothing was obtained.
