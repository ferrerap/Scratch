# Q2 — Which public policies "pay for themselves"? An original re-analysis of the MVPF evidence

Access date for every source: 2026-12-21. Independent strand; public sources only.

Labels: [V1] primary source opened this session; [V1-computed] number produced by my code from the authors' published data; [V2] secondary source opened; [M] memory, unchecked; [INF] inference; [SPEC] speculation; [NORM] normative.

MVPF = beneficiaries' willingness to pay (WTP) / net cost to government after all fiscal feedbacks. "Infinite" means WTP > 0 and net cost < 0: the policy more than repays its outlay.

---

## 0. What I obtained, and what I could not

| Item | Status | Provenance |
|---|---|---|
| Hendren & Sprung-Keyser (2020) policy-level results: 108 policies + 12 category averages, 300+ columns (MVPF, 95% CI, cost, WTP, discount-rate, tax-rate and publication-bias variants) | Obtained | `welfare_website_data.zip`, Harvard Dataverse doi:10.7910/DVN/T5AKAW, file id 3630541 (`https://dataverse.harvard.edu/api/access/datafile/3630541`) |
| Hahn, Hendren, Metcalfe, Sprung-Keyser climate replication package: 100 policy rows (96 with an MVPF), point estimates under ~80 saved specifications | Obtained | `git clone https://github.com/Policy-Impacts/mvpf-climate` (`data/policy_details_v3.xlsx`, `data/4_results/*/compiled_results_all_uncorrected_vJK.dta`) |
| H&SK replication code | Obtained, read README only | `https://github.com/OpportunityInsights/welfare_analysis` |
| Live Policy Impacts Library (the page reports "451 total policies" and a "Download All Data (CSV)" button) | **Not obtained.** Direct requests return a Cloudflare 403; the CSV button has no static URL; web.archive.org is blocked by this environment's egress policy. I did not try to get round the block. | `https://policyimpacts.org/policy-impacts-library/` (page text read via the fetch tool) |
| H&SK (2020) paper | Opened (89 pp.) | `https://opportunityinsights.org/wp-content/uploads/2019/07/Welfare_paper.pdf` |
| García & Heckman, "Three Criteria for Evaluating Social Programs" (IZA DP 15573) | Opened | `https://www.econstor.eu/bitstream/10419/265794/1/dp15573.pdf` |
| Vohra, "Inference for the Marginal Value of Public Funds" (arXiv 2410.00217v3) | Opened (abstract and introduction) | `https://arxiv.org/pdf/2410.00217` |
| Hahn et al. paper text (NBER w32728 / AER 2026) | **Not opened** (NBER 403). Abstract only, via OpenAlex. | `https://api.openalex.org/works/doi:10.1257/aer.20250166` |
| Unjournal evaluations of Hahn et al. | **Not opened** (403). Summary abstract only, via OpenAlex. | doi:10.21428/d28e8e57.168646d1 |

Consequences of the gaps:
- The analysis covers 108 US social policies (the 2020 vintage) and 96 climate policies, not the 451 now in the library. Criminal justice, tax enforcement, firm taxes and non-US social policies are absent. [V1]
- The H&SK paper's abstract refers to 133 policy changes; the published website file holds 108 (the table notes say welfare-to-work policies are excluded). [V1]
- The climate result files hold point estimates only (`replications == 0`, CI columns empty). A CI spreadsheet in the repo (`App_Table3_CI_with_cis_new.xlsx`) shows identical bounds across SCC values and some bounds that exclude the point estimate, so I did not use it. Climate results below carry no sampling uncertainty. [V1-computed]

Code and outputs:
- `/home/user/Scratch/research/code/Q2_mvpf_hsk2020.py` → `data/Q2_hsk2020_*.csv`, `Q2_hsk2020_run_log.txt`, `Q2_hsk2020_mvpf_vs_age.png`, `Q2_hsk2020_category_shares.png`
- `/home/user/Scratch/research/code/Q2_mvpf_climate2024.py` → `data/Q2_climate_*.csv`, `Q2_climate_run_log.txt`, `Q2_climate_group_medians.png`

