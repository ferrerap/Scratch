# Dossier 12 — Novel and frontier mechanism designs: evidence from actual trials

Research date: 21 Dec 2026. Independent web research only (public sources).

**Labels.** [V1] = verified this session in a primary source I opened (the paper's own abstract/text, the official dataset, the operator's own report). "V1-abs" = only the paper's own abstract was opened (via NBER, IDEAS/RePEc, PMC or OpenAlex), not the full text. [V2] = verified in a secondary source I opened. [V2-s] = seen only in a web-search result summary; the underlying page was NOT opened (weakest verified tier; treat as a lead). [M] = memory, not checked. [INF] = my inference. [SPEC] = speculation. [NORM] = normative.

**Access limits.** web.archive.org, SSRN, Wiley, ScienceDirect, econstor, fcc.gov (main site), accc.gov.au and several university repositories refused connections. Several full texts could therefore not be opened; this is flagged per claim and in section 6.

---

## 1. Bottom line

1. **The mechanisms that are proven at scale share one feature: the designer controls identity, the outcome measure and the budget.** Spectrum auctions, kidney exchange, the medical match, catch shares, water markets, qui tam bounties, instant-payment rails and automatic-enrolment child accounts all run on a verified registry of participants and a hard, auditable unit (MHz, a transplant, a tonne of fish, a megalitre, a recovered dollar, a payment). [INF]
2. **The mechanisms that fail or stay small are the ones that depend on self-report without a credible check.** Quadratic funding without identity (Gitcoin: 36% of contributors flagged as sybil in GR14 [V1]), self-assessed land values without an enforced buy-out (Taiwan: declared values about 50% of market [V1]), and retroactive funding judged by unpaid voters (Optimism RetroPGF 3: 967 spam applications excluded, top-1% vs median reward only about 6x [V1]). [INF]
3. **Bounties for private information are the cheapest high-yield design found.** US False Claims Act: >$85bn recovered since 1986; FY2025 $6.8bn, of which >$5.3bn from whistleblower (qui tam) suits; relator share 15–30% [V1]. The causal deterrence evidence is supportive but quasi-experimental and mostly from accounting-fraud settings [V1-abs/V2-s].
4. **Automatic enrolment beats incentives for asset-building, but the assets created are small and the money can go unclaimed.** SEED OK RCT: 100% of treatment children vs 5% of controls hold 529 assets at about age 14, mean $4,373, most of it the seeded $1,000 plus returns [V1/V2-s]. UK Child Trust Fund: 758,000 of 3.04m matured accounts (25%) still unclaimed at April 2025, mean value £1,980 [V1].
5. **Advance market commitments work as demand signals but delivery risk is large.** Frontier: $763m contracted for 2.01m tonnes; 98,271 tonnes (4.9%) delivered by Dec 2026 [V1]. The pneumococcal AMC is credited with 3 vaccines and about 700,000 lives saved [V1-abs], but that number is the designers' own estimate.
6. **Public digital rails produce measured gains mainly through competition and information, not through the payment itself.** Pix reached 67% of Brazilian adults within about a year [V1]; UPI expanded formal credit to new-to-credit borrowers via fintechs with no rise in default [V1-abs]. But mandated interoperability raised deposit concentration in Peru by about 2% [V1-abs]: the same design can entrench an incumbent.
7. **Participatory and community-ownership models show positive associations, not clean causal effects.** Brazilian participatory budgeting is associated with lower infant mortality in two studies [V1-abs], but a third study with DiD/PSM found the spending shift without any welfare gain [V1]. Preston's community wealth building is associated with +4% employment and +11% median wages [V1], n=1 city.
8. **Collective capital funds are politically fragile when they threaten control rights and durable when they pay cash dividends.** Sweden's wage-earner funds reached only 2.6% of stock-exchange value, underperformed, and were abolished in 1991 [V1]. Alaska's dividend has paid out since 1982 with no measured fall in employment [V1-abs].
9. **Prediction markets are accurate where volume is high and the question is public; decision markets (futarchy) have no credible trial evidence yet.** Kalshi's 2024 prices beat every poll-based forecast in the authors' sample [V1-abs]; Polymarket's self-reported 1-month accuracy is 90.5% but 78.6% of its markets resolve "No", so the headline figure is inflated by base rates [V1 + INF]. I found no audited outcome study of a futarchy deployment.
10. **Theory-only or essentially untested:** Harberger/COST taxes at scale, data dividends, impact certificates, quadratic voting for binding public decisions. [INF]

---

## 2. Evidence: how the incentive structure succeeds or fails

### 2.1 Maturity classification

