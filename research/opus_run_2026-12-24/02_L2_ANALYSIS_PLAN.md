# Line 2 analysis plan (fixed before the study data were seen)

Written 2026-12-24 06:47 UTC. At this time no L2 data file existed in the run folder.

## Question
Does the contractibility rule predict where stronger profit or payment incentives harm people, on studies it was not built from?

## Blind coding
Two coders work separately. Each sees only row_id, setting_neutral, outcome_neutral and good_direction. They do not see sector labels, citations, effects or quotes. They code:
- payer: user / third_party / mixed
- enforced: was this outcome a basis for payment, penalty, licence loss or closure (yes/no)
- measured: was it measured at the time by someone other than the provider, and available to the payer (yes/no)
- user_judge: could users observe it before or soon after choosing (yes/partly/no)
- gain_from_neglect: does the treatment let the provider earn more by doing less on this outcome (yes/no)
- forecast: the coder's own guess of the result (benefit/null/harm)
- recognised: does the coder think they know the specific study (yes/no)
Disagreements are settled by a rule, not by discussion: the primary analysis averages over both coders' predictions, and results are also shown for each coder alone.

## Predictions
- Rule A (primary): predict HARM if payer is not "user" AND enforced = no AND user_judge is not "yes". Otherwise predict NOT HARM.
- Rule B: Rule A AND gain_from_neglect = yes.
- Rule C (broadest): predict HARM if enforced = no.
Outcome: harm versus not harm (null or benefit), as recorded from the study.

## Rivals
- Base rate: always predict the majority class.
- Sector only: predict the majority class of the row's sector, computed without the row's own study.
- Treatment type only: same, by treatment type (tests "private equity is the problem").
- Coder forecast: the coder's intuitive guess.

## Scoring
- Balanced accuracy, plus harm rate where predicted harm versus where not.
- Weighting: each study counts once (row weight = 1 / rows in the study).
- Uncertainty: bootstrap by study; permutation test that shuffles rule predictions across studies as blocks.
- Within-study test: in studies with both a predicted-harm and a predicted-not-harm outcome, how often is the predicted-harm outcome the worse one? This removes all sector and study differences.
- Robustness: drop rows seen only as abstracts, drop meta-analyses, drop recognised rows, leave one sector out.

## Decision rule
- SUPPORTED: balanced accuracy at least 0.65, permutation p below 0.05, and better than both the sector-only and treatment-only rivals.
- WEAK: better than the base rate but not than a rival.
- NOT SUPPORTED: otherwise.
The within-study test is reported whatever it shows.

## Known limits
Published studies over-represent significant effects. Model coders may recognise studies. The study assembler wrote the neutral descriptions knowing the results, so wording can leak them.