Data-handling choices that affect numbers:
- `mvpf_l` contains the strings `#NAME?` (an Excel-mangled −Inf) and `Inf`; I parsed them as −∞ and +∞.
- 103 of 108 policies have a CI.
- "Wide CI" is my definition: the 95% interval contains values below 1 and also reaches 5 or infinity.
- I did not use the `mvpf_lbwtp` (lower-bound WTP) column: several values (about 0.01 for job-training programmes) could not be reconciled with the paper's description.

---

## 1. Findings (a): MVPF by category and beneficiary age — H&SK 2020 sample

All numbers [V1-computed] from `Q2_mvpf_hsk2020.py`; tables in `Q2_hsk2020_by_category.csv` and `Q2_hsk2020_by_age.csv`.

**Overall (n = 108).** Median MVPF 1.18. 28.7% have MVPF ≥ 5 or infinite, 16.7% are infinite, 43.5% are below 1. Only 17.6% have negative net cost. Uncertainty is large: of the 103 with CIs, 19.4% have a CI entirely above 1, 20.4% entirely below 1, and 41.7% are "wide".

| Category | n | Median MVPF | Share ≥5 or ∞ | Share <1 | Share net cost <0 | CI wholly >1 | CI wholly <1 | Wide CI | Median age |
|---|---|---|---|---|---|---|---|---|---|
| Health Child | 4 | ∞ | 1.00 | 0.00 | 0.75 | 1/4 | 0/4 | 3/4 | 9 |
| Neighborhoods (MTO) | 3 | ∞ | 0.67 | 0.33 | 0.67 | 1/3 | 0/3 | 2/3 | 10 |
| Child Education | 10 | 27.8 | 0.60 | 0.20 | 0.50 | 5/10 | 0/10 | 4/10 | 4 |
| College Adult (tax credits, deductions) | 18 | 8.4 | 0.56 | 0.33 | 0.28 | 0/18 | 0/18 | 18/18 | 25 |
| College Child | 22 | 3.24 | 0.32 | 0.14 | 0.14 | 8/22 | 0/22 | 11/22 | 20 |
| Top Taxes | 5 | 1.85 | 0.40 | 0.00 | 0.20 | 2/5 | 0/5 | 1/5 | 49 |
| Nutrition | 4 | 0.98 | 0 | 0.50 | 0 | 1/4 | 2/4 | 1/4 | 50 |
| Health Adult | 6 | 0.97 | 0 | 0.50 | 0 | 1/3 | 0/3 | 0/3 | 44 |
| Cash Transfers | 7 | 0.92 | 0 | 0.71 | 0 | 1/7 | 3/7 | 1/7 | 30 |
| Housing Vouchers | 3 | 0.91 | 0 | 0.67 | 0 | 0/3 | 2/3 | 0/3 | 31 |
| Disability Ins. | 4 | 0.87 | 0 | 1.00 | 0 | 0/4 | 4/4 | 0/4 | 49 |
| Supp. Sec. Inc. | 2 | 0.75 | 0 | 1.00 | 0 | 0/2 | 1/2 | 0/2 | 33 |
| Unemp. Ins. | 10 | 0.71 | 0 | 0.90 | 0 | 0/10 | 6/10 | 0/10 | 39 |
| Job Training | 10 | 0.52 | 0 | 0.80 | 0 | 0/8 | 3/8 | 2/8 | 27 |

| Age bin | n | Median MVPF | Share ≥5 or ∞ | Share <1 | Share net cost <0 | CI wholly >1 | Wide CI |
|---|---|---|---|---|---|---|---|
| 0–5 | 7 | 43.6 | 0.71 | 0.14 | 0.43 | 0.71 | 0.29 |
| 6–17 | 9 | ∞ | 0.78 | 0.11 | 0.78 | 0.22 | 0.67 |
| 18–24 | 36 | 3.24 | 0.39 | 0.25 | 0.19 | 0.22 | 0.56 |
| 25–44 | 34 | 0.90 | 0.06 | 0.62 | 0.00 | 0.10 | 0.21 |
| 45–64 | 18 | 0.78 | 0.17 | 0.67 | 0.11 | 0.11 | 0.50 |
| 65+ | 4 | 0.90 | 0.00 | 0.75 | 0.00 | 0.00 | 0.00 |

