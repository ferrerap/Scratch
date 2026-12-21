# Dossier 10 — Finance: private gains, socialized losses, and household finance

Strand of: "How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?"

Labels: [V1] verified in a primary source opened this session; [V2] verified only in a secondary source opened this session; [M] memory, not checked; [INF] inference; [SPEC] speculation; [NORM] normative.
Caveat on "V1 (abstract)": NBER, SSRN, OUP and Wiley blocked direct download. For those papers I read the authors' abstract via OpenAlex/Crossref metadata (the abstract text, not the body). Numbers that appear only in a paper's body are therefore NOT verified unless I say I had the full text. Full texts read: Philippon (2015), Aquilina-Budish-O'Neill (FCA OP 50), GAO-14-621, Fed SVB review, FSB TBTF evaluation, Colonnello-Koetter-Wagner (IWH DP), Colliard-Hoffmann (ECB WP), Productivity Commission overview, DWP 2019 evaluation, PRA SM&CR evaluation.
Companion data: `/home/user/Scratch/research/data/10_finance_risk_socialization_evidence.csv` (42 rows).

---

## 1. Bottom line

1. Finance's misalignment has two distinct roots that need different tools: (a) leverage plus a public backstop, which lets shareholders and managers keep upside while tail losses fall on taxpayers, the insurance fund and the macroeconomy; (b) opacity and behavioural frictions on the retail side, which let intermediaries be paid for things that do not create value for clients. [INF]
2. The unit cost of US financial intermediation has been about 1.5–2% of intermediated assets for 130 years despite the IT revolution [V1, Philippon 2015: "this unit cost is around 1.5% to 2% and relatively stable over time"; "about as high today as it was at the turn of the 20th century"]. Efficiency gains have not been passed through; this is the single best aggregate indicator that competition in finance does not work the way it does in retail or telecoms. [INF]
3. The too-big-to-fail funding subsidy was large in the crisis and has shrunk, but it is poorly measured and not gone. GAO's 42 models for 2008 give a 17–630 bp advantage for a $1tn vs $10bn bank; for 2013, 30 of 42 models show large banks paying *more* [V1]. The FSB's 2021 evaluation nevertheless concludes advantages "remain at least as high as they were before the 2007-08 crisis" [V1]. The honest reading: the subsidy is state-contingent (it is an option that is in the money in stress), so calm-period estimates understate it. [INF]
4. Pay-structure rules that target the *form* of pay have the weakest evidence. The EU bonus cap raised fixed pay and shows no reduction, possibly an increase, in bank risk [V1, Colonnello-Koetter-Wagner]; the UK abolished it in October 2023 [V2]. And equity alignment itself is not protective: banks with CEOs better aligned with shareholders did *worse* in 2007–08 [V1, Fahlenbrach-Stulz], because shareholders of a levered, backstopped bank also want risk. [INF]
5. Higher equity is the most robust lever on the "socialized losses" side, but the *transition design* matters: when regulators set a ratio target, banks hit it by shrinking risk-weighted assets and lending rather than raising equity [V1, Gropp et al. abstract]; across 83 studies the long-run association of capital with loan growth is positive on average (+0.41 pp per 1 pp of capital) with a huge range (−3.89 to +3.82) [V1, BIS FRAME article]. Target currency amounts of equity and restrict payouts; do not target ratios. [INF]
6. On the household side, hard price/fee rules aimed at non-salient charges have the best-identified welfare gains: the CARD Act cut borrowing costs by 1.6% of balances, $11.9bn a year, with no detectable offset in rates or credit volume [V1, Agarwal et al. 2015 abstract]. Its disclosure "nudge" in the same law did essentially nothing to total payments [V1]. Rules beat disclosure here.
7. Defaults are powerful on participation (UK eligible-employee pension participation 56% → 80%, opt-out ~9% [V1, DWP 2019]) but weaker on lifetime wealth than early studies implied (gains attenuate; Choukhmane AER 2025 [V2]). The quality of the default product then becomes the binding issue: Australia's default system left about 10 million unintended duplicate accounts costing A$2.6bn a year [V1, Productivity Commission]; Sweden's 450+-fund choice menu produced worse returns than the state default (3.6% vs 6.4% p.a. 2001–17 [V2]).
8. Intermediation rents are measurable in three places: active equity management (0.67% of US market cap per year, 1980–2006 [V1, French 2008 abstract]); private equity carry (about $230bn on 2006–15 vintages for returns roughly matching public indexes [V1, Phalippou abstract], though contested by Harris-Jenkinson-Kaplan [V1 abstract]); and speed races in equity markets (0.42 bp "latency arbitrage tax", ~$5bn a year globally, 17% of the cost of liquidity [V1, Aquilina-Budish-O'Neill]). The first is large and shrinking through indexation; the last is small in absolute terms but is a clean example of a pure market-design fix.
9. Transaction taxes are a poor instrument for realigning finance: Sweden's 1984–91 tax drove trading offshore and raised a small fraction of forecast revenue [V2]; France's 2012 tax cut volume ~10% and did not improve market quality or selectively deter "bad" traders [V1, Colliard-Hoffmann]. Taxes on leverage/wholesale funding and market-design changes target the externality more directly. [INF]
10. Credit booms are the macro channel through which private financial incentives become collective losses: credit growth is "a powerful predictor of financial crises" [V1, Schularick-Taylor abstract]; household-debt-to-GDP increases predict lower growth and higher unemployment [V1, Mian-Sufi-Verner abstract]. Borrower-based macroprudential limits (LTV/DTI) restrain credit [V1, Araujo et al. meta-analysis abstract] at a measurable output cost in emerging markets [V1, Richter-Schularick-Shim abstract].

---

## 2. Evidence: how the incentive structure succeeds or fails

### 2.1 The backstop subsidy (heads I win, tails the public loses)

Mechanism: creditors of systemically important banks expect rescue, so they under-price risk; the bank's funding cost does not rise with its risk-taking; equity holders and managers capture the difference.

| Source | Estimate | Period | Method | Label |
|---|---|---|---|---|
| IMF GFSR Apr 2014 ch. 3 | "up to $70 billion in the United States, and up to $300 billion in the euro area" in 2012 | 2012 | ratings uplift, CDS, contingent claims | [V2] IMF Survey article; chapter PDF itself was blocked (Akamai 403). Lower bounds (~$15bn US, ~$90bn euro area) and Japan/UK ranges (~$25–110bn, ~$20–110bn) are [M] |
| GAO-14-621 | $1tn vs $10bn BHC bond costs: 17–630 bp lower (2008); 30–628 bp lower (2009); 196 bp lower to 63 bp higher (2013), 30 of 42 models positive | 2006–13 | 42 regression specifications per year | [V1] |
| FSB 2021 | Advantage has fallen since 2012 "although this should not be interpreted as a causal relationship"; "remain at least as high as they were before the 2007-08 crisis"; lower where resolution reforms more complete; rose again during COVID | 2000s–2020 | multi-method | [V1] |
| FSB 2021 (literature) | Crisis-peak-to-post-crisis fall in implicit funding subsidy "between 9 and 340 basis points" across studies; ~61 bp for US firms, ~40 bp for EU firms | | survey of studies | [V1] |

Weaknesses: size and systemic status are confounded with diversification and liquidity of bonds; results swing with the size proxy (GAO says so explicitly). The dispersion (9–340 bp) is itself a finding: no one can price the subsidy well enough to tax it precisely. [INF]

### 2.2 SVB 2023: the mechanism reappears below the "systemic" threshold

- About 94% of SVBFG deposits were uninsured at end-2022; over $40bn left on 9 March with $100bn more expected the next day [V1, Fed review].
- "Compensation packages of senior management through 2022 were tied to short-term earnings and equity returns and did not include risk metrics. As such, managers had a financial incentive to focus on short-term profit over sound risk management." [V1, Fed review]. SVB had 31 open supervisory findings at failure [V1].
- System-wide, bank assets were worth $2.2tn less than book; 10% of banks had larger unrecognised losses than SVB, but only 1% had higher uninsured leverage [V1, Jiang et al. abstract]. The run needed both ingredients.
- All uninsured depositors were covered under a systemic-risk exception; FDIC put the cost to the insurance fund at $16.1bn (SVB) and $2.4bn (Signature), recovered through a special assessment on banks [V2].
- Implication: the explicit insurance limit was not credible ex post for a $200bn bank. The de facto perimeter of the safety net is wider than the perimeter of enhanced regulation (the 2018–19 tailoring had lifted SVB out of the strictest tier [M]). [INF]

### 2.3 Banker pay

| Finding | Source | Label |
|---|---|---|
| Top-5 executives at Bear Stearns and Lehman took out about $1.4bn and $1bn in cash bonuses and share sales in 2000–08; "not clawed back when the firms collapsed" | Bebchuk-Cohen-Spamann 2010 | [V1 abstract] |
| Banks with CEOs whose incentives were better aligned with shareholders "performed worse and no evidence that they performed better"; option and cash-bonus share not related to worse performance; CEOs "did not reduce their holdings... suffered extremely large wealth losses" | Fahlenbrach-Stulz 2011 | [V1 abstract] |
| EU bonus cap: "banks' responses to raise fixed compensation sufficed to retain" executives; "fail to find evidence that banks... became less risky. In fact, numerous results indicate an increase of risk, even in its systemic dimension" | Colonnello-Koetter-Wagner 2018 WP (published J. Accounting & Economics 2023) | [V1] |
| Dutch 20% cap: variable hourly wage −23%, fixed +12% | JRFM 2026 paper | [V1 abstract; low-tier journal, treat cautiously] |
| UK removed the cap effective 31 Oct 2023; regulators' reason: fixed pay rising as share of total, reducing ability to cut pay in downturns; deferral and non-cash rules retained | PRA PS9/23 / FCA PS23/15 | [V2] |
| UK SM&CR: ~95% of surveyed firms said it had a positive effect on behaviour; ~70% of supervisors said it helped hold individuals to account; enforcement cases to date mostly concerned pre-regime conduct | PRA evaluation Dec 2020 | [V1] |

The two headline papers are less contradictory than they look: executives lost most of their *remaining* stake (Fahlenbrach-Stulz) but had already banked more than their initial stake (Bebchuk et al.). The combined message is that equity-linked pay without long holding periods and without creditor-side exposure aligns managers with levered shareholders, who themselves gain from tail risk. [INF]

### 2.4 Capital requirements

- Theory: equity is not socially expensive; the private cost is largely the loss of subsidised debt (Admati-DeMarzo-Hellwig-Pfleiderer) [M; SSRN blocked, abstract not retrieved].
- Transition evidence: the 2011 EBA capital exercise shows treated banks "increase their capital ratios by reducing their risk-weighted assets, not by raising their levels of equity, consistent with debt overhang," cutting corporate and retail lending and lowering asset, investment and sales growth of dependent firms [V1 abstract]. Magnitudes I recall (RWA ~16 pp lower; syndicated lending ~27 pp lower) are [M] and could not be verified.
- Steady-state evidence: BIS FRAME meta-analysis of 83 studies/139 estimates — mean +0.41 pp loan growth per 1 pp higher capital ratio, range −3.89 to +3.82; "positive long-term effect on loan growth but a negative effect during the transition"; heterogeneity driven mainly by whether general-equilibrium feedback is modelled [V1, BIS QR March 2019 page, read via fetch tool].
- Long-run crisis evidence: across 17 countries since 1870, "no association between higher capital and lower risk of banking crisis," but better-capitalised systems "recover faster" [V1, Jordà-Richter-Schularick-Taylor abstract]. So capital is loss-absorption and recovery insurance, not a crisis-prevention device; credit growth is the predictor.

### 2.5 The cost of intermediation and where rents sit

| Segment | Magnitude | Source | Label |
|---|---|---|---|
| Whole US system | 1.5–2% of intermediated assets per year, flat since ~1880; finance income share rose from ~2% (1880) to just below 9% of non-defence GDP (2010) | Philippon 2015 | [V1 full text] |
| Active equity management | 0.67% of aggregate market value per year, 1980–2006; capitalised cost "at least 10% of the current market cap" | French 2008 | [V1 abstract] |
| Active mutual funds | Aggregate active portfolio ≈ market; "high costs of active management show up intact as lower returns"; "few funds" have skill sufficient to cover costs | Fama-French 2010 | [V1 abstract] |
| Active funds, recent | 65% of US active large-cap funds underperformed the S&P 500 in 2024; no category with majority outperformance over 15 years | SPIVA year-end 2024 | [V2] |
| Private equity | Net multiples 1.5–1.6 since 2006 ≈ 11% p.a. ≈ public indexes; carry ~$230bn (2006–15 vintages); PE multibillionaires 3 (2005) → 22 (2020) | Phalippou 2020 | [V1 abstract] |
| HFT speed races | 0.42 bp of volume; ~22% of FTSE 100 volume occurs in races; top 6 firms win 82%; UK stakes ~£60m/yr, ~$5bn/yr globally; removing them would cut cost of liquidity 17% | Aquilina-Budish-O'Neill | [V1 full text] |
| Finance wage premium | In Swedish admin data talent explains at most 20% of the rise; rent sharing up to half | Böhm-Metzger-Strömberg 2022 | [V1 abstract] |

Reading: the big rents are in asset management and credit intermediation margins, not in the microstructure that attracts most public anger. Aquilina et al. say so themselves: the tax "does seem small enough that ordinary households" need not worry [V1].

### 2.6 Household finance

| Intervention | Result | Identification | Label |
|---|---|---|---|
| CARD Act 2009 fee limits | Borrowing cost −1.6% of average daily balances; −5.3%+ for FICO<660; $11.9bn/yr; "no evidence of an offsetting increase in interest charges or a reduction in the volume of credit" | DiD, consumer vs small-business cards, 160m accounts | [V1 abstract]. NBER WP version reported 1.7%/$12.6bn [V1] |
| CARD Act payoff disclosure | "small increase in the share of accounts making the 36-month payment value but no evidence of a change in overall payments" | same | [V1 abstract] |
| DOL fiduciary rule (proposed 2016, vacated 2018 [M]) | Sales of high-expense variable annuities −52%; sales "roughly four times as sensitive to brokers' financial interests as to investors'" beforehand | event study + structural model | [V1 abstract] |
| Adviser misconduct | 7% of advisers have misconduct records, >15% at some large firms; a third are repeat offenders; about half lose job but are rehired elsewhere | descriptive, universe of advisers | [V1 abstract] |
| Payday access | "little to no effect" on credit scores, delinquencies | state law changes + border design | [V1 abstract, Bhutta] |
| Payday access | +25% incidence of difficulty paying bills among lower-income households | border design | [V2, Melzer 2011 as summarised in Fed paper] |
| Payday bans vs rollover limits | Experienced borrowers predict repeat borrowing correctly; in model a ban lowers welfare, rollover limits may raise it | lender field experiment + structural model | [V1 abstract, Allcott et al.] |
| UK auto-enrolment | Participation of eligible employees 56% (2012/13) → 80% (2017/18); opt-out 9% | before/after | [V1 DWP] |
| US Army auto-enrolment | No significant rise in non-mortgage debt (−0.6% of salary), credit score effect 0.001 SD; auto and mortgage debt results specification-dependent | natural experiment | [V1 abstract] |
| Auto-enrolment lifetime effect | Gains attenuate by 36 months; long-run wealth effect negligible except at bottom of earnings distribution | lifecycle model + admin data | [V2, Choukhmane AER 2025] |
| Australia compulsory super | A third of accounts (~10m) unintended duplicates, A$2.6bn/yr; fixing duplicates and underperformers worth A$3.8bn/yr; new entrant A$533k better off at retirement | regulator analysis | [V1 PC overview] |
| Australia performance test | MySuper fails: 13 (2021; 1m accounts, A$56bn) → 5 (2022) → 1 (2023) | administrative | [V2] |
| Sweden premium pension | Private funds 3.6% p.a. vs AP7 default 6.4% since 2001; fund count grew past 800; fraud episodes; 2018+ reform requires procurement/minimum scale | descriptive | [V2] |

### 2.7 Credit, crises, and macroprudential tools

- "Credit growth is a powerful predictor of financial crises" (14 countries, 1870–2008) [V1 abstract].
- Household debt/GDP rises predict lower medium-run GDP growth and higher unemployment (30 countries, 1960–2012); low mortgage spreads precede the debt rise, pointing to credit supply; forecasters "systematically over-predict GDP growth at the end of household debt booms" [V1 abstract].
- Large bank equity declines predict credit contraction and output gaps even without panics; "panics are the result, rather than the cause, of earlier bank losses" (46 countries, 1870–2016) [V1 abstract, Baron-Verner-Xiong]. This matters for design: liquidity backstops alone do not solve the problem; loss-absorbing capital does.
- Macroprudential meta-analysis: 58 studies, >6,000 estimates; significant effects on credit, weaker on house prices, "statistically significant evidence of leakages and spillovers", stronger for tightening than loosening [V1 abstract].
- Cost: a 10 pp LTV tightening lowers output 1.1% over four years (≈25 bp policy rate), but "imprecisely estimated and... only present in emerging market economies" [V1 abstract].

### 2.8 Transaction taxes

- Sweden: 0.5% per trade from 1984, doubled 1986; fixed-income tax expected to raise SEK 1,500m a year, never above SEK 80m; bond trading −85% in first week, futures −98%; abolished 1991 [V2, Wikipedia citing Campbell-Froot and Umlauf; I could not open Umlauf 1993].
- France 2012 (0.2% on purchases of large-cap shares, intraday netting exempt): volume about −10% on average, about −20% for stocks without liquidity-provider programmes; HFT activity −35% despite effective exemption; "no support for the idea that an FTT improves market quality by affecting the composition of trading volume"; holdings shift from short- to long-term investors [V1, ECB WP 2030 full text and JF abstract].
- Competing French results: Capelle-Blancard and Havrylchyk find lower volume but no effect on liquidity or volatility [V2, search summary]. So the French tax looks mostly harmless and mostly pointless, with modest revenue. [INF]

---

## 3. Disconfirming evidence and competing explanations

1. "TBTF subsidy persists" vs GAO 2013: most GAO models show large banks paying more by 2013 [V1]. Either reforms worked, or the option value is only visible in stress (FSB: advantages rose again in 2020 [V1]). I lean to the second but cannot rule out the first. [INF]
2. "Pay caused the crisis" is not supported by Fahlenbrach-Stulz [V1]. The competing explanation is belief error: CEOs held their shares and lost; Mian-Sufi-Verner's finding that forecasters over-predict growth at the end of debt booms [V1] fits a mis-expectations story, in which incentive reform would have changed little. Both mechanisms probably operate; incentives explain why nobody was paid to check the beliefs. [INF]
3. "Finance is inefficient" (Philippon) vs measurement: the unit-cost series depends on how intermediated assets are quality-adjusted; Philippon himself shows the unadjusted series is less stable [V1]. Bazot's European estimates [M, not opened] and post-2012 fintech/index-fund data may show a decline; I did not verify an update.
4. "PE earns nothing for LPs" (Phalippou) vs Harris-Jenkinson-Kaplan: US buyout outperformance vs S&P 500 of 20–27% over fund life, >3%/yr, for most vintages [V1 abstract]. The disagreement is about benchmark (S&P 500 vs small/mid-cap value, leverage-adjusted) and vintage (pre- vs post-2006). Phalippou's own abstract concedes performance "higher than that of large-cap stock indexes" when all vintages to 2015 are included [V1].
5. "Deposit insurance creates moral hazard": Demirgüç-Kunt and Detragiache find explicit insurance "detrimental to bank stability" in 61 countries 1980–97, more so with weak institutions and generous coverage [V1 abstract]. Against this, SVB shows the opposite failure: *uninsured* deposits ran at unprecedented speed and were covered anyway [V1]. Anginer et al. (2014) reportedly find insurance raised risk pre-crisis but stabilised during it [M; abstract not retrievable]. The design question is price and perimeter, not existence. [INF]
6. "Payday lending is predatory": Bhutta finds little effect on credit outcomes [V1 abstract]; Allcott et al. find experienced borrowers forecast their own behaviour and that bans reduce welfare in their model [V1 abstract]; Melzer finds harm [V2]. The literature is genuinely split; the result that survives is that *structure* rules (rollover limits, instalment conversion) dominate both bans and laissez-faire. [INF]
7. "Defaults fix retirement saving": participation yes; lifetime wealth much less (Choukhmane [V2]); and there is no control group in the UK figures [V1 caveat]. Debt offset appears small in the one clean test [V1, Beshears et al.], though auto/mortgage debt effects are specification-dependent.
8. "More capital means less lending": true in forced-ratio transitions (Gropp), not on average across studies (BIS FRAME +0.41) [V1]. The FRAME mean pools very different designs; its −3.89 to +3.82 range means the average should carry little weight. [INF]
9. Bonus cap: Colonnello et al.'s early WP found higher turnover among CEOs of weak banks; the published version reports no substantial outflow [V2 for the published version]. The no-risk-reduction result is in both.
10. HFT: Aquilina et al. measure only the cost side (races); HFT market-making also narrowed spreads over 2000–2015 [M]. Their 17% figure is the gain from removing races holding everything else equal.

---

## 4. Institutional designs tried: what worked, what failed, why

| Design | Outcome | Why | Durability/gaming |
|---|---|---|---|
| Post-2008 capital, G-SIB surcharges, TLAC, resolution plans | Funding advantage down from crisis peak; FSB judges net benefits positive; resolvability gaps remain; G-SIBs "remain large and complex" [V1] | Raises loss absorption; bail-in shifts expected losses to creditors | Untested in a true G-SIB failure. Credit Suisse 2023 was resolved by state-brokered merger with public guarantees, not by the resolution plan [M] |
| Size-tiered regulation (US 2018 tailoring) | SVB grew fast just under the strictest tier and failed [V1 for failure facts; tier detail M] | Thresholds invite bunching; systemic relevance was misjudged | Politically attractive to mid-size banks; reversed in part after 2023 [M] |
| Deposit insurance cap with ex post systemic exception | All uninsured depositors covered March 2023 [V1/V2] | Cap not time-consistent | Cost mutualised to other banks via special assessment (so partly internalised within the industry) [V2] |
| EU bonus cap (2014) | Fixed pay up, no risk reduction, maybe more risk [V1] | Targets pay *mix*, not payoff *convexity* or horizon; salary is insurance for the executive | UK repealed 2023 [V2]; EU retains |
| Deferral, malus, clawback | Plausible in theory; rarely exercised. Bear/Lehman bonuses "not clawed back" [V1]. I did not find a causal evaluation | Legal difficulty of recovering paid cash; boards reluctant | US Dodd-Frank s.956 incentive-pay rule still not finalised 14+ years on [M] |
| UK Senior Managers Regime (2016) | Firms and supervisors report clearer accountability (95%/70%) [V1] | Maps each risk to a named person; reverses diffusion of responsibility | Evidence is self-report; few enforcement outcomes under the regime at evaluation date [V1]. Effect on outcomes unproven [INF] |
| CARD Act fee rules | $11.9bn/yr saved, no offset detected [V1] | Hit non-salient, back-loaded fees in a market with limited competition | Durable (15+ years). Authors flag they cannot assess long-run industry structure [V1 WP abstract] |
| Disclosure nudges | Negligible effect on payments [V1] | Attention is the scarce resource | Cheap, hence politically popular |
| Fiduciary rule (US DOL 2016) | High-expense annuity sales −52% on proposal [V1] | Changes legal exposure of conflicted sellers | Vacated by Fifth Circuit 2018; 2024 successor stayed in litigation [M]. Low political durability |
| Auto-enrolment + low-cost public default (UK NEST) | Participation +24 pp, opt-out ~9% [V1] | Inertia works for the saver | Contribution levels remain low (8% total minimum) [M]; adequacy not solved |
| Compulsory saving with employer-chosen defaults (Australia) | High coverage and assets; but duplicate accounts and entrenched underperformers cost A$3.8bn/yr [V1] | Default tied to job, not person; no exit pressure on bad funds | Fixed in part by "stapling" and annual performance test from 2021; fails fell 13 → 1 [V2]. Critics say the test induces benchmark-hugging [M] |
| Maximal choice (Sweden PPM 2000) | Active choosers did worse than default; fraud at Allra/Falcon [V2/M]; menu being cut and procured | Choice overload, marketing-driven selection, weak gatekeeping | Reformed 2018–2025 toward a curated, procured platform [V2] |
| FTT Sweden 1984–91 | Trading migrated; revenue a few percent of forecast; repealed [V2] | Tax base (location of trade) perfectly mobile | Repealed after 7 years |
| FTT France 2012 | −10% volume, no quality gain, modest harm [V1] | Residence-of-issuer base stops migration, but tax does not discriminate useful from useless trades | Still in force; rate raised to 0.3% [M] |
| Borrower-based macroprudential limits | Reduce credit growth; leakage to non-banks and cross-border [V1] | Bind at the loan, not the lender | Politically costly (blocks first-time buyers); tightening happens too late [INF] |
| Frequent batch auctions / speed bumps | Proposed remedy for latency arbitrage; ABO estimate 17% liquidity-cost saving [V1]. Limited adoption (IEX speed bump, some FX platforms) [M] | Exchanges earn revenue from selling speed, so the venue's private incentive opposes the fix [M, Budish-Lee-Shim argument] | Needs regulator mandate |

---

## 5. Design implications and candidate improvements

Each item: proposal → tradeoff → what would change my mind.

1. **Raise loss-absorbing equity through currency-amount targets and payout restrictions, not ratio targets.** [INF from Gropp et al. + FRAME]
   Tradeoff: slower build-up; lower bank ROE in transition; activity migrates to non-banks.
   Would change my mind: well-identified evidence that slow, payout-funded capital increases still cut lending materially; or evidence that migration to shadow banks raises system risk by more than bank risk falls.

2. **Treat the backstop as an option and charge for it where it is in the money: risk- and funding-structure-based levies (uninsured/runnable liabilities, growth rate), rather than size thresholds.** [INF from SVB, GAO dispersion; NORM]
   Tradeoff: pricing error is large (9–340 bp dispersion across studies [V1]); levy is partly passed to borrowers and depositors.
   Would change my mind: evidence that funding advantages are zero through a full stress cycle for banks with credible bail-in debt.

3. **Make the safety-net perimeter match reality.** Either extend insurance to transaction/payroll accounts with risk-based premia, or make uninsured deposits truly loss-bearing (pre-positioned collateral requirements for runnable funding). The current cap-with-exception is the worst mix: no ex ante price, full ex post cover. [INF/NORM]
   Tradeoff: more insurance weakens depositor discipline (Demirgüç-Kunt-Detragiache [V1]); in 2023 that discipline arrived as a run rather than as pricing.
   Would change my mind: evidence that uninsured depositors priced bank risk in advance at SVB-type banks (spreads rising in 2022).

4. **Reform pay by payoff shape, not pay mix.** Long deferral (5–10 years) in instruments that lose value when creditors or the insurance fund lose (bail-in-able debt, not just equity); automatic malus on failure or resolution; personal liability via named-responsibility regimes. Drop ratio caps. [INF from Fahlenbrach-Stulz, Bebchuk et al., Colonnello et al.]
   Tradeoff: talent moves to unregulated finance; debt-like pay may make managers too conservative; legal enforceability of clawback of paid cash is weak, so malus on unvested pay is the workable tool.
   Would change my mind: causal evidence that deferral/malus regimes did not change risk outcomes (I found no good evaluation in either direction — this is the largest evidence gap in the strand).

5. **On the retail side, prefer hard rules on non-salient price components and conflicted pay over disclosure.** [INF from CARD Act, Egan et al.]
   Tradeoff: risk of credit rationing for marginal borrowers (not observed in CARD Act through 2012, but authors could not study long run); waterbed effects onto other fees.
   Would change my mind: long-run evidence of reduced credit access or offsetting price increases post-CARD Act (some later work argues this [M]; not checked).

6. **Defaults should attach to the person, be procured competitively, and be subject to exit tests.** The combination that the evidence favours: auto-enrolment + auto-escalation (UK), one account that follows the worker ("stapling") and a published performance test with forced exit (Australia post-2021), and a low-cost public or procured default that sets the price ceiling (AP7, NEST). [INF]
   Tradeoff: performance tests induce index-hugging and may discourage long-horizon or illiquid investment; a dominant public default concentrates governance risk.
   Would change my mind: evidence that tested funds' net returns fell after the test, or that default concentration degraded corporate governance or capital allocation.

7. **Lean against credit booms with borrower-based limits that tighten by rule.** [INF from Schularick-Taylor, Mian-Sufi-Verner, IMF meta-analysis]
   Tradeoff: output cost (1.1% per 10 pp LTV cut in EMEs [V1]); distributional cost for young and low-wealth buyers; leakage.
   Would change my mind: evidence that rule-based tightening systematically triggers the downturns it is meant to avoid.

8. **Fix market design rather than tax trading.** Mandate or permit frequent batch auctions/asymmetric speed bumps; avoid broad FTTs. [INF from ABO, Colliard-Hoffmann, Sweden]
   Tradeoff: batch auctions are untested at scale for equities; gain is modest (~$5bn/yr globally).
   Would change my mind: live evidence from a major venue showing wider spreads under batching.

9. **Candidate novel design [SPEC]: an "intermediation cost dashboard" as a statutory target.** Publish Philippon-style unit cost and all-in asset-management cost annually, by segment, and give the conduct regulator a secondary objective to lower them. This makes pass-through of efficiency gains a visible policy outcome, as with telecoms price regulation.
   Tradeoff: measurement disputes; Goodhart risk.

10. **Candidate novel design [SPEC]: mutualised tail liability.** Extend the 2023 special-assessment logic ex ante: large banks jointly and severally fund the first tranche of any systemic-exception loss, giving peers a reason to monitor and to lobby for tougher supervision of rivals.
    Tradeoff: contagion channel; incumbents may use it to block entrants.

---

## 6. Open questions and what could not be verified

- IMF GFSR April 2014 chapter 3 PDF could not be opened (403 from imf.org; archive copy failed). Only the upper bounds ($70bn US, $300bn euro area) are confirmed via the IMF's own summary article [V2]; lower bounds and Japan/UK ranges are [M].
- Gropp et al. magnitudes (percentage-point cuts in RWA/lending and firm outcomes) not verified; abstract only.
- Admati-Hellwig, Anginer et al., Cerutti-Claessens-Laeven, Umlauf (1993), Bazot: abstracts not retrievable; anything attributed to them is [M].
- No causal evaluation found for deferral/malus/clawback rules or for the SM&CR on actual risk outcomes. The SM&CR evidence is self-reported perceptions.
- I did not verify post-2015 updates to Philippon's unit-cost series; whether indexation and fintech have finally lowered it is open.
- Long-run CARD Act effects (credit access, offsetting pricing) not checked.
- Australian performance-test effect on fees and net returns (as opposed to count of failing products) not verified; Treasury's review not opened.
- Sweden PPM figures come from trade press, not the Pensions Agency or the government inquiry.
- Whether G-SIB resolution works without public money is untested; my statements about Credit Suisse are [M].
- Dropped: UK ring-fencing, Volcker rule, crypto, and insurance — out of time, and each would need its own evidence base. Dropped a deeper look at Italy's FTT after searches returned nothing usable.

---

## 7. Sources

| # | Citation | URL | Opened? | Supports |
|---|---|---|---|---|
| 1 | Philippon, T. (2015), "Has the US Finance Industry Become Less Efficient?", AER 105(4) | https://pages.stern.nyu.edu/~tphilipp/papers/Finance_Efficiency.pdf | Yes, full text | Unit cost 1.5–2%, flat |
| 2 | GAO (2014), Large Bank Holding Companies: Expectations of Government Support, GAO-14-621 | https://www.gao.gov/assets/gao-14-621.pdf | Yes, full text | Funding-cost differences 2006–13 |
| 3 | FSB (2021), Evaluation of the Effects of Too-Big-To-Fail Reforms: Final Report | https://www.fsb.org/wp-content/uploads/P010421-1.pdf | Yes, full text | Funding advantage trend; gaps |
| 4 | IMF Survey (31 Mar 2014), "Big Banks Benefit From Government Subsidies" | https://www.imf.org/en/News/Articles/2015/09/28/04/53/sopol033114a | Yes (via fetch tool) | $70bn / $300bn upper bounds |
| 5 | IMF GFSR April 2014, ch. 3 | https://www.imf.org/external/pubs/ft/gfsr/2014/01/pdf/c3.pdf | No (403) | Subsidy ranges |
| 6 | Board of Governors (Barr), Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank, Apr 2023 | https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf | Yes, full text | 94% uninsured; $40bn outflow; pay incentives |
| 7 | Jiang, Matvos, Piskorski, Seru (2023), NBER w31048 / JFE 2024 | https://doi.org/10.3386/w31048 | Abstract via OpenAlex | $2.2tn unrealised losses; uninsured leverage |
| 8 | Aquilina, Budish, O'Neill (2020), FCA Occasional Paper 50 / QJE 2022 | https://www.fca.org.uk/publication/occasional-papers/occasional-paper-50.pdf | Yes, full text | Latency arbitrage tax |
| 9 | Agarwal, Chomsisengphet, Mahoney, Stroebel (2015), QJE 130(1) | https://doi.org/10.1093/qje/qju037 | Abstract via Crossref (and NBER w19484 abstract) | CARD Act effects |
| 10 | Gropp, Mosk, Ongena, Wix (2019), RFS 32(1) | https://doi.org/10.1093/rfs/hhy052 | Abstract via OpenAlex | Capital via RWA shrinkage |
| 11 | Boissay, Cantú, Claessens, Villegas (2019), BIS Quarterly Review, March | https://www.bis.org/publ/qtrpdf/r_qt1903f.htm | Yes (via fetch tool) | FRAME meta-estimates |
| 12 | Jordà, Richter, Schularick, Taylor (2017), NBER w23287 | https://doi.org/10.3386/w23287 | Abstract | Capital does not predict crises |
| 13 | Fahlenbrach, Stulz (2011), JFE 99(1) | https://doi.org/10.1016/j.jfineco.2010.08.010 | Abstract | CEO alignment and crisis performance |
| 14 | Bebchuk, Cohen, Spamann (2010), Yale J. on Regulation 27 | https://doi.org/10.67929/ecgi-fin-287-2010 | Abstract | $1.4bn / $1bn cash-outs |
| 15 | Colonnello, Koetter, Wagner (2018), IWH DP 7/2018; J. Acc. Econ. 2023 | https://www.iwh-halle.de/fileadmin/user_upload/publications/iwh_discussion_papers/iwh-discussion-paper_2018-07_Colonnello_Koetter_Wagner.pdf | Yes, WP full text (abstract read) | EU bonus cap effects |
| 16 | PRA PS9/23 / FCA PS23/15 (Oct 2023) | https://www.bankofengland.co.uk/prudential-regulation/publication/2023/october/remuneration-ratio-between-fixed-and-variable-components-of-total-remuneration | Search summary only | UK cap removal |
| 17 | PRA (Dec 2020), Evaluation of the Senior Managers and Certification Regime | https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/report/evaluation-of-smcr-2020.pdf | Yes, full text | 95% / 70% survey results |
| 18 | French, K. (2008), "The Cost of Active Investing", JF 63(4) | https://doi.org/10.1111/j.1540-6261.2008.01368.x | Abstract | 0.67% |
| 19 | Fama, French (2010), JF 65(5) | https://doi.org/10.1111/j.1540-6261.2010.01598.x | Abstract | Few funds cover costs |
| 20 | Phalippou, L. (2020), J. of Investing 30(1) | https://doi.org/10.3905/joi.2020.1.153 | Abstract | PE returns and carry |
| 21 | Harris, Jenkinson, Kaplan (2012/2014), NBER w17874 / JF | https://doi.org/10.3386/w17874 | Abstract | Counter-evidence on PE |
| 22 | Egan, Ge, Tang (2020/2022), NBER w27577 / RFS | https://doi.org/10.3386/w27577 | Abstract | Fiduciary rule effect |
| 23 | Egan, Matvos, Seru (2019), JPE 127(1) | https://doi.org/10.1086/700735 | Abstract | Adviser misconduct |
| 24 | Bhutta, N. (2014), J. Banking & Finance / FEDS 2013-81 | https://doi.org/10.17016/feds.2013.81 | Abstract | Payday null |
| 25 | Allcott, Kim, Taubinsky, Zinman (2021/2022), NBER w28799 / REStud | https://doi.org/10.3386/w28799 | Abstract | Payday borrower beliefs |
| 26 | DWP (2020), Automatic Enrolment Evaluation Report 2019 | https://www.gov.uk/government/publications/automatic-enrolment-evaluation-report-2019/automatic-enrolment-evaluation-report-2019 | Yes | Participation, opt-out |
| 27 | Beshears, Choi, Laibson, Madrian, Skimmyhorn (2019/2022), NBER w25876 / JF | https://doi.org/10.3386/w25876 | Abstract | Debt offset |
| 28 | Choukhmane, T. (2025), AER 115(11) | https://www.aeaweb.org/doi/10.1257/aer.20210881 | Search summary only | Attenuation |
| 29 | Productivity Commission (2018), Superannuation: Assessing Efficiency and Competitiveness, Overview | https://assets.pc.gov.au/inquiries/completed/superannuation/assessment/report/superannuation-assessment-overview.pdf | Yes | Duplicate accounts, A$3.8bn |
| 30 | APRA performance test releases 2021–23 | https://www.apra.gov.au/news-and-publications/apra-releases-inaugural-your-future-your-super-performance-test-results | Search summary only | 13 → 5 → 1 |
| 31 | IPE reports on Swedish PPM reform | https://www.ipe.com/countries/sweden/sweden-cuts-one-third-of-investment-options-in-system-overhaul/10029001.article | Search summary only | AP7 vs private funds |
| 32 | Schularick, Taylor (2012), AER 102(2) | https://doi.org/10.1257/aer.102.2.1029 | Abstract | Credit predicts crises |
| 33 | Mian, Sufi, Verner (2017), QJE 132(4) | https://doi.org/10.1093/qje/qjx017 | Abstract | Household debt and growth |
| 34 | Baron, Verner, Xiong (2021), QJE 136(1) | https://doi.org/10.1093/qje/qjaa034 | Abstract | Crises without panics |
| 35 | Araujo, Barroso, Gonzalez (2020), IMF WP 20/67 | https://doi.org/10.5089/9781513545400.001 | Abstract | Macroprudential meta-analysis |
| 36 | Richter, Schularick, Shim (2019), JIE 118 | https://doi.org/10.1016/j.jinteco.2018.11.011 | Abstract | LTV output cost |
| 37 | Colliard, Hoffmann (2017), JF 72(6); ECB WP 2030 | https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp2030.en.pdf | Yes, full text | French FTT |
| 38 | Wikipedia, "Swedish financial transaction tax" (citing Umlauf 1993; Campbell & Froot 1994) | https://en.wikipedia.org/wiki/Swedish_financial_transaction_tax | Yes (secondary) | Swedish FTT numbers |
| 39 | Demirgüç-Kunt, Detragiache (1999/2002), WB WP 2247 / JME | https://doi.org/10.1596/1813-9450-2247 | Abstract | Deposit insurance moral hazard |
| 40 | Böhm, Metzger, Strömberg (2022), REStud | https://doi.org/10.1093/restud/rdac079 | Abstract | Finance wage premium is rent |
| 41 | S&P DJI, SPIVA US Scorecard Year-End 2024 | https://www.spglobal.com/spdji/en/spiva/article/spiva-us-year-end-2024/ | Search summary only | 65% underperformance |
| 42 | FDIC testimony/speeches March 2023 | https://www.fdic.gov/news/speeches/2023/spmar2923.html | Search summary only | $16.1bn / $2.4bn DIF cost |
| 43 | Melzer (2011), QJE 126(1) | https://insight.kellogg.northwestern.edu/article/the_real_costs_of_credit_access | Search summary only | Payday harm |
