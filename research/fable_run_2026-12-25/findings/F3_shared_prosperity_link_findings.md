# F3 findings: how much of the bottom half's gain is health care paid by government?

Fable run, 2026-12-25. Plan: 13_F3_SHARED_PROSPERITY_LINK_PLAN.md and its amendment (13b). Data: data/F3_results.csv and data/F3b_results.csv. Code: code/F3_build.py and code/F3b_build.py. The second script was rerun and reproduces its results file; the first source's headline figures were checked against the source sheet by hand.

## Answer
**About a third on both of two rival sets of estimates, and probably no more than two fifths. Not most.** The plan stated in advance that health care would account for most of the bottom half's measured income growth. That was wrong.

The two research teams disagree sharply about how fast the bottom half's income grew. They roughly agree on the share of the gain that is government-paid health care.

| Bottom half of the US population | Piketty, Saez and Zucman | Auten and Splinter |
|---|---|---|
| Period | 1980 to 2019 | 1979 to 2019 |
| Income after taxes and transfers, start | 22,021 | 13,257 |
| Income after taxes and transfers, end | 27,917 | 23,360 |
| Real growth | 26.8% (0.61% a year) | 76.2% (1.43% a year) |
| Medicare and Medicaid as a share of the gain | 35.5% | 31% to 40% |
| Growth without them | 18.2% (0.43% a year) | about 51% to 57% |
| Average growth for everyone | 1.36% a year | 1.77% a year |
| Gap between the average and the bottom half | 0.75 points a year | 0.35 points a year |

- **Units differ.** Piketty, Saez and Zucman: 2018 dollars per adult, national income, which includes spending such as defence and schools. Auten and Splinter: 2019 dollars per person, without that spending.
- **Why the second source gives a range.** It shows Medicare by income group but not Medicaid. Medicare alone is 11.8% of the bottom half's gain. Medicare plus all other non-cash aid, which includes Medicaid and food assistance, is 40.4%. The lowest share consistent with the national totals is 31%. A logical ceiling of 46% exists, but it would require every dollar of non-cash aid to the bottom half in 2019 to be Medicaid, so 40% is the sensible upper figure.
- **For everyone,** the share is about 15% on both sets of estimates (15.1%, and 13.3% to 14.8%).

## What it means for the project
- **About a third of the bottom half's measured gain since 1980 arrived as health care.** That is the sector where the 24 December evidence found the conflict of interest most often. Both sources value the care at what it cost, so what it is worth to the people who receive it depends on what the spending buys.
- **The gain is not only health care.** The bottom half's cash income also grew: by 25% on the first source, and by 51% on the second after removing Medicare and every non-cash transfer.
- **Removing health care does not close the gap to the average.** On the first source the gap stays at about 0.8 points a year. On the second it widens to between 0.5 and 0.6, because the bottom half's growth falls by more than the average's.

## What was forecast in advance
| Forecast | Result |
|---|---|
| Health care is most of the bottom half's gain (plan) | Wrong: about a third |
| Auten and Splinter show faster bottom-half growth than Piketty, Saez and Zucman (amendment) | Right: 76% against 27% |
| On Auten and Splinter, the health share is at least a third (amendment) | Not settled: 31% to 40% |
| Lower-income households spend a smaller share of their own budgets on the high-conflict sectors than the economy as a whole (amendment) | Not tested: no data |

## This is a reproduction, not a new confirmation
The 24 December run used the same two sources for its estimate of the gap between average and bottom-half growth (0.74 and 0.29 points a year). Today's download and code are separate, and give 0.75 on the first source. On the second they give 0.29 on the authors' own after-tax series and 0.35 on the narrower income measure used in the table. So yesterday's range reproduces. It has not been confirmed from any new source.

## Sources
- Piketty, Saez and Zucman, 2022 appendix tables II, sheets TC3b, TC3 and TC3e, from gabriel-zucman.eu/usdina.
- Auten and Splinter, data workbook of the 2024 paper, sheets C1-Incomes, C0-Ref Stats and T-T2, from davidsplinter.com. The February 2026 update of the workbook gives similar figures (growth 77.9%).

## Not done
- **Household budgets.** The Congressional Budget Office and Bureau of Labor Statistics sites refused automated access, and the agents stopped there. The Bureau of Economic Analysis publishes spending by income group only as a total, with no categories. So the share of lower-income budgets going to health care, education and financial services is still unknown. A person would need to download the two refused files by hand.
- **Whole-economy spending shares are withdrawn.** An earlier draft quoted them from a Bureau of Economic Analysis file. That file sits on a path which the site's instructions to automated programs do not allow. This was found afterwards, so the figures are not used.

## Limits
- "Without" subtracts the health amounts and does not re-rank people.
- The first source does not show Medicare and Medicaid separately by group and probably leaves out the children's health programme.
- The two sources rank people differently and use different price indexes.
- This is description. It does not show that better incentives in health care would raise the bottom half's income.
