# Q1 — Growth pass-through: how reliably does aggregate growth reach the bottom half? (original data analysis)

Access date for all data: 2026-12-21. Every number below is tagged. `[V1-computed]` = produced by the scripts in `/home/user/Scratch/research/code/Q1_0*.py` from data downloaded this session; the reproducing CSV is named. Nothing here is causal; see section 6.

## 1. Bottom line

- In 24 long-standing high-income market economies, 1980-2023, the median country's bottom-50% **pre-tax** income grew 0.95%/yr against mean growth of 1.18%/yr; the median pass-through ratio is 0.82, and 20 of 24 countries are below 1. **Post-tax** (after taxes, cash and in-kind transfers) the median ratio is 0.99; 13 of 24 are below 1. `[V1-computed]` `Q1_passthrough_summary.csv`
- The shortfall is a slow trend, not a cyclical leak. Within countries, the 5-year elasticity of bottom-50% pre-tax growth to mean growth is about 1 (1.04, SE 0.09, core sample). Growth spurts do reach the bottom half roughly one-for-one; what differs across countries and eras is a persistent drift in shares. `[V1-computed]` `Q1_panel_regressions.csv` (spec B0)
- The US is the outlier: pass-through 0.36 pre-tax and 0.67 post-tax; the bottom half captured 6% of pre-tax growth, the top 1% 32%. `[V1-computed]` `Q1_country_passthrough.csv`
- I could not find a robust association between lagged institution levels (bargaining coverage, union density, EPL, tax/GDP, social spending/GDP, employment rate) and subsequent bottom-50 relative growth. Signs flip between within-country and pooled specifications. The only pattern that survives several cuts is contemporaneous: windows in which social spending/GDP rose are windows in which post-tax bottom-50 growth beat the mean (partly mechanical). `[V1-computed]`
- No evidence of an equality-dynamism tradeoff in the 24-country sample: top-10% share does not predict faster subsequent GDP-per-capita or productivity growth; pooled productivity coefficients are negative. `[V1-computed]` `Q1_equality_dynamism.csv`

## 2. Data and provenance

| Series | Source | URL (accessed 2026-12-21) | Notes |
|---|---|---|---|
| Pre-tax and post-tax national income shares/averages (bottom 50, middle 40, top 10, top 1), median threshold, national income per adult, GDP per capita, PPP, data-quality flags | World Inequality Database per-country bulk files | `https://wid.world/bulk_download/WID_data_<CC>.csv` and `WID_metadata_<CC>.csv` for 80 countries | Variables `sptinc992j aptinc992j tptinc992j sdiinc992j adiinc992j scainc992j acainc992j anninc992i agdpro999i xlcusp999i`. Raw files are 50-100 MB each, so only the extract is kept: `data/Q1_wid_extract.csv` (9 MB), `data/Q1_wid_metadata.csv` |
| Collective bargaining coverage, union density | OECD/AIAS ICTWSS via OECD SDMX | `https://sdmx.oecd.org/public/rest/data/OECD.ELS.SAE,DSD_TUD_CBC@DF_CBC/all` and `...@DF_TUD/all` | raw in `data/tmp_Q1/inst/` |
| Employment protection (regular contracts, version 1, 1985-2019) | OECD SDMX | `.../OECD.ELS.JAI,DSD_EPL@DF_EPL/all` | |
| Product market regulation | OECD SDMX | `.../OECD.ECO.GCRD,DSD_PMR@DF_PMR/all` | Only 2018 and 2023 vintages are served, so no time variation. **Dropped from the panel.** |
| Tax revenue incl. social contributions, % GDP | UNU-WIDER GRD via OWID | `https://ourworldindata.org/grapher/tax-revenues-as-a-share-of-gdp-unu-wider.csv` | |
| Public social spending, % GDP | OECD SOCX long-run via OWID | `https://ourworldindata.org/grapher/social-spending-oecd-longrun.csv` | |
| Employment-to-population ratio 15+ | World Bank/ILO via OWID | `https://ourworldindata.org/grapher/employment-to-population-ratio.csv` | starts 1991 |
| Labour productivity per hour | Penn World Table via OWID | `https://ourworldindata.org/grapher/labor-productivity-per-hour-pennworldtable.csv` | |
| Survey median income/consumption (2021 PPP) | World Bank PIP via OWID | `https://ourworldindata.org/grapher/daily-median-income.csv` | independent cross-check of the WID median |