**Age gradient.**
- Spearman ρ between beneficiary age and MVPF rank is −0.47 (p = 2×10⁻⁷, n = 108).
- A linear probability model gives −11.8 percentage points (HC1 s.e. 2.2) in P(MVPF ≥ 5 or ∞) per decade of age.
- Adding controls for RCT design, implementation year and log beneficiary income moves it to −14.5 pp (s.e. 2.3).
- This is a cross-policy association in a hand-selected literature sample, not a causal effect of age. [INF]

**Authors' own pooled category averages** (rows with `group_average == 1`):

| Category | Pooled MVPF | 95% CI |
|---|---|---|
| Child Education | ∞ | [17.8, ∞] |
| Health Child | ∞ | [24.8, ∞] |
| College Child | ∞ | [4.2, ∞] |
| Top Taxes | 3.03 | [1.35, ∞] |
| Health Adult | 0.89 | [0.56, 1.57] |
| Disability Ins. | 0.85 | [0.82, 0.88] |
| Housing Vouchers | 0.77 | [0.74, 0.81] |
| Supp. Sec. Inc. | 0.75 | [0.64, 0.85] |
| Cash Transfers | 0.74 | [0.36, 1.47] |
| Unemp. Ins. | 0.61 | [0.53, 0.74] |
| Job Training | 0.44 | [−19.6, 0.91] |
| College Adult | −5.6 | [−∞, ∞] |

My recomputation (mean WTP / mean net cost over the baseline sample) reproduces the point estimates. [V1-computed]

The paper's headline matches: "direct investments in low-income children's health and education have historically had the highest MVPFs, on average exceeding 5 ... smaller MVPFs for policies targeting adults, generally between 0.5 and 2." [V1, Welfare_paper.pdf abstract]

---

## 2. Findings (b): what is robust and what is not

### 2.1 Robust

- **Adult transfers and social insurance sit below 1, tightly.** Unemployment insurance, disability insurance, SSI, housing vouchers and cash transfers have medians of 0.71–0.92 under every sample and assumption I ran (baseline, restricted, RCT-only, drop-wide-CI, publication-bias-corrected, discount rates 1–10%, tax rates 10–30%); see `Q2_hsk2020_robustness_by_category.csv`. Their CIs are narrow. These are the best-estimated numbers in the dataset. [V1-computed]
- **Job training is the best-identified disappointment.** All 10 programmes are RCT/lottery/RD designs. Median 0.52, pooled 0.51, leave-one-out range 0.42–0.61, none ≥ 5, and the authors' pooled CI upper bound is 0.91. [V1-computed]
- **Child-targeted categories beat adult-targeted ones under every sample restriction** (child = Child Education, Health Child, College Child):

| Specification | Child n | Child median | Child share ≥5/∞ | Adult n | Adult median | Adult share ≥5/∞ |
|---|---|---|---|---|---|---|
| All 108 | 36 | 4.45 | 0.47 | 72 | 0.91 | 0.19 |
| Baseline sample | 27 | 10.2 | 0.56 | 68 | 0.90 | 0.19 |
| Restricted sample | 11 | ∞ | 0.91 | 48 | 0.84 | 0.06 |
| Drop wide-CI policies | 18 | 33.3 | 0.61 | 42 | 0.89 | 0.05 |
| Publication-bias corrected | 36 | 3.79 | 0.39 | 72 | 0.89 | 0.17 |
| RCT/lottery/RD only | 18 | 2.26 | 0.39 | 27 | 0.80 | 0.07 |
| Implemented 1990 or later | 25 | 2.49 | 0.36 | 52 | 0.91 | 0.23 |

  Dropping wide-CI policies strengthens the contrast: it removes all 18 College Adult policies, which were the only adult category with many high point estimates. [V1-computed]

- **Pooled child-category MVPFs survive leave-one-out.** Child Education never falls below 54 when any one of its 4 baseline policies is dropped; College Child never below 7.2; Health Child stays infinite. [V1-computed, `Q2_hsk2020_pooled_category_mvpf.csv`]

### 2.2 Fragile

- **The discount rate is the most important assumption.** The baseline is 3% real ("discounted back ... using a 3% discount rate" [V1, paper fn. 26]).