| Mechanism | Tier | Best evidence found | Magnitude | Label |
|---|---|---|---|---|
| Spectrum auctions (FCC incentive auction 2016–17) | Proven at scale | FCC Public Reporting System | Gross proceeds $19,768,437,378; clearing cost paid to broadcasters $10,054,676,822; 84 MHz cleared, 70 MHz licensed; 175 winning stations | V1 |
| Qui tam / False Claims Act | Proven at scale | DOJ FY2025 release | >$6.8bn FY2025 (record); 1,297 qui tam suits filed (prior record 980); >$5.3bn from qui tam; >$85bn since 1986; relator share 15–30% | V1 |
| SEC whistleblower programme | Proven at scale (payouts); deterrence quasi-experimental | SEC FY2024 annual report | $255m to 47 people in FY2024; >$2.2bn to 444 people since 2011; about 24,980 tips, of which >14,000 came from two individuals | V1 |
| Catch shares / ITQs | Proven at scale, with distributional cost | Costello et al. 2008 (Science); Melnychuk et al. 2011 | 11,135 fisheries 1950–2003: catch shares "halt, and even reverse" collapse trend. Later 345-stock meta-analysis: over-exploitation 9% under catch shares vs 13% under fleet-wide quota vs 41% under effort controls; no detectable biomass effect | V1-abs |
| Water markets (southern Murray-Darling) | Proven at scale | Hughes (ABARES) estimate | A$117m/yr average gain from trade and carryover, about 12% of water-right value | V2-s |
| Kidney exchange, medical match, school choice | Proven at scale | Not opened this session | — | M |
| Instant payment rails (Pix, UPI) | Proven at scale | BIS Bulletin 52; NBER w33259; IDB 2025 | Pix: 67% of adults in about a year; triple-DiD: 1 SD higher mobile penetration → +1.2% wages in cash-intensive sectors, college premium −1pp | V1 / V1-abs |
| Biometric payment infrastructure (India Smartcards) | Proven (large RCT) | Muralidharan, Niehaus, Sukhtankar 2016 AER | Randomised over 157 subdistricts, 19m people: faster, more predictable, less corrupt payments; time savings alone covered cost | V1-abs |
| Congestion pricing (New York, 2025) | Proven at scale (operator data) | MTA/Governor first-year figures | 27m fewer vehicles (−11%); about $550m net revenue | V2-s |
| Automatic child accounts (SEED OK; UK CTF; CT Baby Bonds) | Proven for account/asset holding; long-run outcomes unknown | WashU CSD; HMRC 2025; CT Treasurer | See 2.4 | V1 |
| Prize-linked savings | Promising; one large field RCT | Gertler et al., NBER w31529 | 110 Mexican branches: +40% accounts opened, +21% deposits during lottery months; 96% of new accounts previously unbanked; branch profit PV +6% | V1-abs |
| Advance market commitments beyond vaccines | Promising pilot | Frontier dashboard | $763m contracted, 2,006,198 t contracted, 98,271 t delivered | V1 |
| Participatory budgeting | Promising, contested | Gonçalves 2014; Touchton & Wampler 2014; Hamilton 2014 | Associations with health/sanitation spending and lower infant mortality; one null on welfare | V1-abs / V1 |
| Community wealth building (Preston) | Promising, n=1 | Rose et al. 2023; JECH individual-level DiD | Employment +4% (95% CI 2.4–5.7); antidepressant prescribing −1.3 ADQ/person; depression −2.4 per 1,000 | V1 |
| Cooperative networks (Cleveland Evergreen) | Small | Press/own website | About 110–250 workers after about 15 years | V2-s |
| Social wealth funds | Mixed: Alaska durable, Sweden failed | Jones & Marinescu 2022; Westerberg 2022 | See 2.6 | V1-abs / V1 |
| Prediction markets (forecasting) | Proven for high-volume public questions | arXiv 2610.28277; Polymarket page | See 2.7 | V1-abs / V1 |
| Quadratic funding | Pilot with documented gaming | Gitcoin FDD reports | See 2.2 | V1 |
| Retroactive public goods funding | Pilot, impact unproven | Optimism reports | See 2.3 | V1 |
| Quadratic voting | Pilot, advisory only | RadicalxChange Colorado page | Non-binding caucus polls; 2021: >80 bills, $50m budget | V1 (advocate source) |
| Futarchy | Pilot, no outcome evidence | — | — | V2-s |
| Harberger / COST | Theory + weak historical analogue | Lam & Tsui 1998 | Taiwan declared values about 50% of market | V1 |
| Data dividends, impact certificates | Theory only | Not researched in depth | — | M |

### 2.2 Quadratic funding: the subsidy formula creates its own attack surface

Mechanism: matching grows with the number of distinct contributors, so each fake identity is worth money.

- Gitcoin Round 11 (Sept 2021), BlockScience report: "The best estimate for Sybil Incidence on Gitcoin is 6.4%, and is contained between 3.6% to 9.3% with 95% CI"; "Fraud Tax is computed as 0.61%"; detection "effective at catching about 83% of the Sybil Users (between 100% to 57% under 95% CI)". Matching pool $950k. [V1] https://hackmd.io/@bsci-gitcoin/r11-report
- Gitcoin Round 12: 8,100 of 28,987 contributors (27.9%) flagged. [V2-s]
- Gitcoin Round 14 (June 2022), governance brief: "Sybil attacks are way up! Contributors - 16,073 / 44886 contributors; Contributions - 167,988 / 623,400 contributions; Fraud Tax Mitigated - $879k (25.4%). A large portion is 'airdrop farming'". [V1] https://gov.gitcoin.co/t/gr14-governance-brief/11050
- So flagged-sybil share of contributors rose from about 6% to about 36% in three rounds (nine months), and the share of matching at risk from 0.6% to 25%. [INF from V1 figures; note the R11 number is an estimated incidence and the R14 number is a flag count, so they are not strictly like-for-like.]
- The driver was external: expectation of token airdrops to past donors made a donation a lottery ticket. [V1 for "airdrop farming" attribution by Gitcoin; INF for the general lesson.]
- Defence became centralised human-plus-ML review ("Humans evaluate random samples of accounts"), i.e. the mechanism is not self-enforcing. [V1]
- Gitcoin's own later claim of "~60% reduction in suspicious activity in GG23" with Passport is unsourced and self-reported. [V1 that the claim is made; not independently verified]

