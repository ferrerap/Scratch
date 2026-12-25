# F3 findings: how much of the bottom half's gain is health care paid by government?

Fable run, 2026-12-25. Plan: 13_F3_SHARED_PROSPERITY_LINK_PLAN.md. Data: data/F3_results.csv. Code: code/F3_build.py.

## Answer
**About a third, not most.** The plan stated in advance that health care would account for most of the bottom half's measured growth. On the current tables it does not.

| Bottom half of US adults, 2018 dollars per adult | 1980 | 2019 | Growth |
|---|---|---|---|
| Income after taxes and transfers | 22,021 | 27,917 | 26.8% (0.61% a year) |
| Medicare and Medicaid, valued at cost | 1,127 | 3,218 | |
| Income without them | 20,894 | 24,699 | 18.2% (0.43% a year) |
| Cash income after taxes | 15,944 | 19,953 | 25.1% (0.58% a year) |

- Medicare and Medicaid are **35.5%** of the bottom half's dollar gain (2,091 of 5,896). The share is 15.1% for all adults, 25.9% for the middle 40% and 3.8% for the top 10%. Starting in 1979, the bottom half's share is 40.2%.
- **The gap to the average hardly moves.** Average income grew 1.36% a year against the bottom half's 0.61%, a gap of 0.75 points. Without Medicare and Medicaid on both sides the figures are 1.22% and 0.43%, a gap of 0.79 points.
- Source: Piketty, Saez and Zucman, 2022 appendix tables II, sheets TC3b, TC3 and TC3e (gabriel-zucman.eu/usdina). The bottom-half and all-adult figures were checked against sheet TC3b by a second reading.

## What it means for the project
- A third of the bottom half's measured gain since 1980 arrives through health care, the sector where the 24 December evidence found the conflict of interest most often. The tables value that care at cost, so what it is worth to recipients depends on what the spending buys.
- The bottom half's cash income also grew, by 25% in 39 years. The claim that all of its growth is health care rests on older data and does not hold on these tables.
- Across the whole economy in 2019, health care was 21.0% of consumer spending, education 2.1%, and financial services and insurance 7.9% (Bureau of Economic Analysis, table 2.5.5).

## Not done
- The Congressional Budget Office and Bureau of Labor Statistics sites refused automated access, and the agent stopped there. So the household-quintile version of the first question and the budget shares of lower-income households are not available. Someone would need to download the two files by hand.

## Limits
- The tables cover adults ranked by income before tax, not households.
- "Without" subtracts Medicare and Medicaid and does not re-rank adults.
- Medicare and Medicaid are not shown separately by group. The children's health programme is probably excluded.
- This is description. It does not show that better incentives in health care would raise the bottom half's income.
