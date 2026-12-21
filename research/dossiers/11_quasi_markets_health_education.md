# Dossier 11 — Profit incentives in credence-good and quasi-public sectors (health, education, care, prisons, infrastructure)

Prepared 2026-12-21. Independent strand; public web sources only.

**Labels.** [V1] verified this session in a primary source (paper abstract on publisher/NBER/PubMed/OpenAlex record, official report PDF, or agency release). [V2] verified only in a secondary source or a search-result snippet. [M] memory, not checked. [INF] inference. [SPEC] speculation. [NORM] normative.

**Important limitation on [V1].** For journal articles I read the *abstract* (via NBER, PubMed or the OpenAlex metadata record), not the full text. Numbers quoted are those stated in the abstract. Identification details beyond the abstract are [M] unless stated. Official reports (MedPAC, NAO, MoJ Peterborough, CREDO release) were opened as PDFs and the quoted lines read directly.

Companion data: `/home/user/Scratch/research/data/11_quasi_markets_health_education_evidence.csv` (41 rows: study, design, magnitude, verification, URL).

---

## 1. Bottom line

1. **The profit motive does what the contract pays for and neglects what it does not, and this is now measured, not just theorised.** In Stockholm, where ambulances are as-good-as-randomly dispatched, private ambulances cut costs and beat public ones on the contracted metric (response time) but raised three-year death risk by 1.4% (about 420 extra deaths a year in aggregate) [V1, Knutsson & Tyrefors QJE 2022]. This is the Hart-Shleifer-Vishny (1997) prediction that a private contractor's cost-cutting incentive is "typically too strong because he ignores the adverse effect on noncontractible quality" [V1, HSV abstract].
2. **Where the buyer is a third-party payer and quality is hard for the user to judge, high-powered ownership has repeatedly lowered quality and raised public cost.** Private-equity nursing homes: +11% mortality (IV LATE) [V1]. PE-acquired hospitals: +25.4% hospital-acquired conditions [V1]. Chain-acquired dialysis clinics: more reimbursable drugs, fewer nurses, fewer transplant waitlistings, worse hospitalisation and mortality, higher Medicare spend [V1]. For-profit certificate programmes: 11% lower earnings than public-sector comparators [V1]. Private prisons paid per occupied bed: inmates serve 90 extra days [V1].
3. **The harm is not caused by profit as such. It follows from payment rules that create a margin on something other than user welfare.** Dialysis chains over-dosed EPO while it was separately reimbursed; after 2011 bundling, doses fell about 49% [V2]. Private prisons delay release because they are paid per diem [V1]. Medicare Advantage plans code more because diagnoses drive revenue (+6% to +16% risk scores) [V1].
4. **Private provision outperforms where three conditions hold: outcomes are measured by a party the provider does not control, bad providers actually exit, and the price is fixed so competition runs on quality.** Boston lottery charters produce large gains while less-accountable "pilot" schools do not [V1]. English NHS hospital competition under centrally fixed DRG prices "saved lives without raising costs" [V1]. Swedish elder-care privatisation with competition lowered mortality [V1].
5. **Choice alone, without an entry and exit screen, can be actively harmful.** Louisiana vouchers lowered math scores by 0.4 SD in a lottery design, apparently because low-quality, low-tuition private schools selected into the programme [V1]. Chile's universal voucher added 1,000+ private schools and 20 points of private enrolment with no average achievement gain and more sorting [V1].
6. **Provider-level pay-for-performance in health is close to a null result on outcomes.** A 69-study review found no consistent effect on health outcomes in any setting [V1]. The UK QOF had no significant effect on population mortality [V1]. US Hospital Value-Based Purchasing had no mortality effect [V1]. England's Advancing Quality gains faded by 42 months [V1].
7. **Incentive pay in schools works when stakes are real and measures are broad, and fails when it is a small bonus layered on an unchanged job.** DC IMPACT (dismissal threat plus large bonus, multi-measure): +0.27 teacher SD among threatened teachers who stayed [V1]. Andhra Pradesh: +0.27/+0.17 SD [V1]. New York City school-wide bonuses: no effect [V1].
8. **Private finance of public infrastructure has cost more with unmeasured benefits.** NAO: PFI capital cost 2 to 3.75 points above gilts; one PF2 school group about 40% costlier than public finance; £199bn of future charges; "still a lack of data available on the benefits" [V1].
9. **Efficiency gains from private provision are real but are often captured as rent rather than passed to the public.** MA plans' healthcare spending is 25% below traditional Medicare for like enrollees, yet insurer revenue is 30% above their healthcare spending [V1], and Medicare pays MA $76bn (14%) more than FFS-equivalent in 2026, down from $84bn (20%) in 2025 [V1].
10. **Outcome-based contracts and impact bonds are a niche tool, not a scalable fix.** Peterborough met its threshold (9.0% vs 7.5%) [V1]; Rikers produced zero effect and was shut down [V1]; UK probation payment-by-results was abandoned at an extra cost of at least £467m [V1]; the global stock is about 292 bonds and US$764m after fourteen years [V2].