### 2.3 Retroactive public goods funding (Optimism)

Mechanism: pay for demonstrated impact after the fact, so funders do not need to predict.

- RetroPGF 3 (30m OP): recipients rose from 195 to 501; "1,035 reported applications reviewed and 967 applicants excluded"; "The difference in rewards between a top 1% recipient vs a median recipient was about 6X (300K vs 45K)"; Optimism's own verdict: "The results of RetroPGF 3 do not reflect outsized impact well". Badgeholders reported lobbying ("more than 15 DMs from applicants" in a small poll) and a "popularity contest" dynamic. [V1] https://www.optimism.io/blog/retropgf-3-learnings-reflections
- Impact evidence: the Season 7 onchain-builders review is pre/post only. "two projects – Uniswap and Morpho – contributed more than $1 billion in TVL inflows... Removing them from the analysis, then Retro Funded projects' TVL declined overall by $235 million." [V1] https://gov.optimism.io/t/season-7-retro-funding-early-evidence-on-onchain-builders-impact/10163
- Optimism says a synthetic-control study exists but the blog post gives no effect size. [V1 that no number is given] https://optimism.io/blog/lessons-in-causality-measuring-impact-in-the-superchain-ecosystem
- Closest credible analogue: a generalised synthetic control study of Germany's Sovereign Tech Fund finds funding raises commits and pull requests but has "no significant effect on the number of releases, contributors or closed issues". [V1-abs] arXiv:2607.05413
- Reading: retroactive funding has solved neither measurement (flat distribution means voters could not discriminate) nor additionality (no counterfactual evidence). [INF]

### 2.4 Asset-building at birth