OWID slugs I tried that returned 404: `trade-union-density`, `collective-bargaining-coverage`, several guessed WID share slugs. Substituted by OECD SDMX and WID bulk files directly.

Samples: `hi40` = 40 high-income economies; `core24` = US CA GB IE AU NZ FR DE IT ES PT GR NL BE LU AT CH SE NO DK FI IS JP KR (drops ex-communist countries whose 1980-2000 distribution is a regime change, and small/less-documented economies CY MT HK SG TW CL IL); `nonHI40` = 40 large emerging/developing countries as a wider robustness sample.

Definitions. Income concept: WID pre-tax national income (after pensions and unemployment insurance, before other taxes/transfers) and post-tax national income (`diinc`: after all taxes, cash transfers, in-kind transfers and collective expenditure), equal-split adults 20+. Growth = annualised log change of real averages, %/yr. Pass-through ratio = bottom-50 growth / mean growth. Growth share captured = change in (group share x mean) / change in mean. Institutions are linearly interpolated inside observed ranges only (max 6-year gap), measured at window start.

## 3. Results (a): pass-through by country and period

Medians across countries (`Q1_passthrough_summary.csv`; countries with mean growth < 0.3%/yr excluded from ratio medians) `[V1-computed]`:

| Sample, period | n | mean growth | bottom-50 pre-tax | bottom-50 post-tax | pre-tax median | top 1% | pass-through pre | post | median | countries with pre-tax ratio < 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| core24, 1980-2000 | 23 | 1.62 | 1.25 | 1.72 | 1.43 | 3.63 | 0.81 | 1.04 | 0.87 | 21 |
| core24, 2000-2023 | 22 | 0.81 | 0.77 | 1.00 | 0.67 | 1.24 | 1.00 | 1.10 | 0.99 | 11 |
| core24, 1980-2023 | 24 | 1.18 | 0.95 | 1.23 | 1.10 | 1.90 | 0.82 | 0.99 | 0.88 | 20 |
| core24, 1980-2019 | 23 | 1.19 | 0.97 | 1.28 | 1.17 | 2.07 | 0.80 | 0.99 | 0.88 | 18 |
| hi40, 1980-2023 | 40 | 1.37 | 1.05 | 1.30 | 1.21 | 2.64 | 0.81 | 0.96 | 0.85 | 34 |
| nonHI40, 1980-2023 | 31 | 1.58 | 1.49 | 1.73 | 1.32 | 1.94 | 1.03 | 1.14 | 1.03 | 14 |

Share of total growth captured, core24 median, 1980-2023: bottom 50% 17.7% pre-tax and 30.4% post-tax; top 10% 43.0% pre-tax; top 1% 16.0% pre-tax. `[V1-computed]`

Selected countries, 1980-2023 (`Q1_country_passthrough.csv`) `[V1-computed]`:

| Country | mean | b50 pre | b50 post | pass-through pre | post | b50 share of growth (pre) | top-1% share of growth (pre) |
|---|---|---|---|---|---|---|---|
| US | 1.42 | 0.51 | 0.95 | 0.36 | 0.67 | 5.9% | 32.5% |
| Canada | 0.92 | 0.33 | 0.82 | 0.36 | 0.89 | 6.9% | 20.7% |
| Germany | 1.10 | 0.79 | 1.09 | 0.72 | 0.99 | 14.7% | 16.3% |
| France | 0.94 | 0.69 | 1.15 | 0.73 | 1.22 | 15.6% | 20.4% |
| Sweden | 1.42 | 1.14 | 1.29 | 0.80 | 0.91 | 19.9% | 14.7% |
| UK | 1.50 | 1.34 | 1.68 | 0.89 | 1.12 | 18.8% | 20.4% |
| Norway | 1.75 | 1.63 | 1.73 | 0.93 | 0.99 | 22.9% | 15.3% |
| China (wider sample) | 4.97 | 3.58 | 4.02 | 0.72 | 0.81 | 12.0% | 17.0% |
| India (wider sample) | 3.25 | 2.16 | 2.57 | 0.67 | 0.79 | 10.7% | 29.1% |