---

## 2. Evidence: mechanism -> evidence -> magnitude

### 2.1 Organising theory

Hart, Shleifer & Vishny (QJE 1997): with incomplete contracts a private provider has stronger incentives than a public employee both to innovate on quality and to cut cost, but cost-cutting is "typically too strong" because the damage to non-contractible quality is not priced [V1 abstract]. The corollary [INF]: privatise where quality is contractible or where users can observe quality and switch; keep low-powered incentives (public, nonprofit, or regulated-return) where it is neither. The empirical record below fits this well, with one refinement the theory under-weights: the *payment formula* matters as much as ownership.

### 2.2 Ownership and quality: head-to-head evidence

| Sector | Study | Design | Result | Label |
|---|---|---|---|---|
| Ambulances (Stockholm) | Knutsson & Tyrefors, QJE 2022 | Quasi-random dispatch | Private: lower cost, better response time, +1.4% 3-year mortality (about 420 deaths/yr) | V1 |
| Nursing homes (US) | Gupta, Howell, Yannelis & Gupta, NBER w28474 | IV on patient-facility match | PE ownership: +11% mortality; lower staffing and compliance; lower-risk patient mix | V1 |
| Nursing homes | Comondore et al., BMJ 2009 | Meta-analysis, 82 studies | Nonprofits: staffing ratio 1.11 (1.07-1.14); pressure ulcers OR 0.91 (0.83-0.98); two other measures n.s. | V1 |
| Hospitals (US) | Kannan, Bruch & Song, JAMA 2023 | Event-study DiD, 51 vs 259 hospitals | +25.4% hospital-acquired conditions (4.6 per 10,000; CI 2.0-7.2); falls +27.3%; CLABSI +37.7% | V1 |
| Health, all settings | Borsa et al., BMJ 2023 | Systematic review, 55 studies | PE "most consistently associated with increases in costs to patients or payers"; quality mixed to harmful | V1 |
| Dialysis (US) | Eliason, Heebsh, McDevitt & Roberts, QJE 2020 | Within-facility/patient, >1,200 acquisitions | More reimbursable drugs, nurses replaced by technicians, fewer transplant waitlistings, worse outcomes, higher Medicare spend; market power does not explain it | V1 |
| For-profit colleges | Cellini & Turner, NBER w22287 | Matched DiD, >1m students, IRS data | -1.5 pp employment, -11% earnings vs public; small insignificant gain vs no college | V1 |
| For-profit colleges | Deming, Goldin & Katz, 2012 | Controls, BPS cohort | Better retention and short-programme completion; worse unemployment, earnings, debt, default | V1 |
| Prisons (Mississippi) | Mukherjee, AEJ:Policy 2021 | Capacity-shock variation | +90 days served (4.8% of sentence); erodes half the saving; no recidivism change | V1 |
| Elder care (Sweden) | Bergman et al., JHE 2016 | Triple difference | Privatisation plus competition **lowered** mortality and cost per resident | V1 |
| For-profit charter operator (NHA) | Dynarski et al., NBER w24428 | Lotteries | +0.04 SD math per year; other outcomes n.s. | V1 |
| Liberia school outsourcing | Romero, Sandefur & Sandholtz, AER 2020 | RCT, 93 schools | +0.18 SD at double per-pupil spend; "some providers engaged in unforeseen and potentially harmful behavior" | V1 |

Reading across rows [INF]: harm is largest where (a) the user is frail or uninformed, (b) the payer is a distant third party paying a fixed or cost-linked fee, and (c) the owner's horizon is short or leveraged (private equity). Help appears where the provider faces informed choice plus real exit.

### 2.3 The payment formula as the binding incentive