| | Baseline 3% | 5% | 7% | 10% |
|---|---|---|---|---|
| Child-targeted median MVPF | 4.45 | — | 1.31 | 1.01 |
| Adult-targeted median MVPF | 0.91 | — | 0.89 | 0.89 |
| Child share ≥5 or ∞ | 0.47 | — | 0.26 | 0.11 |
| Pooled Child Education MVPF | ∞ | 9.85 | 2.63 | 0.89 |
| Pooled College Child MVPF | ∞ | 17.3 | 5.76 | 2.68 |
| Pooled Health Child MVPF | ∞ | ∞ | 6.66 | 2.57 |
| Pooled net cost per $: Child Education | −0.21 | 0.29 | 0.59 | 0.80 |
| Pooled net cost per $: College Child | −0.33 | 0.34 | 0.73 | 1.05 |
| Pooled net cost per $: Health Child | −0.78 | −0.02 | 0.34 | 0.58 |

  The literal claim "pays for itself" holds at 3% but not at 5% for child education and college. The claim "MVPF well above adult programmes" holds up to 7% on pooled averages; at 10% child education falls to 0.89. The adult categories do not move because their costs and benefits are contemporaneous. [V1-computed] So the child-investment result is a statement about the government's cost of capital as much as about the programmes. [INF]

- **Most individual "high MVPF" estimates are statistically weak.** Of 31 policies with a point estimate ≥ 5 or infinite and a CI, 18 have a CI that includes values below 1. Only 8 of 103 have a CI lower bound ≥ 5: Cal Grant GPA, CPC preschool, FIU admission, Head Start, K-12 spending, Medicaid for pregnant women, MTO young children, Texas Pell. Only 6 have a lower bound that is itself infinite. [V1-computed]
- **College Adult is uninformative.** All 18 CIs are "wide"; the pooled CI is [−∞, ∞]; the median flips from 8.4 to 2.2 under publication-bias correction. [V1-computed]
- **Better-identified studies give lower numbers.** RCT/lottery/RD policies have median 0.96 against 1.38 for other designs, and 20% against 35% at ≥ 5/∞. Within College Child the median is 1.86 for RCT-type designs (n = 13) against 4.00 otherwise (n = 9); within Child Education, 7.1 (n = 4) against ∞ (n = 6). This is partly composition (job training is all RCTs), but the within-category pattern is in the direction publication or specification-search bias would produce. [V1-computed; interpretation INF]
- **Publication-bias correction is modest in aggregate but concentrated.** Counts at ≥ 5/∞ fall from 31 to 26; Health Child falls from 4/4 to 2/4. [V1-computed] The paper describes an alternative assuming significant positive child results are "35 times more likely to be published" and says "our primary conclusions still hold". [V1] I could not determine which of the four correction modes the `mvpf_pbc` column uses.
- **Small cells.** Health Child n = 4, Neighborhoods n = 3 (three slices of one experiment), baseline Child Education n = 4. The dominant categories rest on about a dozen underlying studies. [V1-computed]
- **Restricted-sample age gradient is not significant.** Spearman ρ falls to −0.14 (p = 0.30, n = 59), because the restricted sample drops most 18–24 college policies and leaves a bimodal child-versus-adult split. The category contrast survives; a smooth "younger is better" gradient is not established. This matches the paper's own statement that it does not observe "diminishing marginal returns throughout childhood". [V1-computed; V1]

---

## 3. Findings (c): climate policies — subsidies, nudges, taxes

All [V1-computed] from `Q2_mvpf_climate2024.py`. Baseline specification is the authors' run `full_current_193` (2020 context, social cost of carbon $193/t). "Baseline US sample" means not flagged extended, international or regulation: 61 policies. Point estimates only.

For revenue raisers the MVPF is the welfare cost per $1 of revenue raised, so lower is better.