Observations:
1. Pre-tax under-pass-through was concentrated in 1980-2000 (21 of 23 core countries below 1). In 2000-2023 the median ratio is 1.00 and the split is 11/22. `[V1-computed]` The post-2000 improvement comes with much lower mean growth (0.81 vs 1.62 %/yr), so the bottom half's absolute growth still fell (1.25 to 0.77 %/yr). `[V1-computed]`
2. Post-2000 the weak pre-tax pass-through cases are Germany 0.41, US 0.47, Korea 0.50, Denmark 0.54 (`Q1_fig5_passthrough_by_period.png`). `[V1-computed]` Germany and Denmark are high-coverage, high-spending systems, which already warns against a simple "more labour institutions means more pass-through" reading. `[INF]`
3. Redistribution closes most of the gap everywhere but the US: the median core country moves from 0.82 to 0.99; the US moves from 0.36 to 0.67. `[V1-computed]`
4. Slow growth and distribution are separate problems: Italy has a negative pre-tax bottom-50 growth rate (-0.18%/yr) on mean growth of 0.47; Korea and Ireland delivered the fastest bottom-50 growth (3.25, 2.00 %/yr) with ratios below 1 (0.85, 0.81). `[V1-computed]` In absolute terms the growth rate dominated: across core24 the bottom-50 growth rate correlates far more with mean growth than with the ratio (Fig. 1). `[INF]`

Cross-check with independent survey data. For 37 high-income countries with at least 10 years of World Bank PIP data (median span 1992-2023), median growth of the survey median is 1.39%/yr against 1.48%/yr for WID real GDP per capita over identical years (median ratio 0.94). Cross-country correlation of PIP median growth with WID bottom-50 post-tax growth is 0.83 and with pre-tax is 0.78. `[V1-computed]` `Q1_pip_median_vs_mean.csv`. PIP spells are not comparability-adjusted in this series (weakness).

## 4. Results (b): panel regressions

Unit: country x non-overlapping 5-year window (1980-85 ... 2015-20), growth in %/yr, country and period fixed effects, SEs clustered by country (`Q1_panel_regressions.csv`).

**B0. Elasticity of bottom-50 growth to mean growth** `[V1-computed]`

| Sample | pre-tax b50 | post-tax b50 | pre-tax median | N / countries |
|---|---|---|---|---|
| hi40, 5y | 1.10 (0.03) | 0.96 (0.02) | 1.08 (0.03) | 320 / 40 |
| core24, 5y | 1.04 (0.09) | 0.92 (0.06) | 1.05 (0.08) | 192 / 24 |
| core24, 10y | 0.98 (0.11) | 0.86 (0.07) | 0.95 (0.07) | 96 / 24 |
| core24, 5y, data quality >= 3 and distribution not carried forward | 0.97 (0.08) | 0.86 (0.06) | 0.99 (0.06) | 162 / 23 |
| nonHI40, 5y | 1.20 (0.08) | 1.12 (0.07) | 1.11 (0.06) | 320 / 40 |

Reading: within a country, a window with 1 pp faster mean growth has about 1 pp faster bottom-50 pre-tax growth. The long-run ratio of 0.8 therefore reflects a country-specific trend absorbed by the fixed effects, not weaker cyclical transmission. Post-tax elasticity is below 1 (0.86-0.96), consistent with tax-transfer smoothing. `[V1-computed]` / `[INF]`. Caveat: where WID imputes the distribution between survey years, shares are flat and the elasticity is pushed mechanically towards 1; the quality-filtered row is the more credible one.

**B1. Interaction of mean growth with lagged institution (1 SD)**, hi40, 5y `[V1-computed]`: none of the 18 coefficients (6 institutions x 3 outcomes) is robustly different from zero except employment protection, +0.084 (SE 0.043, N=186) pre-tax and +0.088 (SE 0.038) post-tax; leave-one-country-out range +0.068 to +0.120. With 18 tests, one or two at p<0.05 are expected by chance. Bargaining coverage: -0.121 (0.077); union density -0.012 (0.055); tax/GDP -0.076 (0.060); social spending +0.018 (0.049); employment rate 0.000 (0.061).

**B2/B4. Lagged institution level on (bottom-50 growth minus mean growth)**, pp/yr per 1 SD, hi40, 5y (`Q1_fig3_institution_coefs.png`) `[V1-computed]`:

| Institution | within-country (country+period FE), pre-tax | pooled (period FE only), pre-tax | within, post-tax | pooled, post-tax | N |
|---|---|---|---|---|---|
| Bargaining coverage | **-0.65 (0.16)** | +0.09 (0.08) | -0.37 (0.22) | +0.08 (0.06) | 209 |
| Union density | **-0.48 (0.20)** | +0.03 (0.07) | -0.16 (0.19) | 0.00 (0.08) | 249 |
| EPL regular | -0.47 (0.27) | +0.05 (0.06) | -0.37 (0.29) | +0.03 (0.04) | 186 |
| Tax/GDP | +0.14 (0.30) | +0.07 (0.05) | -0.23 (0.26) | -0.06 (0.07) | 274 |
| Social spending/GDP | -0.19 (0.18) | +0.05 (0.08) | -0.30 (0.16) | -0.05 (0.09) | 240 |
| Employment rate | +0.11 (0.33) | +0.02 (0.10) | +0.43 (0.30) | +0.07 (0.09) | 195 |

The within-country coefficients on coverage and union density are negative and significant: windows that began with higher coverage/density than that country's own average were followed by worse bottom-50 relative growth. Leave-one-out range for coverage: -0.72 to -0.58, |t| 3.1 to 5.2 (`Q1_leave_one_out.csv`). I do not read this as "unions hurt the bottom half". Coverage and density trend downward within nearly every country, the bottom-50 share fell fastest early (1980-2000) and stabilised later, and the bottom-50 share mean-reverts strongly (coefficient on initial share -0.42 pp/yr per share point, t about -7, spec B6; Nickell-biased). So high-start windows are early windows in countries about to de-unionise. With 10-year windows the coverage coefficient is -0.19 (SE 0.35) and with offset 5-year windows -0.25 (0.27), so even the sign's significance is window-dependent. `[V1-computed]` / `[INF]`

**B5. Adding the within-window change in the institution** (hi40, 5y, FE) `[V1-computed]`: change in social spending/GDP: +0.34 (SE 0.18) pre-tax, **+0.66 (SE 0.20)** post-tax per 1 SD; change in tax/GDP +0.78 (0.40) post-tax; change in bargaining coverage +0.44 (0.27) pre-tax, +0.51 (0.26) post-tax; change in union density -0.11 (0.55) pre-tax. The post-tax social-spending result is partly mechanical (WID allocates that spending to households) and partly cyclical (spending/GDP rises in recessions when top incomes fall).

**B7. Between-country, long-run** (1980-2023 bottom-50 minus mean growth on 1980-2019 average institution, core24, `Q1_between_country_institutions.csv`) `[V1-computed]`: all six slopes are positive for pre-tax but small and insignificant: coverage +0.08 pp/yr per SD (SE 0.09, r = 0.24, N=23); union density +0.07 (0.07, r = 0.21); EPL +0.08 (0.09); tax +0.04 (0.07); social spending +0.04 (0.07); employment +0.03 (0.10). In hi40 coverage reaches +0.14 (SE 0.07, r = 0.38, N=33). Average coverage is also negatively related to mean growth (hi40: -0.27 pp/yr per SD, SE 0.12) and tax/GDP likewise (-0.36, SE 0.13), which mostly reflects convergence (poorer, faster-growing countries have smaller states) rather than a cost of institutions; no income control is in that regression.

Net assessment `[INF]`: this panel cannot identify which institutions raise pass-through. Between countries the correlations point weakly in the expected direction (r about 0.1-0.4); within countries they point the other way for labour institutions. An honest reading is "low power plus confounded timing", not support for either story.

## 5. Results (c): equality-dynamism tradeoff

Dependent variable: subsequent growth of WID real GDP per capita or PWT output per hour; regressor: top-10% pre-tax share at window start (percentage points), controlling initial log income or productivity (`Q1_equality_dynamism.csv`, `Q1_fig4_top10_vs_growth.png`) `[V1-computed]`:

| Spec | GDP per capita | Productivity per hour | N |
|---|---|---|---|
| core24, 5y, country+period FE | +0.033 (0.046) | -0.047 (0.045) | 192 |
| core24, 5y, period FE only | -0.002 (0.034) | **-0.071 (0.025)** | 192 |
| core24, 10y, country+period FE | -0.037 (0.065) | -0.078 (0.056) | 96 |
| core24, 10y, period FE only | -0.017 (0.036) | **-0.077 (0.028)** | 96 |
| hi40, 5y, country+period FE | **+0.197 (0.051)** | -0.075 (0.046) | 320 / 290 |
| core24 cross-section: top-10 share 1980 on 1980-2019 growth | +0.018 (0.069) | -0.047 (0.043) | 24 |
| core24 cross-section: change in top-10 share 1980-2000 on 2000-2019 growth | -0.078 (0.073) | -0.088 (0.056) | 24 |