- **Margin on inputs.** Chains raised doses of separately billed drugs after acquiring clinics [V1]. When Medicare folded injectables into the per-session bundle in 2011, average EPO dose fell 49.4% from its fee-for-service peak [V2, working-paper summary; not opened in full]. Same owners, opposite behaviour, different formula [INF].
- **Per-diem pay.** Mukherjee motivates the 90-day result with the standard per-occupied-bed contract; the channel is more conduct violations issued in private facilities [V1].
- **Diagnosis-based capitation.** Geruso & Layton: +6% to +16% risk scores in MA, rising with insurer-provider vertical integration [V1]. MedPAC 2026: MA risk scores were about 14% above comparable FFS in 2024; CMS's statutory minimum offset is 5.9% and CMS "has never" used its authority to go higher [V1].
- **Rebate-based intermediation.** Insulin 2014-18: list price +40.1%, manufacturer net price -30.8%, net expenditure per 100 units +3.2%; the wedge went to intermediaries [V1, Van Nuys et al.]. A PBM paid a share of rebates profits from a higher list price [INF].
- **Exclusivity keyed to a label rather than to realised need.** Of 491 novel orphan drugs (1990-2022), 20% were also approved for common diseases; one-third of those were global top-200 sellers versus 6% of rare-only drugs [V1, Miller & Lanthier]. The same paper cautions that 65% stayed single-rare-disease, so "gaming" describes a minority [V1].

### 2.4 Medicare Advantage: efficiency without pass-through

| Quantity | Value | Source |
|---|---|---|
| MA healthcare spending vs TM, same county and risk score | 25% lower | Curto et al. [V1] |
| MA insurer revenue vs their healthcare spending | 30% higher | Curto et al. [V1] |
| MA payment above FFS-equivalent, 2025 | $84bn, about 20% | MedPAC Mar 2025 [V1] |
| MA payment above FFS-equivalent, 2026 | $76bn, 14% | MedPAC Mar 2026 [V1] |
| Of 2026 gap: favourable selection / coding | $57bn / $22bn | MedPAC Mar 2026 [V1] |
| MA vs FFS before selection and coding effects | about $3bn *lower* | MedPAC Mar 2026 [V1] |
| V28 risk-model effect on coding intensity | -2.9 pp per phase-in year (2024-26) | MedPAC Mar 2026 [V1] |

Interpretation [INF]: private plans do manage care more cheaply. The benchmark-and-rebate design lets them keep the saving, convert part into supplemental benefits that attract healthier enrollees, and add revenue through coding. The technical fix (V28) worked on coding, yet plans held rebates at a record $222 per enrollee per month by adjusting bids [V1], and the larger selection component is untouched.

### 2.5 Pay-for-performance

| Programme | Design | Result | Label |
|---|---|---|---|
| 69 studies, ambulatory and hospital | Systematic review (Mendelson 2017) | Process gains short-run (low-strength); "consistently positive associations with improved health outcomes have not been demonstrated in any setting" | V1 |
| UK QOF (largest primary-care P4P) | Synthetic control, 1994-2010 | -3.68 deaths per 100,000 (CI -8.16 to 0.80), n.s. | V1 |
| US HVBP | 4,267 hospitals, 2.4m patients | Trend difference -0.03 pp/quarter (CI -0.08 to 0.13), n.s.; no subgroup benefited | V1 |
| England Advancing Quality | DiD, 1.8m admissions | Early mortality gain gone by 42 months (-0.1 pp; CI -0.6 to 0.3) | V1 |
| NY/PA cardiac report cards | DiD (Dranove et al. 2003) | Selection against sicker patients; net worse outcomes for the sick | V1 |
| NYC teacher bonuses | RCT, >200 schools (Fryer) | No effect; "if anything" negative | V1 |
| Andhra Pradesh teacher bonuses | RCT (Muralidharan & Sundararaman) | +0.27 SD math, +0.17 SD language; bonus averaged 3% of pay; beat equal-cost inputs | V1 |
| DC IMPACT | RD at rating thresholds (Dee & Wyckoff) | +11 pp exit of low performers; +0.27 SD stayers; +0.24 high performers | V1 |

Pattern [INF]: P4P fails when the bonus is small relative to income, tied to a few process metrics already near ceiling, and paid to an organisation rather than a person who can change the outcome. It works when baseline effort is low (rural India), or when it is embedded in a full personnel system with dismissal and multiple measures (IMPACT). The Mendelson review itself notes the largest gains "where baseline performance was poor" and that UK incentives were larger than US ones [V1].

### 2.6 Schools: choice, autonomy and accountability

- Boston: lottery estimates show "large and significant" gains for charters; pilot schools, which "face little risk of closure" and stay under collective bargaining, show small or negative effects [V1].
- National: CREDO 2023 finds +16 days reading and +6 days math per year; charter-management-organisation schools +27/+23; stand-alone +10/0; state spread of 109 and 120 days; special-education students do worse [V1, press release]. CREDO uses matched records, not lotteries, so selection remains a concern [INF].
- Long-run: Texas charters on average have no test effect and a *negative* earnings effect; even test-raising No Excuses schools show no earnings gain [V1, Dobbie & Fryer abstract].
- Vouchers: Louisiana -0.4 SD math and +50% failing rate [V1]; Chile no average gain, more sorting [V1].

