# Audit of L1_diffusion_findings_v2.md

Scope: independent recomputation from the raw files, then a read of the original code, then a check of each claim.
Scripts: /tmp/claude-0/s/389534144679/scratchpad/audit_L1/ (mine.py, cross.py, pip.py, more.py, last.py, starts.py). These were written before I read the L1 code, except more.py, last.py and starts.py, which test points raised by it. "pt" means pass-through. Growth rates are log points per year, as in the note.

## Verdict
- The arithmetic is sound. Almost every headline number reproduces to the last digit. I found one calculation error (small) and one false statement about a correlation.
- The interpretation is weaker than the arithmetic. The variance-explained test could not have failed in the full sample. A robustness run that cuts against section 3's reading was done and not reported. The US results depend heavily on starting in 1980. The after-tax cross-country result depends on how government services are counted.
- What survives: the US bottom half lagged mean growth over 1980-2019 on every source tried. The US had the largest fall in the after-tax bottom-50 share of the 24 countries in WID over that span.

## 1. Numbers

| Claim | Note | Mine | Verdict |
|---|---|---|---|
| Mean growth, PSZ per adult, 1980-2019 | 1.35 | 1.351 | confirmed |
| PSZ pre-tax: shares, growth, pt | 20.1 to 13.6; 0.35; 0.26 | 20.1 to 13.6; 0.346; 0.256 | confirmed |
| PSZ after tax | 25.6 to 19.2; 0.61; 0.45 | 25.6 to 19.2; 0.608; 0.450 | confirmed (also from PSZ's own average-income table) |
| AS pre-tax | 20.0 to 15.5; 0.70; 0.52 | 20.0 to 15.5; 0.702; 0.519 | confirmed on the note's method; see error 5 |
| AS pre-tax plus transfers | 0.89; 0.66 | 0.99; 0.68 | wrong, small; see error 6 |
| AS after tax | 29.1 to 26.0; 1.06; 0.78 | 29.1 to 26.0; 1.058; 0.783 | confirmed on the note's method; 1.41 and 0.83 on AS's own averages |
| PSZ after tax, 1980-2000 and 2000-2019 | 0.39, 0.61 | 0.394, 0.608 | confirmed |
| AS after tax, 1980-2000 and 2000-2019 | 0.69, 1.06 | 0.686, 1.056 | confirmed |
| AS 2000-2019 smoothed | 0.89 | 0.885 | confirmed, but the window is centred on 2000 and 2018, not 2019 |
| Constant-share gain, PSZ/WID after tax | 34%, 0.74 pp | 33.6%, 0.743 pp | confirmed |
| Constant-share gain, AS after tax | about 12%, 0.29 pp | 12.1%, 0.294 pp | confirmed |
| 24-country median drift, after tax | -0.01 | -0.007 | confirmed for WID `diinc`; -0.13 for WID `cainc` (cash) |
| 24-country median drift, pre-tax | -0.28 | -0.278 | confirmed |
| US rank, after tax | worst on WID (-0.74) and AS (-0.29); Italy -0.24 | same | confirmed for 1980-2019 only |
| US rank, pre-tax | worst (-1.00); second on AS (-0.65) after Italy (-0.73) | same | confirmed |
| US mean growth in WID against the median | 1.44, 1.19 | 1.441, 1.194 | confirmed |
| Variance share, 24 countries, pre and after tax | 0.91, 0.96 | 0.91, 0.96 | confirmed |
| Same, without Korea, Ireland, Luxembourg | 0.57, 0.69 | 0.572, 0.687 | confirmed |
| Same, 80 countries | 0.83, 0.90 | 0.83, 0.90 | confirmed |
| Bootstrap intervals | as stated | within 0.03 | confirmed |
| Growth-share correlation, 24 countries | -0.2 to -0.35 | -0.28 pre, -0.30 after tax | confirmed |
| "Korea and Ireland contribute to it" | yes | after tax: -0.30 with them, -0.29 without. Pre-tax: -0.28 with, -0.14 without | wrong after tax, right pre-tax |
| PIP US 1980-2019 | 26.2 to 21.9; -0.45; 0.66 | same; 0.663 | confirmed, in the saved file and in a fresh API pull |
| PIP US 1980-2000 and 2000-2019 | 0.62, 0.72 | 0.622, 0.719 | confirmed |
| PIP: 16 countries, median -0.07, pt 0.94, US second worst | as stated | same | confirmed |

## 2. Errors and overclaims, most important first

**1. The variance test in section 3 is close to mechanical and could not fail in the full sample.**
Bottom-50 growth is built as mean growth plus share drift. The same mean is on both sides. The statistic therefore mostly restates that mean growth varies more across countries than share drift does.
- I shuffled share drift at random across the 24 countries, which destroys any real link. The statistic still averages 0.87 after tax (95% range 0.78 to 1.01) and 0.83 pre-tax. The lowest of 5,000 shuffles was above 0.70 in both cases.
- So the pre-stated 70% threshold was passed before any relationship was tested. The observed 0.96 and 0.91 sit inside the shuffled range.
- The same holds in the 21-country sample. Shuffled median 0.63 against 0.69 observed after tax, and 0.56 against 0.57 pre-tax.

Fairer statistics, 1980-2019:

| Statistic | 24, pre | 24, after tax | 21, pre | 21, after tax |
|---|---|---|---|---|
| Spread (SD) of mean growth, pp/yr | 0.78 | 0.78 | 0.42 | 0.42 |
| Spread (SD) of share drift, pp/yr | 0.36 | 0.30 | 0.37 | 0.32 |
| Share drift's own variance as % of bottom-50 variance | 22 | 16 | 55 | 52 |
| Bottom-50 growth per 1 pp of mean growth (robust SE) | 0.87 (0.09) | 0.88 (0.09) | 0.83 (0.34) | 0.77 (0.28) |

- The honest statement is about spread. Across 24 countries, mean growth varies two to two and a half times as much as share drift. Without the three fast growers the ratio is only 1.1 to 1.3.
- The slope is the informative number, and it is imprecise in the 21-country sample.
- A check that does not reuse the same mean: survey (PIP) bottom-50 growth against national-accounts mean growth from WID, 16 countries. R-squared is 0.41, and 0.31 without Ireland and Luxembourg. This is far below 0.9. Part of the gap is survey and national-accounts mismatch, so read it as a lower bound.

**2. A robustness run that cuts against section 3's reading is not reported.**
- L1_convergence.py removes catch-up by regression on 1980 income instead of dropping countries. Its output has the growth share at 0.85 pre-tax and 0.94 after tax. Without Luxembourg it is 0.74 and 0.85. I reproduce all four. All pass the 70% threshold.
- The note reports only the version that misses the threshold.
- Luxembourg is not a catch-up case. On WID data at PPP it was the richest of the 24 in 1980. It decides the after-tax result: dropping only Korea and Ireland gives 0.81; adding Luxembourg gives 0.69.
- The after-tax "miss" is 0.687 against 0.70, with an interval of 0.35 to 1.07. That is not a miss in any useful sense.
- "Share change accounts for roughly a third to two fifths" should carry the interval: about 11% to 73% pre-tax and from below 0 to 65% after tax.
- Points 1 and 2 together: neither "growth dominates" nor "both matter about equally among mature economies" is established by this statistic.

**3. The US result depends on the 1980 start, and the note does not say so.**
- Half of the PSZ after-tax share loss of 1980-2019 had happened by 1985. In AS it was 64%.
- AS after-tax pass-through to 2019 is 0.77 to 0.78 for starts in 1976-1980, but 0.81 to 0.95 for starts in 1981-1996. It is 0.91 from 1985. That crosses the pre-stated 0.9 line for calling the failure "disputed".
- PSZ after tax rises from 0.45 (1980 start) to 0.68 (1985 start). It still shows a clear shortfall for every start tried.
- US rank among the 24 in WID after tax: worst for 1980-2019, second worst from 1985 or 1990 (Korea is worse), third worst for 2000-2019 (Korea and Sweden are worse).
- With AS for the US, the rank is third worst from 1985, sixth from 1990 and eleventh from 2000.
- So "the US is the outlier after tax" is mainly a statement about the early 1980s and the period to 2000.

**4. "The bottom half kept pace after taxes" depends on counting government services as income.**
- The note uses WID `diinc`, which includes public services at cost. The same extract holds `cainc`, post-tax disposable income. The US code loads it, but the note never mentions it.
- On `cainc` the median drift is -0.13, not -0.01. 17 of 24 countries fall, 13 by more than 0.1 a year. Italy is -0.54, Korea -0.46, Denmark and Canada -0.33. The US is still worst at -0.73.
- In the note's own survey data, 12 of 16 countries fall.
- So "a US one after tax" is too strong. Better: the median shortfall outside the US is small, and near zero only when public services are counted.
- AS after tax also counts government consumption (half per head, half by after-tax income) and deficits. AS publish the share without them: 26.8% to 23.6%. On the note's method that gives 0.76, not 0.78, and 0.91, not 1.06, for 2000-2019.

**5. The AS rows mix two population units, and the note does not say so.**
- AS shares are for halves of all individuals including children, ranked by size-adjusted income. PSZ and WID are for equal-split adults aged 20 and over. The note multiplies AS shares by PSZ's per-adult mean.
- AS's own published average for the bottom half (per person, PCE prices) grows 1.41% a year after tax, not 1.06. Against AS's own mean (1.70) the pass-through is 0.83. For 1980-2000 it is 0.74 and for 2000-2019 it is 1.04. Pre-tax it is 0.62, not 0.52.
- The shortfall in percentage points (0.29) is the same either way. The ratio is not. The shortfall is the safer headline.
- The "pre-tax" rows are not the same concept. PSZ and WID pre-tax income includes Social Security and unemployment benefits. AS pre-tax excludes them. The like-for-like AS figure lies between the "pre-tax" and "plus transfers" rows.
- The closing line "household size [is] not adjusted" is wrong for AS, which ranks by size-adjusted income.

**6. The "AS pre-tax plus transfers" row is miscalculated.**
The code adds share drift to national income growth, on the stated ground that each concept sums to national income. This one does not; it sums to national income plus transfers, which grew 0.10 pp a year faster. Corrected: bottom-50 growth 0.99, pass-through 0.68 on its own mean. The effect is small.

**7. The survey source is weaker as a third opinion than the note says.**
- 12 of the 16 country spans begin in one survey and end in a different one (EU-SILC). This is more than a "comparability break". It includes Luxembourg, the one country ranked worse than the US. "Second worst" is therefore not a firm rank.
- Country share drift in the surveys correlates only 0.36 with WID. The UK is -0.26 in surveys and about +0.1 in WID.
- "Not built from tax records" should be limited to the US. From general knowledge, not checked here, the Nordic surveys draw income from registers. PSZ and AS also use the CPS to assign some transfers, so the US sources are not fully separate.
- The 0.66 is cash income per person. The matching PSZ series is cash, not the 0.45 series. PSZ cash gives 0.41 on its own mean. The note's code computed a PSZ cash figure but the note omits it.

**8. Departures from the plan are not disclosed.**
- The plan named 1980-2023 for the cross-country test. The note uses 1980-2019 without saying why. There is a good reason: the WID US series changes method in 2020 and the after-tax share jumps from 19.2% to 21.2%. To 2023 the US drift is -0.47 rather than -0.74 (still worst of 24), and pass-through is 0.67.
- The planned Nordic counterfactual was computed (US bottom half 35.5% higher) but is not reported.

**9. Missing data-quality caveat.**
WID grades the 1980 distribution at 1 on its 0-5 scale for 8 of the 24 countries: Netherlands, Belgium, Luxembourg, Austria, Switzerland, Iceland, Japan and Korea. For the 16 better-graded countries the after-tax median is +0.04, so the finding holds. Korea, which drives section 3, is among the weak ones.
WID builds US after-tax income from PSZ and other countries' from a different method (education by children in school, for example). Giving education per head in PSZ moves the US only from 0.45 to 0.48.

**10. The choice of countries matters for "worst".**
The 24 leave out Eastern Europe and the smaller high-income economies. Among all 40 high-income countries in the extract, the US is second worst after tax on `diinc` and fifth on `cainc`. The 40-country variance results (0.93 pre-tax, 0.92 after tax) were computed and not reported.

## 3. Code check
- Columns, years, units, annualisation and deflators are right, except for error 6. PSZ columns come from TB1, TC1 and TB3. AS columns come from C2-Shares. The WID codes are right for the concepts named.
- PSZ and AS use the same national income total in both 1980 and 2019, so using one mean is defensible for shares. The population unit is the problem, not the total.
- The smoothed "2000-2019" rows end in a 2017-2019 average. The label should say so.
- The PIP script picks years nearest 1980 and 2019 with a sensible rule. It treats differing spans (start 1979 to 1987) as comparable.

## 4. Suggested wording
- Section 2: "Over 1980-2019 the US had the largest fall in the after-tax bottom-50 share of 24 rich countries. Much of that fall came by 1985. Elsewhere the median change was near zero with public services counted, and about -0.13% a year on disposable income."
- Section 3: replace the variance shares with the two spreads and the slope. Drop the 70% test, or say that it could not fail.
- Section 1: lead with the shortfall in percentage points, and add the AS own-average figures.

## 5. Not checked
- Whether the raw files match what the authors publish today. I used the saved copies, except US PIP data, which I pulled again.
- Whether AS or PSZ is right on tax evasion, retirement income or other disputed choices.
- How WID assigns health and collective spending outside the US.
- What each WID data-quality grade means in detail. I took 5 as best and 1 as weak.
- PIP microdata, top-coding and the CPS redesigns.
- CBO data. The note reports a 403 and I did not try another route.
- The dossier Q1 that v2 cites, and the code that built the WID extract.