| Group (baseline US sample) | n | SCC $76 | SCC $193 | SCC $337 | No learning-by-doing | US-resident benefits only |
|---|---|---|---|---|---|---|
| Wind production credits | 3 | 3.20 | 5.30 | 8.43 | 3.71 | 1.27* |
| Residential solar | 5 | 2.89 | 3.82 | 5.54 | 1.31 | 0.50* |
| Electric vehicles | 3 | 1.36 | 1.47 | 1.63 | 0.96 | 0.61* |
| Hybrid vehicles | 3 | 1.00 | 1.01 | 1.02 | 1.00 | 0.97* |
| Appliance rebates | 8 | 0.99 | 1.09 | 1.28 | 1.09 | 0.93 |
| Vehicle retirement | 3 | 0.92 | 1.04 | 1.19 | 1.04 | 0.87 |
| Weatherization | 5 | 0.79 | 0.92 | 1.11 | 0.92 | 0.76 |
| Home energy reports (nudge) | 4 | 1.24 | 2.07 | 3.14 | 2.07 | 0.45 |
| Other nudges | 6 | 0.81 | 1.10 | 1.82 | 1.10 | 0.39 |
| Gasoline taxes (revenue raiser) | 12 | 0.80 | 0.64 | 0.43 | 0.64 | 0.87 |
| Cap and trade (revenue raiser) | 2 | 0.36 | 0.14 | −0.14 | 0.14 | 0.46 |

Values are medians of policy point estimates. \* For wind, solar, EV and hybrid policies the three-way WTP split in the data (US present, US future, rest of world) does not sum to total WTP, so I rescaled proportionally; treat these four as approximate. [INF]