### 2.7 Infrastructure and outcome contracts

- NAO 2018: 700+ PFI/PF2 deals, about £60bn capital, £10.3bn charges in 2016-17, £199bn still to pay. Financing 2 to 3.75 points above gilts (2 to 4 points on post-2013 deals). One PF2 school group about 40% costlier; a 2011 Treasury Committee estimate put a PFI hospital 70% above its public comparator. "There is still a lack of data available on the benefits" [V1].
- Peterborough SIB: 8.4% (cohort 1) and 9.7% (cohort 2), 9.0% overall against a 7.5% trigger; matched comparison, not randomised [V1].
- Rikers ABLE: no reduction in recidivism against a 10% threshold; programme ended 31 August 2015 [V1, Vera]. Goldman Sachs invested up to $9.6m, of which $7.2m was guaranteed by Bloomberg Philanthropies [V2, MDRC via search]. So most of the "private risk" sat with a charity [INF].
- UK probation (Transforming Rehabilitation): contracts ended 14 months early; taxpayers pay "at least £467 million more than was required under the original" contracts; payment by results abandoned [V1, NAO 2019]. NAO's reasoning, per search summary: two-year data lags and non-attributable outcomes made PbR "inappropriate" [V2].

---

## 3. Disconfirming evidence and competing explanations

1. **Private provision sometimes clearly wins on hard outcomes.** Swedish elder care (lower mortality) [V1]; NHS fixed-price competition (lower mortality, same cost) [V1]; Boston charters [V1]; a for-profit charter chain with a small positive lottery effect [V1]; Brazilian hospital management contracts that raised output without quality loss while "keeping surplus rights with the state" [V1, abstract of a 2025 working paper; identification not examined]. A blanket "profit harms quality" claim is false.
2. **Selection versus treatment.** PE and chains buy particular targets. Gupta et al. use an IV; Kannan et al. use matched DiD with only 51 treated hospitals and note patient mix shifted, so part of the adverse-event result could be coding or case-mix [INF]. The JAMA abstract's surgical-site result lacked precision [V1].
3. **Comparators are not saints.** Nonprofit hospitals and public providers also respond to payment formulas [M, Duggan 2000]. Comondore's nonprofit advantage is modest and two of four pooled measures are insignificant [V1]. Data end in 2003.
4. **For-profit colleges serve students others do not.** Deming-Goldin-Katz find better first-year retention and short-credential completion and a more disadvantaged intake [V1]. But when sanctions cut for-profit enrolment 68%, community colleges absorbed 60 to 70% of it and total enrolment fell only 2% [V1], which weakens the "access of last resort" defence.
5. **MA overpayment is contested.** Industry groups dispute MedPAC's method [V2]. Enrollees receive supplemental benefits financed by rebates, so part of the $76bn is a transfer to beneficiaries rather than pure rent [INF]. MedPAC says it cannot assess how those benefits are used or valued [V1].
6. **QOF null on mortality is not a null on care processes.** The point estimate is negative (-3.68) with a CI that nearly excludes zero [V1]; the study is underpowered for modest effects [INF].
7. **India's teacher-pay result may not travel.** Baseline absence and effort were very low [M]; US experiments (NYC [V1], Nashville POINT [M]) were null.
8. **Charter gains may be test-specific.** Texas earnings results [V1] cut against extrapolating from scores to welfare.
9. **Private prison effect is from one state** and the "no recidivism change" finding means the welfare loss is fiscal and liberty-related rather than crime-related [V1, INF].
10. **PFI counterfactual.** Public procurement also overruns; NAO explicitly declines to judge the model overall and notes lack of benefit data is "also a problem with other non-PFI projects" [V1].

---

## 4. Institutional designs tried: what worked, what failed, why