Units: pp/yr of growth per 1 percentage point of top-10 share. In core24 there is no specification in which more concentration predicts significantly faster subsequent growth; pooled productivity estimates are negative (a 5-point higher top-10 share goes with about 0.35-0.4 pp/yr slower productivity growth), but lose significance with country fixed effects. The one positive result (hi40 GDP per capita with FE) disappears in core24 and in productivity; it is driven by ex-communist countries where inequality rose during the transition slump and growth then rebounded. `[V1-computed]` / `[INF]`. Countries where top shares rose more over 1980-2000 did not grow faster in 2000-2019 (point estimates negative). This is absence of evidence for a tradeoff at the country level, not proof that none exists for specific policies.

## 6. Limitations and identification

1. **Descriptive only.** No instrument, no policy discontinuity. Institutions are endogenous to growth and distribution (reverse causality: falling bottom shares can erode unions; recessions raise spending/GDP), slow-moving (little within variation in 24-40 clusters), and collinear with unobserved country traits. Country FE regressions use only within-country trends, which are dominated by common de-unionisation; pooled regressions are confounded by everything country-specific.
2. **WID measurement.** Only the US, France, and recently Canada, Australia, New Zealand have full DINA from tax microdata (quality flag 5). Most of Europe is survey plus tax tabulations (Blanchet-Chancel-Gethin method, flags 3-4), with interpolation between survey years. Flag 1 at one or both endpoints: Japan, Korea, Switzerland, Iceland, and 1980 values for NL, BE, LU, AT. Japan's distribution is held constant after 2017, HK and SG after 2016 (detected as frozen shares; WID metadata states it for Japan). `[V1]` `Q1_wid_metadata.csv`
3. **Post-tax series are modelled** for nearly all countries (Fisher-Post and Gethin methodology per WID metadata) and include in-kind transfers and collective spending allocated by rule. Post-tax pass-through therefore depends on allocation assumptions (e.g. health and education valued at cost), and any regression of post-tax outcomes on social spending is partly an accounting identity.
4. **Pre-tax concept includes pensions**, so ageing mechanically moves retirees with low "pre-tax" income and affects the bottom-50 trend differently across pension systems.
5. **Ratio instability** when mean growth is near zero (Greece 1.99, Italy -0.38); I report medians and exclude growth < 0.3%/yr from ratio medians.
6. **Endpoint sensitivity.** 2023 vs 2019 changes the US pre-tax ratio from 0.36 to 0.30 and post-tax from 0.67 to 0.49; core medians barely move (0.82 vs 0.80). `[V1-computed]`
7. **Disputed levels.** The US DINA figures are contested (Auten and Splinter find much smaller increases in top shares). `[M]` I did not re-run with their series; the US outlier status is therefore conditional on the Piketty-Saez-Zucman series used by WID.
8. **Multiple testing**: well over 100 coefficients estimated; isolated p<0.05 results should be discounted.
9. Product market regulation could not be tested (no time series served). Employment rate only from 1991.

## 7. What was dropped

- PMR as a panel covariate (two vintages only).
- A population-weighted pooled "rich world" aggregate (would be dominated by the US and adds little beyond the country table).
- Interaction regressions on the wider sample (institution coverage is OECD-only).

## 8. Files

Code (run in order): `code/Q1_01_download_wid.py`, `Q1_02_download_institutions.py`, `Q1_03_build_panel.py`, `Q1_04_analysis.py`, `Q1_05_charts.py`.
Data: `data/Q1_wid_extract.csv`, `Q1_wid_metadata.csv`, `Q1_panel_country_year.csv`, `Q1_country_passthrough.csv`, `Q1_passthrough_summary.csv`, `Q1_pip_median_vs_mean.csv`, `Q1_windows_5y.csv`, `Q1_windows_10y.csv`, `Q1_panel_regressions.csv`, `Q1_leave_one_out.csv`, `Q1_between_country_institutions.csv`, `Q1_longrun_passthrough_vs_institutions.csv`, `Q1_equality_dynamism.csv`, `Q1_longrun_cross_section.csv`; raw institution downloads in `data/tmp_Q1/inst/`; full regression log `data/tmp_Q1/analysis_log.txt`.
Charts: `data/Q1_fig1_b50_vs_mean_growth.png`, `Q1_fig2_growth_capture.png`, `Q1_fig3_institution_coefs.png`, `Q1_fig4_top10_vs_growth.png`, `Q1_fig5_passthrough_by_period.png`.