What the table shows:
1. **Instrument ranking at the baseline.** Wind PTC and residential solar are the only subsidy groups clearly above 2. EV, appliance, hybrid, vehicle-retirement and weatherization subsidies cluster around 1, which is the value of a non-distortionary cash transfer. Across all 32 baseline subsidies the median is 1.25; 84% exceed 1 but only 9% reach 5. Nudges have median 1.37 and range from 0.28 to 3.0. Gas taxes raise revenue at a welfare cost of $0.64 per dollar; all 12 baseline gas-tax estimates are below 1 (0.44–0.95). This matches the abstract's qualitative claims: clean-energy production subsidies "have higher MVPFs than all other subsidies ... including EV subsidies"; "Fuel taxes and cap-and-trade policies are highly efficient means of raising revenue." [V2, OpenAlex abstract of doi:10.1257/aer.20250166]
2. **Learning-by-doing carries solar and EVs.** Removing it cuts residential solar from 3.82 to 1.31 and EVs from 1.47 to 0.96, and takes the share of subsidies at ≥ 5 from 9% to 0%. Wind stays high at 3.71. The top of the ranking therefore depends on a modelled spillover (future cost declines caused by today's subsidy), not on a directly estimated treatment effect. [V1-computed; INF]
3. **The social cost of carbon matters about as much as the instrument.** At $76/t only 50% of subsidies exceed 1 and none reach 5; at $337/t, 91% and 19%. Nudges flip from 0.82 to 2.07. [V1-computed]
4. **Most of the benefit accrues outside the United States.** The rest-of-world share of WTP is about 84% for home energy reports, 80% for other nudges and 63–66% for wind and solar. Counting only US residents, the share of subsidies with MVPF > 1 falls from 84% to 22% and the nudge median falls to 0.41. A national budget authority acting on domestic benefits alone would reject most of them; they pass on global welfare. [V1-computed] This is a collective-action problem between countries that the MVPF number hides. [INF]
5. **In-context versus 2020 context.** Evaluated in the year each policy was studied, EV subsidies are 0.87 and hybrids 0.77 (below 1) and solar is 1.87. External validity over time is weak: the same instrument has a different MVPF as grid mix and technology cost change. [V1-computed]
6. **International policies** (n = 14) have median 4.80 with a range from −2.28 (India cookstoves) to 323 (Kenya cookstoves). The high values reflect very cheap abatement abroad; each rests on a single study. [V1-computed]

---

## 4. Findings (d): limits of the MVPF framework

1. **It is not a social-optimality criterion and it ignores the cost of raising funds.** García & Heckman: the MVPF "does not adopt a social optimality perspective. It evaluates the optimality of expenditures assuming a predetermined aggregate budget without considering the social costs of raising that budget." They add that tax revenue recouped "is not a benefit to society but instead may be a boost to the budget of the government, and crucially depends on particular details of tax schedules"; and "BCR ignores the scale of net benefits. This is a general property of any ratio measure, including BCR and MVPF." [V1, IZA DP 15573]
   - Finkelstein & Hendren's reply is that one compares the MVPF of the spending with the MVPF of the financing instrument, rather than assuming a marginal cost of funds. [V2, OpenAlex abstract of doi:10.1257/jep.34.4.146; detail M]
   - My reading: the critique is correct that an MVPF alone does not say "do it"; it needs a paired revenue source. My data show the pairing matters: top-tax changes have pooled MVPF 3.03 [1.35, ∞], while gas taxes are about 0.64. [V1-computed; INF]
2. **The denominator depends on the tax code.** Raising the assumed tax-and-transfer rate from 10% to 30% moves the child-targeted median from 3.6 to 7.5. The same human-capital gain "pays for itself" in a high-tax country and not in a low-tax one. [V1-computed; INF]
3. **Ratio instability near zero net cost.** When net cost is near zero the MVPF jumps between large positive, infinite and negative. Examples in the data: Texas community college 349.5; TRA86 44.3; the College Adult pooled CI [−∞, ∞]. Medians and shares of unbounded ratios are crude summaries. Net cost per programme dollar and WTP per programme dollar (§5) are better-behaved. [V1-computed; INF]
4. **Inference.** H&SK did not have microdata and assumed correlation structures between inputs "to maximise the width of our confidence intervals where estimates are from the same sample". [V1, replication README] Vohra (2025) argues that valid inference needs worst-case intervals when "the correlation structure is unknown" and illustrates with eight policies. [V1, arXiv abstract] I did not extract his policy-level results.
5. **General equilibrium and scale.** "We refrain from incorporating general equilibrium effects in our willingness to pay due to a lack of evidence on this point ... If the college earnings premium were driven by signaling effects then we would expect other individuals to have a negative willingness to pay." [V1, paper fn. 29] Every child and college MVPF is a partial-equilibrium, marginal-expansion number. Scaling to a national programme changes skill prices, teacher and slot quality, and the marginal participant. [INF]
6. **External validity and replication.**
   - Tennessee's statewide pre-K RCT (n = 2,990) found children assigned to pre-K "had lower state achievement test scores in third through sixth grades than control children". [V2, OpenAlex abstract of doi:10.1037/dev0001301]
   - A replication of Deming's Head Start sibling design with ten more years of data "found no statistically significant impacts on earnings" and "mostly negative Head Start impacts" for later cohorts. [V2, OpenAlex abstract of doi:10.3102/0162373720948884]
   - Against that, Boston's universal preschool lottery study found higher college attendance and high-school graduation with no test-score effect. [V2, OpenAlex abstract of doi:10.1093/qje/qjac036]
   - The high-MVPF child estimates are concentrated in cohorts from the 1960s–1990s. In this dataset the child-targeted median for policies implemented in 1990 or later is 2.49, against 4.45 overall. [V1-computed]
7. **Long-run projection.** Child MVPFs depend on forecasting earnings decades beyond the observed window. The paper reports that results are "not very sensitive" to a zero-income-growth forecast. [V1] The discount-rate results in §2.2 show how sensitive they are to how those distant flows are valued. [V1-computed]
8. **Selection of what gets studied.** The sample is the set of policies with a publishable causal estimate. The paper says "Not all policies have been studied with the same degree of completeness ... an omitted impact could affect our welfare analysis." [V1] The Andrews–Kasy correction handles selective publication of results, not selective choice of which programmes are evaluated. [INF]
9. **Distribution.** The MVPF weights every beneficiary's dollar equally; welfare weights have to be applied by the user. The paper notes "no clear relationship in our sample between MVPFs and the incomes of beneficiaries when including direct investments in children." [V1] In my regression the log-income coefficient is +0.084 (s.e. 0.048): no evidence of an equity–efficiency trade-off for child investment, and no strong evidence the other way. [V1-computed]
10. **Willingness to pay for earnings gains** is taken as the after-tax income change, which ignores effort and leisure costs and non-earnings benefits. I did not test this (see §0 on `mvpf_lbwtp`). [V1, paper description; INF]

---

## 5. Findings (e): implications for the research question

**Where collective investment raises individual earning capacity enough to recoup its cost.** The cleanest statistic is the fiscal offset: 1 − net cost / programme cost, the share of each public dollar that comes back through later taxes and lower transfers.

| Category | Median fiscal offset per $1 | Reading |
|---|---|---|
| Neighborhoods (n = 3, one experiment) | 3.44 | More than repaid, on thin evidence |
| Health Child | 1.64 | More than repaid |
| Child Education | 1.01 | Repaid |
| College Adult | 0.52 | Half repaid; very noisy |
| Top Taxes | 0.46 | A top-rate cut recovers about half of its static cost |
| Job Training | 0.16 | Little comes back |
| College Child, Nutrition | 0.00 | Median policy recoups nothing net |
| Cash Transfers | −0.09 | Costs slightly more than the outlay |
| Disability Ins. | −0.17 | |
| Health Adult | −0.24 | |
| Supp. Sec. Inc. | −0.33 | |
| Unemp. Ins. | −0.65 | Each $1 costs $1.65 after reduced work |

[V1-computed]

1. **The pattern is about the kind of investment, not generosity.** The policies where public money becomes private earning power are those that build human capital before labour-market entry (children's health coverage, school spending, preschool, college access for marginal students) and those that move young children to better environments. Their beneficiaries' later earnings are the mechanism by which the government is repaid. Adult transfers have the opposite sign on earnings, so the government pays twice. [V1-computed; INF]
2. **"Raise earnings" is not sufficient: design and timing matter.** Job training has the explicit aim of raising adult earnings and yet has the lowest MVPF of any category, with the best identification in the dataset. Intent to build productivity does not guarantee a return. [V1-computed] Later sectoral-training evaluations reportedly show larger effects than this 2020 vintage captures. [M]
3. **Robust core versus contested halo.**
   - Robust: adult transfer and insurance programmes return less than $1 of benefit per net dollar; pooled child health and education categories return several dollars per net dollar at discount rates up to about 7%.
   - Contested: the literal "pays for itself" claim, which needs about a 3% government discount rate; any single child programme; the top-tax-cut MVPFs; solar and EV subsidies (learning-by-doing); and all climate MVPFs from a purely national viewpoint.
   [V1-computed; INF]
4. **The financing side is the complement.** MVPF logic says welfare rises when spending with a high MVPF is funded from revenue with a low one. The lowest-MVPF revenue sources in the data are corrective taxes: gasoline taxes at about 0.64 and cap-and-trade at about 0.14, where the "distortion" is the correction of an externality. The highest-MVPF uses are child health and education. Pairing them is the one design the data support most directly. [V1-computed; NORM on desirability]
5. **Why this bears on capitalism's incentive structure.** Under-investment in children is a missing-market problem: children cannot borrow against future earnings, parents are credit-constrained, and a large share of the return accrues to the future tax base. The state is in effect an equity holder in each child's earnings through the tax system, and the MVPF measures the return on that stake. The paper raises the possibility that high-MVPF child policies are under-supplied "as low-income children have little political power." [V1] It does not test this.
6. **Design hypotheses that follow** [SPEC]:
   - (i) Score child-investment programmes with long-horizon fiscal feedback, so their budget cost reflects expected repayment.
   - (ii) Fund them explicitly from corrective taxes.
   - (iii) Treat adult insurance programmes as insurance, justified by risk protection and distribution, and do not expect them to be self-financing.
   - (iv) Require replication at scale before assuming model-programme MVPFs carry over; the Tennessee pre-K result is the warning.
7. **What the evidence does not show.** It does not show that scaling these programmes nationally would keep the same returns, that the 1960s–1990s cohort effects persist today, or that ranking by MVPF is welfare-optimal without specifying financing and scale (García–Heckman). [INF]

---

## 6. Directions dropped

- **Bulk scrape of the live 451-policy library**: blocked (§0). I did not use the fetch tool's summarising model to transcribe numbers, since that would put unverifiable figures into the analysis.
- **Climate confidence intervals**: the saved result files have none and the CI spreadsheet is internally inconsistent.
- **`mvpf_lbwtp` sensitivity**: values could not be reconciled.
- **Re-running the Stata pipeline** from causal-estimate inputs: no Stata, and the published outputs were sufficient.
- **Vohra's policy-level re-inference and the Unjournal evaluations**: not extracted or not reachable.