| Design | Outcome | Why | Durability / side effects |
|---|---|---|---|
| **Cohort-default-rate sanctions on colleges (1990s)** | Worked: -68% enrolment at sanctioned for-profits, students moved to lower-default community colleges [V1] | Bright-line, outcome-based eligibility for public money | Later weakened; schools managed the metric with forbearance [M] |
| **Gainful employment (2014, 2023 rules)** | Repeatedly litigated, rescinded, reissued [M]. Replaced in July 2026 by a statutory earnings test covering most degree and certificate programmes in all sectors, effective 1 July 2027 [V1, Federal Register abstract; V2 for details] | Sector-specific rules were politically fragile; a sector-neutral earnings test passed under a Republican Congress | Debt-to-earnings metric dropped [V2]; effect unknown until 2027-28 |
| **Charter authorising with closure (Massachusetts)** | Large lottery gains [V1] | Entry screening, independent state test, credible closure | Caps and political opposition limit scale [M] |
| **Vouchers without quality screen (Louisiana)** | -0.4 SD [V1] | Low voucher value and heavy regulation attracted weak schools [V1 for selection; INF] | Programme persisted [M] |
| **Universal vouchers with top-ups and selection (Chile 1981)** | No average gain, more sorting [V1] | Schools competed on intake | Reformed in 2008 and 2015 to weight vouchers and curb selection and profit [M] |
| **Bundled payment (ESRD 2011)** | EPO -49% [V2] | Removed margin on drug volume | Created undertreatment risk; a quality-incentive programme was added, which providers partly gamed [V2, title and summary of Eliason et al. "Gaming and Effort in Performance Pay"; paper not opened] |
| **Risk-adjusted capitation (MA)** | Lower utilisation but $76-84bn/yr above FFS [V1] | Payee controls the risk-adjustment inputs | V28 cut coding 2.9 pp/yr [V1]; CMS never used discretionary authority beyond statutory minimum [V1]; strong lobby |
| **Hospital P4P (HVBP, AQ)** | Null on mortality [V1] | Stakes about 1-2% of revenue [M]; composite of many measures; hospitals not individuals | Persisting despite nulls |
| **Primary-care P4P (QOF)** | Process gains, no mortality effect [V1] | Paid for recording and intermediate targets | Scotland abolished it in 2016 [M] |
| **Public report cards** | Selection against the sick [V1] | Imperfect risk adjustment visible to surgeons | Still widely used |
| **High-stakes teacher evaluation (IMPACT)** | Worked [V1] | Multi-measure, dismissal plus large base-pay rises | Required mayoral control and political cost [M]; few imitators |
| **Fixed-price hospital competition (NHS 2006)** | Lives saved, cost flat [V1] | Price regulated so rivalry is on quality; patients given choice plus information | Later reforms retreated from competition [M] |
| **Private finance (PFI/PF2)** | Higher cost, benefits unmeasured [V1] | Off-balance-sheet motive; 25-30 year inflexible contracts | UK stopped new PF2 deals in 2018 [M]; £199bn legacy [V1] |
| **Social impact bonds** | Peterborough met target [V1]; Rikers null [V1] | Rigorous measurement is the real product | 292 deals, $764m globally [V2]; high transaction cost [M] |
| **Payment by results at scale (UK probation)** | Failed, +£467m [V1] | Lagged, non-attributable outcome; thinly capitalised providers | Renationalised [M] |
| **Medicare drug negotiation (IRA)** | 22% / $6bn (first 10 drugs) [V2]; 44% / $12bn (next 15) [V1, CMS release] | Monopsony bargaining with statutory ceiling | Agency estimates, not realised savings; survived a change of administration [V1 that the 2025 release was issued under the Trump administration]; innovation effect unmeasured |
| **Hospital price transparency (2021)** | Early evidence mixed: vendor analysis reports price convergence (high rates -6.3%/yr, low rates +3.4%/yr); a Florida study finds no broad fall in charges [V2, search summaries only] | Disclosure can help sellers coordinate upward as well as buyers bargain downward [INF] | Compliance rose after penalties [V2] |

Recurring failure modes [INF]:
- **The payee controls the measurement** (MA coding, prison conduct violations, QOF exception reporting).
- **No exit** (HVBP penalties too small to threaten survival; Louisiana schools stayed in).
- **Outcome too lagged or noisy to pay on** (probation).
- **Rules targeted at an ownership type rather than a behaviour** proved politically reversible (gainful employment 2014-2023).

---

## 5. Design implications and candidate improvements