| Programme | Design | Result | Label |
|---|---|---|---|
| SEED OK (Oklahoma, RCT, births 2007; about 2,700 mothers; 1,358 treatment / 1,346 control) | Automatic state-owned 529 account, $1,000 deposit, time-limited match | At about age 14 (end 2021): treatment children hold "almost three and a half times more assets"; mean total 529 assets $4,373; the $1,000 seed had grown to about $2,300. Control: 5% have any 529 assets vs 100% treatment. Asset holding +98pp among disadvantaged groups | V1 (WashU CSD release, https://csd.wustl.edu/?p=24709) for $4,373, 3.5x, $2,300, 98pp; V2-s for 5% and sample sizes |
| UK Child Trust Fund (births Sept 2002–Jan 2011) | Universal voucher, about £250 (£500 low-income), locked to 18 | 3,043,000 accounts matured Sept 2020–Apr 2025; 2,285,000 claimed or moved to ISA; 758,000 matured and unclaimed; mean value of unclaimed matured account £1,980, of claimed £3,203 | V1 (HMRC Annual Savings Statistics Sept 2025) |
| UK CTF effect on saving | Six waves of Wealth and Assets Survey | "small effect on savings, with children from better-off families benefiting the most... little evidence of a meaningful effect on savings habits" | V1-abs (Social Policy & Administration 2023, doi 10.1111/spol.12941) |
| Connecticut Baby Bonds (from 1 July 2023) | $3,200 invested automatically for each Medicaid-covered birth | >33,000 children enrolled; assets $398m → $485m by July 2025; no outcome data possible before about 2041 | V1 (CT Treasurer release 9 Jul 2025) |

- Implied unclaimed CTF money: 758,000 × £1,980 ≈ £1.5bn. [INF from V1]
- Unclaimed accounts are worth less on average (£1,980 vs £3,203), consistent with unclaimed accounts being those with no family top-ups, i.e. poorer families. [INF]
- In SEED OK most of the treatment-control asset gap is the state's own deposit and its returns ($2,300 of $4,373), not induced household saving. [INF from V1 figures; the split of the remaining $2,073 between match, other state deposits and parental saving was not verified.]
- The SEED OK 2021 report abstract says "very large positive impacts on financial outcomes and some positive impacts on nonfinancial outcomes". [V1-abs] The earlier claims of effects on maternal depression and child socio-emotional development are [M].

### 2.5 Bounties and whistleblower rewards

- Detection: in large US corporate frauds 1996–2004, "Only 6% of the frauds are revealed by the SEC and 14% by the auditors. More important monitors are media (14%), industry regulators (16%), and employees (19%)"; "monetary incentives for detection in frauds against the government influence detection without increasing frivolous suits". [V1-abs] Dyck, Morse, Zingales, NBER w12882. (The published JF 2010 version reports slightly different shares. [M])
- Scale of undetected fraud: "in normal times only one-third of corporate frauds are detected"; about 10% of large public firms commit securities fraud each year (95% CI 7–14%); cost 1.6% of equity value a year. Identification: Arthur Andersen's collapse as a detection shock. [V1-abs] Dyck, Morse, Zingales 2023, Review of Accounting Studies.
- Enforcement outcomes: whistleblower involvement is associated with higher penalties and longer prison sentences. Correlational. [V1-abs] Call, Martin, Sharp, Wilde 2017.
- Deterrence: "significant reductions in the likelihood of financial reporting fraud by US firms following the introduction of this program". Before/after with controls; one national policy date, so confounding with other Dodd-Frank provisions cannot be ruled out. [V1-abs] Contemporary Accounting Research 2023, doi 10.1111/1911-3846.12884. Berger and Lee: fraud probability falls 11.5% after exposure to state False Claims Acts; Dodd-Frank effect 12–22%. [V2-s]
- Noise cost: SEC FY2024, "approximately 24,980 whistleblower TCRs... over 14,000 of the FY 2024 tips were attributable to two individuals". Top categories: manipulation 37%, offering fraud 21%. [V1]
- Payout ratio: SEC $2.2bn in awards over 13 years to 444 people. Awards are 10–30% of sanctions over $1m [M for the 10–30% range], so the implied sanctions tied to awards are of the order of $7–22bn. [INF]
- The FY2025 FCA record includes judgments under appeal (e.g. a $1.6bn verdict against Janssen), so collected cash is lower than the headline. [V1 via Taxpayers Against Fraud summary, https://www.taf.org/fiscal-year-2025-numbers-at-a-glance/]

### 2.6 Collective capital: wage-earner funds vs dividends

- Sweden (1984–1991): "By the end of 1991, the funds' net worth was SEK 20.1 billion... With 2.6 percent of the stock exchange's total value, this made them the eighth largest owner." A government audit found they "performed 5 percent below the most comparable index", another 1.5% below. No fund could hold more than 8% (later 6%) of votes in a listed firm. Opposition rose from 38% to 57% between Sept 1981 and Aug 1982. [V1] Westerberg, Enterprise & Society 2022, doi 10.1017/eso.2022.23
- The enacted version was a heavily diluted form of Meidner's 1975 plan, which would have given funds majority ownership over time. [V2-s]
- Alaska Permanent Fund Dividend: synthetic control on CPS data, "no effect on employment and increased part-time work by 1.8 percentage points (17 percent)". [V1-abs] Jones & Marinescu, AEJ: Economic Policy 2022. A second study finds a $1,000 increase leads to a 0.8% annual labour-market contraction, with offsetting demand effects. [V1-abs] Journal of Policy Analysis and Management 2022, doi 10.1002/pam.22455. A replication report exists (I4R DP080) but I could not open it.
- Contrast: the Swedish design changed who controls firms and paid nothing visible to households; the Alaskan design changes no control rights and pays every resident a cheque. [INF]

### 2.7 Prediction markets and futarchy

- Kalshi 2024: "Kalshi's prices were more accurate than every poll-based forecast in the national race, the seven battleground states, and nineteen Senate races"; traders "86% male and half were under 30"; volume came from areas voting 28% Republican but 60% of volume went to Republican positions; partisanship of positions "is zero among active traders". [V1-abs] arXiv:2610.28277
- Polymarket 2024 beat polls, especially in swing states. [V1-abs] arXiv:2507.08921 (descriptive, one election)
- Counter-evidence: Clinton and Huang (Vanderbilt) report that across about 2,500 political markets, the share predicting better than chance was 93% on PredictIt, 78% on Kalshi and 67% on Polymarket. Disputed by Kalshi; authors say the paper is about cross-market inefficiency. [V2-s]
- Polymarket self-report: 90.5% accuracy 1 month out, 94.8% at 1 week, Brier 0.0615; but "Yes - 21.4%, No - 78.6%" resolution split. [V1] https://polymarket.com/accuracy. A trivial "always No" rule would score about 79% on that definition, so the informative lift is roughly 12pp at one month. [INF]
- One election is one correlated draw; calling 2024 right is weak evidence of general superiority. [INF]
- Futarchy: commentary describes thin liquidity and token-price noise in MetaDAO-style conditional markets; I found no audited outcome data. [V2-s]

### 2.8 Digital public infrastructure

- Pix: 67% of adults signed up "in little over a year"; BIS credits "mandatory participation of large banks to kick-start network effects" and the central bank's "dual role as infrastructure provider and rule setter". [V1] BIS Bulletin 52
- Pix labour-market effect: triple-DiD on universe of formal employees; +1.2% wages in cash-intensive sectors per 1 SD mobile penetration; gains concentrated among less-educated workers. Weakness: mobile penetration correlates with other pandemic-era shocks. [V1-abs] IDB 2025, doi 10.18235/0013843
- Pix deposit competition: small-bank deposits rise relative to large banks. [V2-s] Sarkisyan (paper not opened)
- UPI: universe of consumer loans; fintechs extended credit to new-to-credit borrowers; "no evidence that this expansion increased default rates". Staggered-adoption DiD. [V1-abs] NBER w33259
- Smartcards RCT (Andhra Pradesh): leakage fell, payments faster, access not harmed. [V1-abs]
- Negative case: Peru's 2023 interoperability mandate "increased deposit market concentration by approximately 2%"; incumbents tied to the dominant wallet gained nearly 10% deposit share and cut deposit rates. [V1-abs] IDB 2025, doi 10.18235/0013871

### 2.9 Advance market commitments

- Frontier (launched 2022): "$1.8B of permanent carbon removal by 2040". Dashboard Dec 2026: tons delivered 98,271; dollars contracted $763M; tons contracted 2,006,198. [V1] https://frontierclimate.com/progress
- Implied average contracted price about $380/t; delivered share 4.9% of contracted tonnes; contracted dollars 42% of the pledge. [INF]
- Frontier itself warns "it's likely that some deliveries will be delayed or may not materialize at all". [V1]
- Pneumococcal AMC: $1.5bn pledged; three vaccines; >150m children immunised; "an estimated 700,000 lives" saved. [V1-abs] Kremer, Levin, Snyder 2020. Critique that the vaccines were already late-stage, so the AMC mainly bought capacity and price, not R&D [M].

### 2.10 Self-assessed (Harberger) taxation

- Taiwan's land tax used declared values with a government purchase option ("If self-declared value was 20% lower than the publicly declared value, govt. can purchase the land"). Outcome: "Taiwanese assessment practice was never able to reflect the real market values of land... The publicly declared land values are approximately 50 percent of market values." [V1] Lam & Tsui, Lincoln Institute WP 1998
- Caveat: by then the system had moved to officially declared values, so the 50% gap is evidence of administrative under-assessment, not a clean test of owner self-assessment with forced sale. [INF]
- I found no jurisdiction operating a true COST on real property. Crypto/art deployments are tiny. [INF/M]

---

## 3. Disconfirming evidence and competing explanations

| Claim often made | Disconfirming or qualifying evidence | Label |
|---|---|---|
| Participatory budgeting lowers infant mortality | Hamilton (UCSD 2014), DiD + propensity matching on Brazilian municipalities 1989–2008: spending shifts to health and sanitation but "there is not a corresponding increase in sanitation services, nor is there an increase in welfare, including but not limited to infant mortality". Touchton-Wampler's effect is stronger under Workers' Party mayors, which points to selection on political commitment | V1; V1-abs |
| Catch shares rebuild stocks | 345-stock meta-analysis: "no evidence for a response in the biomass of exploited populations"; "Regional effects were stronger than any other explanatory variable". Benefit is mostly from the hard quota cap, not from tradability (41% over-exploited under effort controls vs 13% under fleet quotas vs 9% under catch shares) | V1-abs |
| Catch shares are distribution-neutral | Iceland: 10 largest firms held 58% of quota in 2013 vs 24% in 1992. New Zealand: 12 largest held 86% by 2000 | V2-s |
| Child accounts build a savings habit | UK CTF: "little evidence of a meaningful effect on savings habits"; better-off gained most | V1-abs |
| Interoperable payment rails increase competition | Peru: concentration rose | V1-abs |
| Prediction markets beat polls | One election; Clinton-Huang find wide cross-platform disagreement; Polymarket accuracy metric inflated by 79% "No" base rate | V2-s; V1 + INF |
| Whistleblower bounties deter fraud | All deterrence estimates are before/after or staggered state-law designs; SEC tip flow is very noisy (two people filed 56% of FY2024 tips) | V1 |
| Preston model raised employment | An earlier local-authority-level analysis by the same team found +4.7% "which did not reach statistical significance"; the significant +4% comes from individual-level data with entropy balancing. One treated unit; coincides with university expansion and City Deal investment | V1 for the two estimates; M for confounders |
| RetroPGF rewards impact | Flat reward distribution; excluding two projects, funded projects' TVL fell $235m | V1 |
| Alaska dividend has no labour cost | Second study finds −0.8% per $1,000; part-time work rose 17% | V1-abs |

Competing explanation that recurs: **selection into adoption.** Cities that adopt participatory budgeting, councils that adopt community wealth building, and firms that convert to co-operatives are chosen by committed political or managerial actors. None of these has randomised or lottery-based evidence. [INF]

---

## 4. Institutional designs tried: what worked, what failed, why

**Worked and lasted**

- *FCC incentive auction.* A two-sided auction bought spectrum from 175 TV stations for $10.05bn and resold it for $19.77bn. [V1] It worked because the regulator held the legal power to repack remaining stations and define the product. [INF/M]
- *False Claims Act qui tam.* Durable since 1986 across administrations. Works because the relator is paid only from money actually recovered (no fiscal cost if the claim fails) and DOJ can intervene or dismiss. [V1 for structure; INF for reason] Unintended effect: 83% of FY2025 recoveries are health care [V1], so enforcement follows where government is the payer, not where harm is greatest. [INF]
- *Pix.* Mandated participation by large banks solved the chicken-and-egg problem. [V1]
- *Alaska dividend.* Universal, simple, visible. [V1-abs for effects]
- *SEED OK / CT Baby Bonds.* Automatic opening removes take-up failure: 100% vs 5%. [V1/V2-s]

**Failed or stalled**

- *Swedish wage-earner funds.* Capped at 8% of votes per firm, financed by a profit tax, no individual claim for workers. Mobilised owners intensely and supporters weakly; underperformed the index; abolished on change of government. [V1]
- *UK Child Trust Fund.* Closed to new births in 2011. A quarter of matured accounts are unclaimed. Failure point: accounts were opened by default but the state did not keep a live link to the child at 18. [V1 for numbers; INF for cause]
- *Gitcoin quadratic funding.* Needed ever heavier identity screening; sybil share rose when an outside reward (airdrops) attached to donating. [V1]
- *RetroPGF 3.* Open application plus unpaid generalist voters produced spam and a flat distribution; later rounds narrowed scope and moved to metrics. [V1 for round 3; V2-s for later rounds]
- *Taiwan self-declared land values.* Buy-out threat rarely used; declared values drifted to half of market. [V1]
- *Colorado quadratic voting.* Used only for non-binding caucus prioritisation; "the results of the interagency polls were not ultimately adopted by the Governor's office" in some cases. [V1, source is the advocacy organisation]
- *Cleveland Evergreen.* About 110–250 workers after roughly 15 years of philanthropic support. [V2-s] Scale is the failure, not survival.

**Common constraints** [INF]

1. Identity: every mechanism that pays per head needs one-person-one-account.
2. Measurement: paying for outcomes requires an outcome a third party can audit.
3. Concentrated losers: designs that remove control rights from incumbents (Meidner, Harberger) provoke organised opposition; designs that pay incumbents to leave (incentive auction, grandfathered quota) pass.
4. Grandfathering buys political durability at a distributional price (quota concentration).

---

## 5. Design implications and candidate improvements

1. **Extend recovery-contingent bounties to tax evasion, procurement fraud, environmental and antitrust violations.** Tradeoff: tip noise and a claims industry. Mitigation: pay only on recovered money, allow agency dismissal, penalise bad-faith filers. Would change my mind: a credible study showing state FCA adoption did not reduce fraud once pre-trends are handled, or evidence that defence costs to innocent firms exceed recoveries. [NORM/INF]
2. **Make child accounts automatic at both ends.** Auto-open at birth and auto-pay to a verified bank account or tax record at maturity. The CTF shows that auto-opening alone leaves about £1.5bn stranded. Tradeoff: needs a persistent identity link, with privacy cost. Would change my mind: evidence that unclaimed balances are mostly claimed within a few more years without intervention. [INF]
3. **Do not expect seeded accounts to change saving behaviour; size the endowment to be the policy.** SEED OK and CTF both show the state deposit is most of the asset. A $1,000 seed gives about $2,300 at 14. Tradeoff: meaningful endowments (CT's $3,200, or more) cost real money up front. Would change my mind: SEED OK age-18+ data showing higher college enrolment or completion. [INF]
4. **Use quadratic or matching formulas only inside a closed, verified membership** (employees, residents, registered voters), never on open pseudonymous populations. Tradeoff: loses the open-internet reach. Would change my mind: a round at Gitcoin scale with independently audited sybil share under about 5% without central review. [INF]
5. **Pair retroactive funding with pre-registered metrics and a counterfactual.** Fund by a rule announced in advance, randomise at the margin among near-threshold applicants, and publish the comparison. Optimism's own airdrop RDD (4.2pp higher 30-day retention [V1]) shows this is feasible. Tradeoff: metric gaming. [INF]
6. **For collective capital, pay visible individual dividends and avoid control stakes.** Alaska vs Sweden. Tradeoff: gives up the governance aim entirely. Would change my mind: a durable case of a fund holding control stakes that survived a hostile government. [INF/NORM]
7. **Public rails should mandate incumbent participation and open access, then monitor concentration.** Pix shows the upside, Peru the downside. Add a rule that the dominant wallet cannot be privileged by default settings. [INF]
8. **AMCs should pay on verified delivery and publish delivery ratios.** Frontier does both; the 4.9% delivered share is the number to watch. Would change my mind: delivered share still under about 20% by 2030. [INF]
9. **Prefer quantity caps with tradable rights where the cap can be enforced; treat tradability as an efficiency add-on, not the conservation instrument.** Reserve or auction part of the quota to limit concentration. [INF from Melnychuk]
10. **Use prediction markets as an input for forecasts on public, high-volume questions; do not bind decisions to them yet.** [INF]

Candidate novel combination [SPEC]: a "verified-recovery bounty" for unclaimed public entitlements — pay intermediaries (schools, credit unions) a fixed fee per CTF-type account successfully reunited with its owner, funded from dormant balances. It applies the qui tam logic to take-up rather than fraud.

---

## 6. Open questions and what could not be verified

- **Not opened (blocked):** Gonçalves 2014 full text (effect size on infant mortality not verified); Touchton & Wampler full text; Costello 2008 full text; Sarkisyan Pix paper; Jones & Marinescu full text and its I4R replication; SEED OK 2021 full report and fact sheet; FCC closing public notice (Treasury share); ACCC Murray-Darling final report; Berger & Lee; Clinton & Huang.
- **Not researched to a citable standard (dropped for time, low marginal value):** kidney exchange volumes, medical match and school choice evidence (well-established, [M]); liability insurance mandates; tradable development rights; airport slot auctions; platform co-operatives; data dividends; impact certificates. No real-world outcome evidence surfaced for the last three in the searches run.
- **Sub-directions abandoned:** MetaDAO futarchy outcome data (docs site rate-limited; only commentary found); Taiwan quadratic voting (Presidential Hackathon) — no outcome evaluation found.
- **Genuinely open:**
  1. Does any child-account programme change adult outcomes (education, home ownership, wealth at 30)? SEED OK children turned 18 in 2025; results pending.
  2. What is the true additionality of the FCA — how much fraud is deterred versus merely recovered?
  3. Will Frontier's contracted tonnes deliver, and did the AMC lower cost per tonne?
  4. Does any identity system make quadratic funding robust without central review?
  5. Does Preston replicate in other councils that adopted community wealth building (e.g. Scottish councils, North Ayrshire)?
  6. Long-run effects of Pix/UPI on bank market power once the central-bank operator's pricing changes.

---

## 7. Source list

| # | Citation | URL | Opened? | Supports |
|---|---|---|---|---|
| 1 | FCC Public Reporting System, Auction 1000 dashboard | https://auctiondata.fcc.gov/public/projects/1000 | Yes | Incentive auction proceeds and clearing cost |
| 2 | US DOJ, "False Claims Act Settlements and Judgments Exceed $6.8B in Fiscal Year 2025" (Jan 2026) | https://www.justice.gov/opa/pr/false-claims-act-settlements-and-judgments-exceed-68b-fiscal-year-2025 | Yes | FCA recoveries, qui tam counts, relator share |
| 3 | Taxpayers Against Fraud, FY2025 numbers at a glance | https://www.taf.org/fiscal-year-2025-numbers-at-a-glance/ | Yes | $5.3bn qui tam; 83% health care; judgments on appeal |
| 4 | SEC Office of the Whistleblower, FY2024 Annual Report | https://www.sec.gov/files/fy24-annual-whistleblower-report.pdf | Yes (PDF) | Awards, tips, two-individual concentration |
| 5 | Dyck, Morse, Zingales, "Who Blows the Whistle on Corporate Fraud?" NBER w12882 | https://www.nber.org/papers/w12882 | Abstract | Detection shares; incentives without frivolous suits |
| 6 | Dyck, Morse, Zingales (2023), "How pervasive is corporate fraud?" Rev. Account. Stud. | https://doi.org/10.1007/s11142-022-09738-5 | Abstract (OpenAlex) | One-third detected; 10% of firms |
| 7 | Call, Martin, Sharp, Wilde (2017), J. Account. Res. | https://doi.org/10.1111/1475-679x.12177 | Abstract | Whistleblowers and penalties |
| 8 | "The deterrent effect of the SEC Whistleblower Program..." (2023), Contemp. Account. Res. | https://doi.org/10.1111/1911-3846.12884 | Abstract | Deterrence |
| 9 | BlockScience, Gitcoin Grants Round 11 report | https://hackmd.io/@bsci-gitcoin/r11-report | Yes | Sybil incidence 6.4%, fraud tax 0.61% |
| 10 | Gitcoin FDD, GR14 Governance Brief (1 Jul 2022) | https://gov.gitcoin.co/t/gr14-governance-brief/11050 | Yes | 16,073/44,886 sybil; 25.4% fraud tax |
| 11 | Gitcoin, "Sybil Resistance in Quadratic Funding: 2024 Approaches" | https://gitcoin.co/research/quadratic-funding-sybil-resistance | Yes | Passport claims (self-reported) |
| 12 | Optimism, "RetroPGF 3: Learnings and Reflections" | https://www.optimism.io/blog/retropgf-3-learnings-reflections | Yes | 501 recipients, 967 excluded, 6x spread |
| 13 | Optimism governance forum, Season 7 onchain builders impact | https://gov.optimism.io/t/season-7-retro-funding-early-evidence-on-onchain-builders-impact/10163 | Yes | TVL −$235m excluding two projects |
| 14 | Optimism, "Lessons in Causality" | https://optimism.io/blog/lessons-in-causality-measuring-impact-in-the-superchain-ecosystem | Yes | Airdrop RDD 4.2pp; no RetroPGF effect size |
| 15 | arXiv:2607.05413, Sovereign Tech Fund synthetic control | https://arxiv.org/abs/2607.05413 | Abstract | Funding raises activity, not contributors |
| 16 | WashU Center for Social Development, SEED OK release | https://csd.wustl.edu/?p=24709 | Yes | $4,373; 3.5x; $2,300; 98pp |
| 17 | Clancy et al. (2021), SEED OK update report | https://doi.org/10.7936/e8mf-p262 | Abstract | "very large" financial impacts |
| 18 | HMRC, Annual Savings Statistics commentary, Sept 2025 | https://www.gov.uk/government/statistics/annual-savings-statistics-2025/commentary-for-annual-savings-statistics-september-2025 | Yes | CTF matured, unclaimed, values |
| 19 | "Whatever happened to the Child Trust Fund?" (2023), Soc. Policy Adm. | https://doi.org/10.1111/spol.12941 | Abstract | Small savings effect, regressive |
| 20 | Connecticut Treasurer, "CT Baby Bonds Turns Two" (9 Jul 2025) | https://portal.ct.gov/ott/newsroom/news/news-releases/ct-baby-bonds-turns-two-over-33000-children-now-eligible | Yes | 33,000 enrolled; $485m |
| 21 | Frontier progress dashboard (Dec 2026) | https://frontierclimate.com/progress | Yes | Contracted and delivered tonnes |
| 22 | Kremer, Levin, Snyder (2020), AEA P&P | https://doi.org/10.1257/pandp.20201017 | Abstract | Pneumococcal AMC |
| 23 | Gonçalves (2014), World Development 53:94–110 | https://ideas.repec.org/a/eee/wdevel/v53y2014icp94-110.html | Abstract | PB and infant mortality |
| 24 | Touchton & Wampler (2014), Comp. Polit. Stud. | https://doi.org/10.1177/0010414013512601 | Abstract | PB associations; PT mayors |
| 25 | Hamilton (2014), UCSD dissertation | https://escholarship.org/uc/item/3170m5bf | Yes (PDF) | Null welfare effect of PB |
| 26 | Rose et al. (2023), Lancet Public Health | https://doi.org/10.1016/s2468-2667(23)00059-2 | Abstract | Preston mental health |
| 27 | Preston employment DiD (J. Epidemiol. Community Health) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12418530 | Yes | +4% employment; earlier non-significant 4.7% |
| 28 | NIHR ARC NWC case study, Preston | https://arc-nwc.nihr.ac.uk/wp-content/uploads/2026/03/Evaluation-of-Community-Wealth-Building-in-Preston-1.pdf | Yes | +11% wages, +9% life satisfaction |
| 29 | Westerberg (2022), Enterprise & Society | https://doi.org/10.1017/eso.2022.23 | Yes (PDF) | Wage-earner funds: 2.6%, underperformance |
| 30 | Jones & Marinescu (2022), AEJ: Economic Policy | https://doi.org/10.1257/pol.20190299 | Abstract | Alaska PFD employment |
| 31 | "Universal Cash Transfers and Labor Market Outcomes" (2022), JPAM | https://doi.org/10.1002/pam.22455 | Abstract | −0.8% per $1,000 |
| 32 | Costello, Gaines, Lynham (2008), Science | https://doi.org/10.1126/science.1159478 | Abstract | Catch shares and collapse |
| 33 | Melnychuk et al. (2011), Fish and Fisheries | https://doi.org/10.1111/j.1467-2979.2011.00429.x | Abstract | 9/13/41% over-exploitation; no biomass effect |
| 34 | BIS Bulletin 52 (2022), Pix | https://www.bis.org/publ/bisbull52.htm | Yes | 67% adoption; design features |
| 35 | IDB (2025), Pix and wage inequality | https://doi.org/10.18235/0013843 | Abstract | +1.2% wages |
| 36 | IDB (2025), Peru interoperability | https://doi.org/10.18235/0013871 | Abstract | Concentration +2% |
| 37 | Alok, Ghosh, Kulkarni, Puri, NBER w33259 | https://www.nber.org/papers/w33259 | Abstract | UPI and credit |
| 38 | Muralidharan, Niehaus, Sukhtankar (2016), AER | https://doi.org/10.1257/aer.20141346 | Abstract | Smartcards RCT |
| 39 | Gertler et al., "Using Lotteries to Attract Deposits", NBER w31529 | https://doi.org/10.3386/w31529 | Abstract | PLS field RCT |
| 40 | arXiv:2610.28277, political prediction markets | https://arxiv.org/abs/2610.28277 | Abstract | Kalshi 2024 accuracy |
| 41 | arXiv:2507.08921, betting markets vs polling | https://arxiv.org/abs/2507.08921 | Abstract | Polymarket 2024 |
| 42 | Polymarket accuracy page | https://polymarket.com/accuracy | Yes | Self-reported accuracy; 78.6% No |
| 43 | RadicalxChange, Quadratic Voting in Colorado | https://www.radicalxchange.org/wiki/colorado-qv/ | Yes | QV use is advisory |
| 44 | Lam & Tsui (1998), Lincoln Institute WP | https://www.lincolninst.edu/app/uploads/2024/04/144_lamtsui98.pdf | Yes (PDF) | Taiwan declared values 50% of market |
| 45 | Search-summary-only items: Gitcoin R12 (27.9%); Hughes A$117m; NYC congestion pricing; Berger & Lee; Clinton & Huang; Iceland/NZ quota concentration; Evergreen headcount; SEED OK 5% control | various | No | Flagged V2-s in text |
