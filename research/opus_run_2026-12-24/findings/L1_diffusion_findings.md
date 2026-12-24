# Line 1 findings: is there a diffusion failure, and is the lever growth or share?

Status: computed in this run by the coordinator, not yet independently audited. All numbers are descriptive, not causal.
Code: code/L1_us_series.py, L1_decomposition.py, L1_convergence.py. Data: data/L1_*.csv.
Inputs: WID extract from Q1; Piketty-Saez-Zucman (PSZ) 2022 tables (gabriel-zucman.eu/usdina); Auten-Splinter (AS) JPE 2024 spreadsheet (Dataverse doi:10.7910/DVN/NZ8YIT, Drive copy in supplemental_evidence_sonnet).

## 1. The US failure survives the data dispute, but its size does not
"Pass-through" is bottom-50 income growth divided by mean income growth. Mean growth is PSZ real national income per adult, 1.35%/yr over 1980-2019.

| Series, 1980-2019 | Bottom-50 share, 1980 to 2019 | Bottom-50 growth, %/yr | Pass-through |
|---|---|---|---|
| PSZ pre-tax | 20.1% to 13.6% | 0.35 | 0.26 |
| AS pre-tax (excludes transfers) | 20.0% to 15.5% | 0.70 | 0.52 |
| AS pre-tax plus transfers | 24.8% to 20.7% | 0.89 | 0.66 |
| PSZ after tax | 25.6% to 19.2% | 0.61 | 0.45 |
| AS after tax | 29.1% to 26.0% | 1.06 | 0.78 |

- The pre-stated test had two thresholds: 0.9 or more in AS after tax would make the failure "disputed"; 0.75 or less in both would make it "robust". AS after tax gives 0.78, between the two.
- So direction is agreed and size is not. After tax, the bottom half's growth shortfall is 0.29 pp/yr (AS) or 0.74 pp/yr (PSZ and WID).
- The two sources disagree about when. In AS after-tax data the shortfall is confined to before 2000 (pass-through 0.69 for 1980-2000, 1.06 for 2000-2019). In PSZ it continues (0.39, then 0.61). Endpoint smoothing moves the AS 2000-2019 figure to 0.89, so "it ended in 2000" is fragile.

## 2. After taxes, the US is the outlier even on the favourable series
Annual change in the bottom-50 after-tax share, 1980-2019, 24 rich countries (WID):
- Median country: -0.01%/yr. In the median rich country the bottom half kept pace after taxes and transfers.
- US: -0.74%/yr on WID and -0.29%/yr on AS. Both are the worst of the 24. The next worst is Italy at -0.24.
- Pre-tax the median is -0.28%/yr. The US is worst on WID (-1.00) and second worst on AS (-0.65, after Italy at -0.73).
- Caution: AS methods are applied to the US only. Applying them elsewhere could move other countries too.

Consequence: "gains fail to reach the bottom half" is not a general property of rich capitalist economies after redistribution. It is mainly a pre-tax pattern, and a US one after tax.

## 3. Growth differences dominate between countries, but much less among mature economies
Share of cross-country variance in bottom-50 growth accounted for by mean growth (the rest is share change), 1980-2019:

| Sample | Pre-tax | After tax |
|---|---|---|
| 24 rich countries | 0.91 (95% interval 0.53 to 1.11) | 0.96 (0.62 to 1.11) |
| Same, without Korea, Ireland, Luxembourg | 0.57 (0.27 to 0.89) | 0.69 (0.35 to 1.07) |
| 80 countries | 0.83 (0.67 to 0.98) | 0.90 (0.75 to 1.01) |

- The pre-stated 70% threshold is passed in the full samples and missed once three catch-up cases are removed. "Growth dominates" holds for the world and for catch-up economies. It is not established among mature ones.
- Shares above 1 are possible because growth and share change are negatively correlated here (about -0.2 to -0.35 in the 24-country sample). That is weak, and Korea and Ireland contribute to it.

## 4. What the share change was worth in the US
- On PSZ/WID after-tax data, holding the bottom-50 share constant from 1980 would have left the average bottom-half income 34% higher in 2019. Matching that through growth alone would have needed 0.74 pp/yr more mean growth for 39 years.
- On AS data the equivalent is 0.29 pp/yr (about 12% higher).
- For scale: the US grew 1.44%/yr in WID against a 24-country median of 1.19.
- These are accounting equivalents. They assume the share could have been held without changing growth, which the data cannot show.

## What this changes
1. The DIFFUSION leg of the project's frame should be narrowed. After tax it is a US-centred problem since 1980, of disputed size and disputed persistence after 2000.
2. Q1's phrase "the US is the outlier" is now tested against the main rival series and holds.
3. For a mature rich economy, growth and share are levers of similar size. A design programme aimed at only one of them is incomplete.

## Not resolved
- CBO's series could not be opened (403), so there is no third opinion.
- Income concepts value in-kind transfers at cost. Hours, household size and ageing are not adjusted.
- Nothing here identifies which policy caused the share change.