1. **Apply a contractibility test before choosing ownership and incentive power.** High-powered private incentives where the outcome is measurable by an independent party within the contract horizon; low-powered (public, nonprofit, capped-return) where it is not [INF from HSV plus Knutsson-Tyrefors]. *Tradeoff:* forgoes real cost savings. *Would change my mind:* replicated quasi-random evidence that private providers match public ones on non-contracted outcomes in frail-user settings.
2. **Audit a rotating set of non-contracted "sentinel" outcomes and claw back on them.** Stockholm's contract rewarded response time and missed mortality [V1]. Linking administrative death, readmission or earnings records to every contract, with the audited metric not announced in advance, weakens teaching-to-the-contract [SPEC, novel]. *Tradeoff:* noise at small provider scale; providers bear risk they cannot control.
3. **Take measurement out of the payee's hands.** MA: base risk scores on data plans cannot influence, or set the coding offset to the measured gap rather than the 5.9% floor [INF from MedPAC]. Prisons: release decisions and disciplinary findings made by a public officer. *Tradeoff:* administrative cost; less information.
4. **Sector-neutral outcome floors for access to public money.** The 1990s default-rate sanctions moved students to better options with a 2% fall in total enrolment [V1]; the 2026 earnings rule extends this logic to all sectors [V1/V2]. *Tradeoff:* penalises programmes serving low-wage regions or socially valuable low-paid occupations. *Would change my mind:* evidence that the 2027 rule closes programmes whose students have no substitute.
5. **Screen entry and enforce exit in choice systems.** Boston versus Louisiana is the contrast [V1]. Authorisers should close on value-added, not raw levels. *Tradeoff:* closure is disruptive and politically costly.
6. **Fix the price, compete on quality.** NHS 2006 [V1]. Where prices are negotiated, consolidation converts into price rises (see market-power strand). *Tradeoff:* administered prices are set wrongly and lobbied.
7. **Bundle to remove volume margins, and pair the bundle with a floor.** Dialysis [V1, V2]. *Tradeoff:* stinting; the paired quality programme can itself be gamed.
8. **Share efficiency gains by formula.** Set MA benchmarks by competitive bidding or below FFS so that part of the 25% utilisation saving reaches taxpayers [INF]. *Tradeoff:* fewer supplemental benefits; plan exit in rural markets.
9. **Regulate financial structure, not only ownership.** PE results point to leverage and short horizons [INF]. Candidate tools: ownership disclosure, limits on sale-leasebacks and related-party payments, minimum staffing [SPEC; none verified this session as effective]. *Would change my mind:* evidence that non-PE for-profit chains show the same mortality effect, which would make ownership form rather than leverage the issue.
10. **Use P4P sparingly and personally.** Reserve it for low-baseline settings or embed it in a full evaluation system with consequences; stop paying small organisational bonuses on process measures [INF from 2.5]. [NORM] Money spent on HVBP-style schemes would do more as independent measurement.
11. **Use private finance only for demonstrable risk transfer, and publish realised whole-life cost against a public comparator.** [INF from NAO].
12. **Treat impact bonds as funded evaluations.** Rikers' main value was a clean stop decision [INF]. Scale requires outcomes that are fast and attributable; probation shows what happens otherwise [V1].
13. **Pay intermediaries flat fees, not a percentage of a list price.** Insulin [V1]. *Tradeoff:* PBMs may bargain less hard. [SPEC]

---

## 6. Open questions and what could not be verified

- I read abstracts, not full texts, for all journal articles. Standard errors, robustness and heterogeneity beyond the abstract are unverified.
- Gupta et al.: the published RFS version may report a slightly different mortality estimate than the NBER abstract's 11%; not checked.
- Dialysis bundling (-49.4% EPO) and the "Gaming and Effort" quality-programme paper: seen only as search summaries; the Duke-hosted PDF did not download.
- Hospital price transparency effects: search summaries only; no primary study opened. Evidence is weak either way.
- 2026 earnings-accountability rule: Federal Register abstract opened; thresholds and the Education Department press release (blocked) not verified.
- IRA first-round figures (22%, $6bn) verified only via KFF as quoted in search results; second round verified in the CMS release. Both are agency estimates against prior net spending. No causal evidence on R&D effects was reviewed.
- GO Lab totals are from a May 2024 update seen in a search snippet; current totals unknown.
- Rikers investment amounts differ across sources ($9.6m with $7.2m guarantee per MDRC; a Darden case cites about $7m).
- CREDO 2015 online-charter results, Nashville POINT, Duggan (2000), Chile's later reforms, QOF withdrawal in Scotland, and the UK's 2018 PF2 halt are from memory.
- Not covered for lack of time: hospice, child-care and children's-home chains, UK Work Programme creaming and parking, US hospital-merger price effects (belongs to the market-power strand), and private-prison cost comparisons beyond Mississippi.
- Dropped: a general "nonprofit versus for-profit hospital" literature review, because older studies are cross-sectional and the PE and dialysis event studies are better identified.
- Unknown and decision-relevant: (a) whether MA favourable selection ($57bn) is fixable without ending plan choice; (b) whether the PE effect is leverage or ownership; (c) long-run earnings effects of charter and voucher schools outside Texas.

---

## 7. Sources

"Opened" means the item was fetched this session. "Abstract" means only the abstract or metadata record was read.

