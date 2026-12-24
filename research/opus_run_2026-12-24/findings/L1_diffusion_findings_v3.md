# Line 1 findings (v3): do gains from growth reach the bottom half?

Opus run, 2026-12-24. **This version replaces v1 and v2.** An independent audit (AUDIT_L1.md) reproduced the arithmetic but found two errors and several overclaims. The coordinator rechecked the main points with separate code (L1_audit_recheck.py) and they hold. Everything here is descriptive, not causal.

"Shortfall" = growth of the bottom half's average income minus growth of average income, in percentage points a year.

## What holds
1. **The US bottom half lagged average growth over 1980-2019 in every source tried.**

| US, after taxes and transfers, 1980-2019 | Shortfall, points a year | Bottom-half growth as a share of average growth |
|---|---|---|
| Piketty, Saez and Zucman (PSZ), also in WID | 0.74 | 0.45 |
| World Bank household surveys (PIP) | 0.45 | 0.66 |
| Auten and Splinter (AS) | 0.29 | 0.78 (0.83 on their own per-person averages) |

2. **The US had the largest fall in the bottom half's after-tax share among 24 rich countries over 1980-2019 (WID).**
3. **In the median rich country the after-tax shortfall is small:** near zero when public services count as income, and 0.13 points a year on disposable income. Before taxes it is 0.28.
4. In accounting terms, a constant US bottom-half share would have left that group 12% (AS) to 34% (PSZ) better off in 2019. This does not show that the share could have been held without affecting growth.

## What is fragile
- **The start year matters a lot.** Much of the US fall came between 1980 and 1985.

| US after tax, to 2019, starting in | 1980 | 1985 | 1990 | 2000 |
|---|---|---|---|---|
| PSZ shortfall | 0.74 | 0.43 | 0.44 | 0.28 |
| AS shortfall | 0.29 | 0.12 | 0.16 | none (0.04 ahead) |

- The US is worst of 24 from 1980, but second worst from 1985 and third worst from 2000 (WID, public services counted).
- On AS data the shortfall is small after 1985 and gone after 2000. On PSZ it continues; the surveys also show it continuing.
- "Second worst" in the survey data is not a firm rank: most country series switch survey midway.

## Withdrawn
- **"Growth differences explain 91% to 96% of cross-country differences in bottom-half growth."** The statistic is nearly mechanical, because the bottom half's growth contains average growth. When share changes are shuffled at random between countries, it still averages 0.83 to 0.88 and never falls below 0.7. The 70% threshold set in advance could not fail, so the test carried no information.
- **"Growth and share matter about equally among mature economies."** Same problem, and the result turned on one country, Luxembourg. A second check that pointed the other way had been run and was not reported in v2. That was an omission.
- "AS before tax plus transfers: 0.89 and 0.66." Corrected to 0.99 and 0.68.
- "Korea and Ireland drive the growth-share correlation." True before tax, false after tax.

**What can be said instead:** average growth varied more between the 24 countries (standard deviation 0.78 points a year) than the bottom half's after-tax share did (0.30). Without Korea, Ireland and Luxembourg the two are much closer (0.42 and 0.32). That compares sizes. It does not show which lever is easier to move.

## What this means for the project
- The "gains do not reach most people" leg should be stated narrowly: a large, dated US problem of disputed size, mostly before 2000 on one series and continuing on two others. It is not a general feature of rich capitalist economies after redistribution.
- Before-tax shortfalls are more common, so taxes and transfers are doing real offsetting work elsewhere.

## Not resolved
- The Congressional Budget Office series could not be opened (access refused).
- PSZ/WID count adults with income split equally between spouses. AS count all individuals ranked by size-adjusted income. The levels are not like for like.
- WID rates its own 1980 data as weak for 8 of the 24 countries. The after-tax median is similar without them (+0.04).
- WID's US method changes in 2020, so 2019 is the end year. The original plan said 2023; to 2023 the US shortfall is 0.47 and still the largest.