| # | Citation | URL | Opened? | Supports |
|---|---|---|---|---|
| 1 | Hart, Shleifer & Vishny (1997), "The Proper Scope of Government", QJE 112(4) | https://doi.org/10.1162/003355300555448 | Abstract (OpenAlex) | Non-contractible quality theory |
| 2 | Knutsson & Tyrefors (2022), "The Quality and Efficiency of Public and Private Firms: Evidence from Ambulance Services", QJE | https://doi.org/10.1093/qje/qjac014 | Abstract | +1.4% mortality, 420 deaths |
| 3 | Gupta, Howell, Yannelis & Gupta (2021), NBER w28474 | https://www.nber.org/papers/w28474 | Abstract (NBER page) | PE nursing homes +11% mortality |
| 4 | Kannan, Bruch & Song (2023), JAMA 330(24) | https://doi.org/10.1001/jama.2023.23147 | Abstract | +25.4% hospital-acquired conditions |
| 5 | Borsa et al. (2023), BMJ 382 | https://doi.org/10.1136/bmj-2023-075244 | Abstract | PE systematic review |
| 6 | Eliason, Heebsh, McDevitt & Roberts (2020), QJE 135(1) | https://doi.org/10.1093/qje/qjz034 | Abstract | Dialysis chain acquisitions |
| 7 | Eliason et al., "Measuring Clinical Effectiveness in Practice: Evidence from EPO in Dialysis" (working paper) | https://rileyleague.github.io/publications/epo-elevation | Search snippet only | EPO -49.4% after bundling |
| 8 | Comondore et al. (2009), BMJ 339:b2732 | https://doi.org/10.1136/bmj.b2732 | Abstract | Nursing-home meta-analysis |
| 9 | Bergman, Johansson, Lundberg & Spagnolo (2016), J Health Econ 49 | https://doi.org/10.1016/j.jhealeco.2016.06.010 | Abstract | Swedish privatisation lowered mortality |
| 10 | Cellini & Turner (2016), NBER w22287 (JHR 2019) | https://www.nber.org/papers/w22287 | Abstract | For-profit certificates -11% earnings |
| 11 | Deming, Goldin & Katz (2012), NBER w17710 (JEP) | https://www.nber.org/papers/w17710 | Abstract | For-profit sector description and outcomes |
| 12 | Cellini, Darolia & Turner (2020), AEJ:Policy 12(2) | https://doi.org/10.1257/pol.20180265 | Abstract | Sanctions: -68%, 60-70% offset |
| 13 | Federal Register 2026-13286, "Accountability in Higher Education ... Earnings Accountability" (final rule, 1 July 2026) | https://www.federalregister.gov/documents/2026/07/01/2026-13286/ | Abstract via FR API | New earnings test, effective 2027-07-01 |
| 14 | Geruso & Layton (2015), NBER w21222 (JPE 2020) | https://www.nber.org/papers/w21222 | Abstract | Upcoding 6-16% |
| 15 | MedPAC, March 2025 Report, Ch. 11 | https://www.medpac.gov/wp-content/uploads/2025/03/Mar25_Ch11_MedPAC_Report_To_Congress_SEC.pdf | PDF opened | $84bn, 20% |
| 16 | MedPAC, March 2026 Report, Ch. 12 | https://www.medpac.gov/wp-content/uploads/2026/03/Mar26_Ch12_MedPAC_Report_To_Congress_SEC.pdf | PDF opened | $76bn, 14%, V28, selection $57bn |
| 17 | Curto, Einav, Finkelstein, Levin & Bhattacharya (2017), NBER w23090 | https://doi.org/10.3386/w23090 | Abstract | MA 25% lower spend, revenue 30% above |
| 18 | Mendelson et al. (2017), Ann Intern Med 166(5) | https://doi.org/10.7326/m16-1881 | Abstract | P4P review |
| 19 | Ryan, Krinsky, Kontopantelis & Doran (2016), Lancet 388 | https://pubmed.ncbi.nlm.nih.gov/27207746/ | Abstract (PubMed) | QOF mortality null |
| 20 | Figueroa, Tsugawa, Zheng, Orav & Jha (2016), BMJ 353:i2214 | https://doi.org/10.1136/bmj.i2214 | Abstract | HVBP null |
| 21 | Kristensen et al. (2014), NEJM 371 | https://doi.org/10.1056/nejmoa1400962 | Abstract | Advancing Quality fade-out |
| 22 | Dranove, Kessler, McClellan & Satterthwaite (2003), JPE 111(3) | https://doi.org/10.1086/374180 | Abstract | Report-card selection |
| 23 | Gaynor, Moreno-Serra & Propper (2013), AEJ:Policy 5(4) | https://doi.org/10.1257/pol.5.4.134 | Abstract | NHS competition saved lives |
| 24 | Mukherjee (2021), AEJ:Policy 13(2) | https://doi.org/10.1257/pol.20170474 | Abstract | Private prisons +90 days |
| 25 | Miller & Lanthier (2024), Health Affairs 43(1) | https://doi.org/10.1377/hlthaff.2023.00219 | Abstract | Orphan drug expansions |
| 26 | Van Nuys, Ribero, Ryan & Sood (2021), JAMA Health Forum 2(11) | https://doi.org/10.1001/jamahealthforum.2021.3409 | Abstract | Insulin list vs net |
| 27 | CMS press release, 25 Nov 2025 | https://www.cms.gov/newsroom/press-releases/cms-delivers-savings-seniors-15-major-drugs-cancer-chronic-disease | Opened | 44%, $12bn |
| 28 | KFF, "Key Facts About Medicare Drug Price Negotiation" | https://www.kff.org/medicare/issue-brief/key-facts-about-medicare-drug-price-negotiation/ | Search summary only | 22%, $6bn |
| 29 | Abdulkadiroglu, Angrist, Dynarski, Kane & Pathak (2009), NBER w15549 (QJE 2011) | https://www.nber.org/papers/w15549 | Abstract | Boston charters vs pilots |
| 30 | CREDO (2023), National Charter School Study III, press release | https://credo.stanford.edu/wp-content/uploads/2023/06/NCSS3-Press-Release-.pdf | PDF opened | +16/+6 days |
| 31 | Dynarski, Hubbard, Jacob & Robles (2018), NBER w24428 | https://www.nber.org/papers/w24428 | Abstract | For-profit charter +0.04 SD |
| 32 | Dobbie & Fryer (2016), NBER w22502 | https://www.nber.org/papers/w22502 | Abstract | Texas charters and earnings |
| 33 | Abdulkadiroglu, Pathak & Walters (2018), AEJ:Applied 10(1); NBER w21839 | https://doi.org/10.1257/app.20160634 | Abstract (both) | Louisiana -0.4 SD |
| 34 | Hsieh & Urquiola (2003), NBER w10008 (JPubE 2006) | https://www.nber.org/papers/w10008 | Abstract | Chile vouchers |
| 35 | Romero, Sandefur & Sandholtz (2020), AER 110(2) | https://doi.org/10.1257/aer.20181478 | Abstract | Liberia +0.18 SD |
| 36 | Fryer (2013), J Labor Econ 31(2) | https://doi.org/10.1086/667757 | Abstract | NYC null |
| 37 | Muralidharan & Sundararaman (2011), JPE 119(1) | https://doi.org/10.1086/659655 | Abstract | India +0.27/+0.17 SD |
| 38 | Dee & Wyckoff (2013), NBER w19529 (JPAM 2015) | https://www.nber.org/papers/w19529 | Abstract | IMPACT |
| 39 | NAO (2018), "PFI and PF2", HC 718 | https://www.nao.org.uk/wp-content/uploads/2018/01/PFI-and-PF2.pdf | PDF opened | 2-3.75%, 40%, £199bn |
| 40 | Anders & Dorsett / Ministry of Justice (2017), Peterborough SIB cohort 2 results | https://assets.publishing.service.gov.uk/media/5a759df0ed915d506ee80304/peterborough-social-impact-bond-cohort-2-results-report.pdf | PDF opened | 9.7%, 9.0%, 7.5% |
| 41 | Vera Institute, ABLE programme evaluation page | https://www.vera.org/publications/rikers-adolescent-behavioral-learning-experience-evaluation | Opened | Rikers null, 10% threshold |
| 42 | MDRC, Social Impact Bond Project at Rikers Island | https://www.mdrc.org/work/projects/social-impact-bond-project-rikers-island | Search summary only | $9.6m, $7.2m guarantee |
| 43 | NAO (2019), "Transforming Rehabilitation: Progress review" | https://www.nao.org.uk/wp-content/uploads/2019/02/Transforming-Rehabilitation-Progress-review.pdf | PDF opened | £467m, PbR abandoned |
| 44 | GO Lab, May 2024 impact bond landscape | https://golab.bsg.ox.ac.uk/community/news/may-2024-impact-bond-landscape/ | Search summary only | 292 bonds, $764m |
| 45 | Healthcare Dive / Axios / Brookings on hospital price transparency | https://www.healthcaredive.com/news/Has-hospital-price-transparency-affected-healthcare-costs/883794/ | Search summary only | Mixed early evidence |
| 46 | Insper working paper (2025), "Public Services under Private Management" (Brazil OSS) | https://doi.org/10.11132/bib.qvej6337 | Abstract | Management contracts with state-held surplus rights |
