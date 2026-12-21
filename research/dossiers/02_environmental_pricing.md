# Dossier 02 — Pricing negative externalities and commons

Strand of: "How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?"
Compiled 2026-12-21 from public web sources only. Labels: [V1] verified in a primary source opened this session; [V2] verified only in a secondary source opened this session; [M] memory, not checked; [INF] inference; [SPEC] speculation; [NORM] normative.
"V1 (abstract)" means I read the paper's own abstract (publisher page or OpenAlex copy of it) but not the full text.

Companion data: `/home/user/Scratch/research/data/02_environmental_pricing_effects.csv`, `/home/user/Scratch/research/data/02_environmental_pricing_politics_and_prices.csv`.

---

## 1. Bottom line

1. **Pricing works at the margin, at roughly the size theory predicts for the low prices actually charged, and without the feared economic damage.** The best meta-analysis (80 causal studies, 21 schemes) gives an average emissions effect of -10.4%, or -6.8% after correcting for publication bias [V1]. Firm-level EU ETS studies find about -10% emissions with no detectable loss of employment, profit or output [V1 abstracts].
2. **The binding failure is not that prices do not work but that they are too low and too narrow.** About 29% of global GHG is under a direct carbon price averaging about $21/tCO2e [V1]; in 2021 only 7% of emissions in 72 countries faced an effective price above EUR 60 [V1]; central social-cost estimates are $185-190/t [V1/V2]. The average priced tonne therefore pays roughly one-ninth of estimated marginal damage, and the average tonne overall pays a few percent of it [INF].
3. **The -10% is a level shift against a counterfactual, not a decarbonisation path.** Green (2021) reads the same literature as 0-2% per year and "limited impact" [V1 abstract]; Pretis (2022) finds no statistically significant aggregate effect of the BC tax [V1 abstract]. Both are compatible with item 1; they differ on whether a one-off 5-10% is "success" [INF].
4. **Where the political economy allowed a hard cap or a real price on a narrow, substitutable pollutant, results were large and cheap**: US SO2 and NOx trading, RECLAIM (-20% NOx [V1 abstract]), the Montreal Protocol (nearly 99% of controlled ozone-depleting substances phased out [V1]). These share features carbon lacks: few emitters, available substitutes, concentrated and visible benefits [INF].
5. **Markets optimise the thing they are told to optimise, not welfare.** SO2 trading saved about $200m/yr in compliance cost in 2002 relative to a uniform standard but produced health damages $2.1bn/yr *higher* than a no-trade allocation, because allowances flowed toward plants upwind of dense populations [V1 abstract]. A ton-for-ton permit is the wrong unit when damage per ton varies by location [INF].
6. **Congestion pricing is the cleanest success of externality pricing in rich democracies and is unusually durable once experienced.** Stockholm: about -20% traffic across the cordon, support moving from hostile to more than two-thirds after a trial [V1]. NYC year one: 11% fewer entries, over $550m net revenue (official) [V1 official]; independent synthetic-control work finds +11% cordon speeds, with most welfare gains accruing to unpriced trips, and little effect on air quality or commerce [V1 abstract].
7. **Catch shares fix the economic race to fish more reliably than they rebuild stocks.** Costello et al. (2008) claim catch shares halt and reverse collapse trends [V1 abstract]; later meta-analyses find no effect on biomass, with most conservation benefit attributable to the hard quota cap rather than to tradability [V1 abstracts]. The property right redistributes rents; the cap does the ecological work [INF].
8. **Dividends improve incidence on paper but have not bought political durability.** Canada rebated most revenue and still abolished the consumer charge on 1 April 2025 [V1]; panel-survey evidence from Canada and Switzerland shows people underestimate rebates and judge them by partisanship [V1 abstract]. Washington voters rejected a revenue-neutral tax (2016, 59% no) and a fee-and-spend tax (2018, 57% no), then defended an existing cap-and-invest program (2024, 62% against repeal) [V2]. Status quo and visibility matter more than recycling design [INF].
9. **Second-best regulation and subsidies cost several times more per tonne than a price would, but are what legislatures actually pass.** US renewable portfolio standards cost $80-210/tCO2 [V1]; this is above any existing permit price yet within or below the social cost of carbon, so "inefficient" and "worth doing" can both be true [INF].
10. **Design conclusion [NORM/INF]:** aim prices upstream and at firms where salience to households is lowest and leakage can be handled at the border; price by damage rather than by tonne where damages are local; let people experience benefits before voting (trial then referendum); treat caps as the conservation instrument and tradability as the cost instrument; and accept standards/subsidies where a price is politically unavailable while measuring their implicit price.

---

## 2. Evidence: how the incentive structure succeeds or fails

### 2.1 The size of the uncorrected externality

| Quantity | Value | Source | Label |
|---|---|---|---|
| Social cost of CO2, preferred mean | $185/tCO2 (5-95%: $44-413), 2020$, 2% near-term discount rate; "3.6 times higher than the US government's current value of $51" | Rennert et al. 2022, Nature | [V1] |
| EPA 2023 SC-CO2 for 2020 emissions | $120 / $190 / $340 at 2.5% / 2.0% / 1.5% | EPA staff deck (Vermont-hosted copy) | [V2]; the EPA report page itself now returns "Page Not Found" [V1], and reporting indicates EPA moved in 2025 to stop using the metric [V2] |
| Share of global GHG under a direct carbon price | "just over 29%" | World Bank, State and Trends 2026 press release | [V1] |
| Average direct carbon price | "nearly $21/tCO2e" | same | [V1] |
| Carbon pricing revenue 2025 | "more than $107 billion", up from below $30bn in 2016 | same | [V1] |
| Share of GHG priced (incl. fuel excise), 72 countries, 2021 | 42% priced at all; 16% at >= EUR 30; 7% above EUR 60 | OECD Effective Carbon Rates 2023 brochure | [V1] |
| US air-pollution gross external damage vs value added | Solid-waste combustion, sewage treatment, stone quarrying, marinas, oil- and coal-fired power had damages larger than value added; coal-fired generation damages 0.8-5.6x value added | Muller, Mendelsohn & Nordhaus 2011 AER | [V1 abstract] |
| US PM2.5 gross external damage trend | Fell more than 20% 2008-2014; farms now exceed utilities; 4 sectors with under 20% of GDP cause about 75% of damages | Tschofen, Azevedo & Muller 2019 PNAS | [V1 abstract] |

Reading: [INF] 0.29 x $21 = about $6 per average global tonne against about $190 damage, i.e. roughly 3% internalised through explicit pricing (fuel excise raises this somewhat; fossil subsidies lower it). The Muller-Mendelsohn-Nordhaus result is the sharpest statement of the strand's core problem: some industries were, at measured prices, destroying more value than they created, and remained privately profitable. The later Tschofen et al. update shows the gap shrinking mostly where regulation bit (utilities) and persisting where it did not (agriculture, ground-level sources) [V1 abstract; INF on attribution].

### 2.2 Carbon prices: mechanism -> evidence -> magnitude

Mechanism: a per-tonne charge makes abatement privately profitable up to the price; the least-cost abaters move first.

| Policy | Estimate | Design / sample | Weaknesses | Label |
|---|---|---|---|---|
| 21 schemes pooled | -10.4% (95% CI -11.9, -8.9); -6.8% (CI -8.1, -5.6) after publication-bias / risk-of-bias correction; schemes range -5% to -21% (17 of 21 significant) | Meta-analysis, 483 effect sizes, 80 studies | Precision-effect test "confirms the presence of publication bias"; several schemes rest only on high-risk-of-bias studies; effects mostly early years | [V1] Döbbeling-Hildebrandt et al. 2024 |
| EU ETS | -7.3% (CI -10.5, -4.0) scheme average | same | | [V1] |
| EU ETS, French manufacturing | 2020 WP: -8 to -12% after the pilot phase, 26% of the concurrent fall in French industrial emissions, no negative scale effect, no evidence of outsourcing. Published 2025 REStud version: -14 to -16% | Matched DiD, about 4,000 firms | One country; treated firms are large; free allocation meant little cost pressure | [V1] for WP; [V2] for the published figure (Imperial repository blocked) |
| EU ETS, 4 countries / 31 countries | about -10% emissions 2005-2012; "no significant impact on profits and employment", revenues and fixed assets up | Matching on inclusion thresholds + DiD | Phase I-II only, prices mostly under EUR 20 | [V1 abstract] Dechezleprêtre, Nachtigall & Venmans 2023 |
| Sweden transport | "almost 11 percent" lower transport CO2; tax elasticity of gasoline demand three times the price elasticity | Synthetic control vs OECD donors | Tax and VAT changed together; single treated unit | [V1 abstract] Andersson 2019 |
| British Columbia | -5 to -8% since 2008 | Province panel | Estimates "not precisely estimated across the board" (author's words) | [V1] Metcalf 2019 |
| British Columbia | -5.4% scheme average | Meta-analysis | | [V1] |
| European carbon taxes | -4 to -6% cumulative for a $40/t tax on 30% of emissions; "no robust evidence of a negative effect ... on employment or GDP growth" | Country panel | Low coverage; taxed sectors are the inelastic ones | [V1 abstract] Metcalf & Stock 2020 |
| China regional pilots | -16.7% firm emissions, -9.7% intensity; negative effect on employment and capital | Matched DiD, firm tax records 2009-15 | Self-reported/tax data; low prices and thin trading make the size surprising | [V1 abstract] Cui et al. 2021 |
| California cap-and-trade | -3 to -9% per year GHG and co-pollutants at facilities regulated only by the market, 2012-17 | Facility DiD | Subsample of facilities | [V1 abstract] Hernandez-Cortes & Meng 2023 |
| Australia 2012-14 | Electricity emissions -8.2% vs prior two years; household power prices +10% | Before/after plus modelling | Not causal; hydro and demand trends confound | [V1] O'Gorman & Jotzo 2014 |

Three things stand out.
- **Salience multiplies the price response.** Andersson's tax elasticity is three times the ordinary price elasticity [V1 abstract]. That is good for effectiveness and is the same property that makes carbon taxes politically fragile [INF].
- **No measurable competitiveness loss so far**, but the main review attributes this partly to "shielding of key industrial sectors, which is incompatible with deep decarbonization" (Grubb et al. 2022, Annual Review) [V1 abstract]. The null on leakage is a null at low net prices with free allocation, not a prediction for EUR 100+ with auctioning [INF].
- **Credibility can substitute for price level.** Bayer & Aklin (2020) argue the EU ETS cut emissions "despite low prices" because firms expected tightening [V1 abstract, truncated before the headline number, which I recall as about 1.2 Gt, 2008-16 [M]].

### 2.3 Conventional pollutant markets

- **NOx Budget Program**: reduced NOx, ozone, drug spending and mortality; annual benefits about $800m (pharmaceuticals) and $1.3bn (mortality); "benefits easily exceed its costs" (Deschênes, Greenstone & Shapiro 2017) [V1 abstract].
- **RECLAIM (Southern California NOx)**: emissions fell 20% relative to matched facilities; changes "do not vary significantly with neighborhood demographic characteristics" (Fowlie, Holland & Mansur 2012) [V1 abstract].
- **SO2 Acid Rain Program**: Schmalensee & Stavins (2013) call it a system that "performed well" and list four ironies, including that a large part of the cost saving came from rail deregulation making low-sulfur coal cheap, and that later court and regulatory action led to "the collapse of the SO2 market" [V1 abstract].
- **The trading penalty**: Chan, Chupp, Cropper & Muller (2018): in 2002, compliance costs were $200m (1995$) lower than under a uniform performance standard, but damages were $2.1bn (1995$) higher than a no-trade scenario, "reflecting allowance transfers from units in the western US to units in the eastern US with larger exposed populations" [V1 abstract]. Against the uniform-standard counterfactual damages were $170m lower, so the verdict depends on which command-and-control alternative is the comparator [V1 abstract].
- **Regulation did most of the heavy lifting in US manufacturing**: emissions fell 60% between 1990 and 2008 while output rose; the implicit pollution tax "doubled"; regulation, not trade or productivity, explains most of the fall (Shapiro & Walker 2018) [V1 abstract]. Most of that implicit tax was command-and-control, which shows that an incentive need not be an explicit price [INF].

### 2.4 Congestion pricing

| City | Effect | Design | Label |
|---|---|---|---|
| Stockholm (2006 trial, permanent 2007) | Traffic across the cordon down "around 20%"; afternoon peak -23%, morning peak -18%; airborne pollutants in the inner city -10 to -14%; support rose to "more than 2/3 of the population and all political parties" | Before/after with an on-off-on trial, which is unusually convincing | [V1] Eliasson 2014 |
| London (2003) | Traffic entering the zone -18%, congestion about -30% in year one | TfL monitoring, before/after | [V2]; Leape 2006 confirms "traffic congestion has declined substantially, and the program is largely popular" [V1 abstract]. Congestion later drifted back toward pre-charge levels as road space was reallocated and private-hire vehicles grew [V2, weak sourcing] |
| New York (5 Jan 2025) | 27 million fewer vehicle entries in year one, "an 11 percent reduction"; morning-peak crossing speeds +23%; over $550m net revenue | Official before/after | [V1 official claim] Governor's office |
| New York, independent | Cordon-area speeds +11%; "little effect on air quality, consumer spending, or foot traffic"; speeds also rose outside the cordon; "because unpriced trips vastly outnumber priced ones, their small per-trip gains dominate aggregate driver welfare" | Generalized synthetic control, Google Maps data | [V1 abstract] Cook et al., NBER w33584 (rev. Aug 2026) |
| New York, safety | Limited change in total crashes; motorist injuries down, cyclist injuries up | Generalized synthetic control | [V1 abstract] Discover Cities 2026 (lower-tier journal) |

Note the conflict between the official "pollution down 22% in the zone" [V1 official claim, attributed in press to a Cornell study [V2]] and Cook et al.'s "little effect on air quality" [V1 abstract]. Unresolved here.

### 2.5 Fisheries: property rights over a commons

- Costello, Gaines & Lynham (2008): database of 11,135 fisheries, 1950-2003; "implementation of catch shares halts, and even reverses, the global trend toward widespread collapse" [V1 abstract]. Magnitude as I recall it: collapse share in ITQ fisheries roughly half that of non-ITQ fisheries by 2003 [M].
- Melnychuk et al. (2012), 345 stocks: over-exploitation in 9% of catch-share stocks vs 13% under fleet-wide quotas vs 41% under effort controls, "suggesting a substantial benefit of quota caps alone"; "no evidence for a response in the biomass" [V1 abstract].
- Essington et al. (2012), over 150 fisheries: catch shares dampened variance in landings and exploitation rate, "had no effect on population biomass"; effects strongest "when harvesting rights were durable and secure" [V1 abstract].
- Birkenbach, Kaczan & Smith (2017, Nature): catch shares lengthen seasons, i.e. slow the race to fish [V2 title only; abstract not retrievable; detail [M]: 39 US fisheries, synthetic control].
- Ban et al. (2009, Science letter): ITQ cases come "from developed countries with strong governance" and single-species fisheries; results "cannot be extrapolated globally" to small-scale, data-poor fisheries [V1 abstract].

### 2.6 Montreal Protocol

"Nearly 99%" of banned ozone-depleting substances phased out; Kigali Amendment estimated to avoid 0.3-0.5°C of warming by 2100 (excluding HFC-23) [V1, WMO/UNEP release on the 2022 Scientific Assessment]. This was a quantity ban with phase-down schedules, trade restrictions against non-parties and a compensation fund for developing countries, not a Pigouvian price [M]. It is the strongest counterexample to "price it and step back" [INF].

### 2.7 Regulation and subsidy vs price

- **Renewable portfolio standards**: CO2 falls 11-24% by year 7 and 25-41% by year 12 after passage; cost to consumers "$80 to $210" per tonne (2022$) "though confidence intervals include substantially lower and higher abatement costs"; the authors note this is higher than permit prices but lower than a $216 social cost [V1, Greenstone & Nath, July 2024 revision]. Retail prices +11% at 7 years, +17% at 12 [V2]. Earlier versions of the same paper reported $130-460 [V2]: the headline moved by a factor of two across revisions.
- **Fuel-economy standards**: Davis & Knittel (2019) show CAFE acts as an implicit tax/subsidy scheme and compare its incidence with a carbon tax [V1 abstract]. Loopholes are cheap to exploit: Anderson & Sallee (2011) infer a marginal compliance cost of only $9-27 per vehicle per mpg from automakers' use of the flex-fuel credit [V1 abstract], which means the standard was barely binding in that period [INF]. Structural estimates that CAFE costs several times more per tonne than a fuel tax (Jacobsen 2013) [M].
- **IRA subsidies**: modelled economy-wide emissions 43-48% below 2005 by 2035 (Bistline et al. 2023, Science) [V1 abstract]; fiscal cost $36-87 per tonne in the power sector (Bistline, Mehrotra & Wolfram 2023) [V2]; fiscal cost estimates rose from about $270bn to over $700bn [V2]. Subsidies are popular but uncapped, fiscally exposed, and were substantially rolled back in 2025 [M], so durability is not obviously better than for prices [INF].
- **Policy mixes**: of about 1,500 climate policies in 41 countries (1998-2022) only 63 produced detectable large emission breaks (0.6-1.8 Gt total), with price-based instruments prominent "in well-designed policy mixes" (Stechemesser et al. 2024, Science) [V1 abstract].

---

## 3. Disconfirming evidence and competing explanations

1. **"Carbon pricing has a limited impact"** (Green 2021): 37 ex-post studies, aggregate reductions "generally between 0% and 2% per year", EU ETS 0-1.5% per year [V1 abstract]. A narrative review, later superseded methodologically by the 2024 meta-analysis, but its normative point survives: measured effects are an order of magnitude short of Paris-consistent pathways [INF].
2. **Publication bias is real**: the 2024 meta-analysis itself confirms it and cuts the average effect by a third (-10.4% to -6.8%) [V1]. About 30% of effect sizes are from adequately powered, low-bias studies [V1].
3. **BC may be a weaker poster child than commonly claimed**: Pretis (2022) finds reduced transport emissions but no "large statistically significant reductions in aggregate CO2", and concludes "existing carbon taxes (and prices) are likely too low to be effective" [V1 abstract].
4. **Carbon pricing can be contractionary and regressive in general equilibrium**: Känzig (2023) identifies EU carbon-policy shocks from high-frequency data: energy prices rise, emissions fall, green innovation rises, "but decreases economic activity, disproportionately burdening poorer households"; indirect income and employment effects are "about two-thirds of the aggregate consumption response" [V1 abstract]. This conflicts with the firm-level nulls (2.2) and with Metcalf & Stock's macro null [V1 abstracts]. Reconciliation [INF]: firm studies compare regulated with unregulated firms and so difference out economy-wide energy-price effects; Känzig studies ETS price shocks passed through power prices to everyone.
5. **Sweden's tax becomes more regressive as inequality rises** and is regressive on income but progressive on expenditure (Andersson & Atkinson, published 2026) [V1 abstract]. Incidence claims depend on the welfare measure.
6. **Environmental-justice critique of markets**: California facilities under cap-and-trade are disproportionately in disadvantaged neighbourhoods (Cushing et al. 2018) [V1 abstract]; but causal work finds the program *narrowed* pollution gaps by 6-10% per year once dispersion is modelled (Hernandez-Cortes & Meng) [V1 abstract], and RECLAIM showed no demographic gradient [V1 abstract]. The Acid Rain result (2.3) shows the hotspot concern is real when damages are spatially heterogeneous. The evidence is mixed by pollutant and geography, not uniformly for or against.
7. **Catch-share selection bias**: fisheries that adopt ITQs are in rich, well-governed countries [V1 abstract, Ban et al.], and independent meta-analyses find no biomass effect [V1 abstracts]. The Costello headline probably conflates the effect of a credible total allowable catch with the effect of tradable shares [INF].
8. **Competing explanation for "no leakage"**: free allocation and exemptions shielded exposed sectors [V1 abstract, Grubb et al.]. Martin et al. (2014) show exemptions were far broader than leakage risk justified, costing up to EUR 3bn/yr in forgone auction revenue at EUR 30 [V1 abstract].
9. **Competing explanation for SO2 success**: rail deregulation, not trading alone [V1 abstract, Schmalensee & Stavins].
10. **Dividends do not reliably shift opinion**: providing individualised rebate information had "modest impacts" in Switzerland and "potentially deleterious effects on support in Canada, especially among Conservative voters" (Mildenberger et al. 2022) [V1 abstract]. In France, people overestimate losses, believe the policy regressive, and discount corrective information (Douenne & Fabre 2022) [V1 abstract]; a 2026 reproduction confirms the average effect and finds motivated reasoning "may be even stronger" [V1 abstract].

---

## 4. Institutional designs tried: what worked, what failed, why

| Design | Outcome | Why (my reading, [INF] unless labelled) |
|---|---|---|
| **Upstream cap-and-trade on firms with free allocation, tightening over time** (EU ETS, California, RGGI, China) | Durable for 20 years in the EU; about -7 to -10% causal effect at low prices [V1] | Free permits bought off incumbents; cost hidden in product prices. The cost: windfall profits and over-allocation; exemptions wider than leakage risk warranted [V1 abstract, Martin et al.] |
| **Visible consumer carbon tax with rebates** (Canada federal 2019-2025) | Abolished 1 April 2025 by regulation; large-emitter pricing kept as "a pillar" [V1] | Tax visible at the pump; rebate arrived as an opaque deposit; partisanship dominated perceptions [V1 abstract]. BC's own consumer tax ended the same day [V2 headline] |
| **Carbon tax introduced as part of a broad tax swap in a high-trust state** (Sweden 1991) | Survived over 30 years; transport CO2 about -11% [V1 abstract]; now among the highest rates in the world [M] | Introduced alongside income-tax cuts, started with large industry exemptions [M] |
| **Carbon price without bipartisan buy-in** (Australia 2012-14) | Repealed after two years [M]; World Bank work finds emission effects "attenuated when the carbon price was repealed" [V2] | Framed as a broken promise and a "tax"; household power prices rose 10% [V1] |
| **Fuel-tax escalator without compensation** (France 2018) | Suspended after the gilets jaunes protests [M] | Hit rural car-dependent households while a wealth tax was being cut [M]; beliefs about regressivity persisted against evidence [V1 abstract] |
| **Ballot-box carbon taxes** (Washington 2016 revenue-neutral; 2018 fee-and-spend) | Both failed: 59.25% and 56.56% no [V2] | New visible tax, diffuse benefits; neither recycling design helped |
| **Legislated cap-and-invest, then a repeal referendum** (Washington CCA 2021; I-2117 in 2024) | Repeal rejected 61.95% to 38.05% [V2] | Once revenue funds identifiable programs, repeal threatens concrete losses; status quo bias switches sides |
| **Trial, then referendum** (Stockholm) | Majority approval; support above two-thirds later [V1] | Benefits experienced before the vote; on-off-on made the effect undeniable |
| **Cordon charge with revenue hypothecated to transit** (London, NYC) | London: survives since 2003 [V1 abstract]; NYC survived a federal attempt to revoke approval in 2025 [M] | Bondholders and transit users become a constituency |
| **Tradable pollution permits with uniform ton-for-ton trading** (US SO2) | Cap met cheaply; market later collapsed after court and rule changes [V1 abstract]; health damages higher than no-trade [V1 abstract] | Permit defined on emissions not damages; allowance value depended on regulatory discretion |
| **ITQs / catch shares** (Iceland, New Zealand, Alaska, BC) | End the race to fish, cut overruns of the quota; no biomass gain beyond the cap [V1 abstracts]; consolidation of quota and loss of crew jobs and small-port landings [M] | Rights only work "when durable and secure" and with at-sea monitoring [V1 abstract]; initial allocation is a one-off wealth transfer |
| **Global quantity ban with side payments and trade sanctions** (Montreal Protocol) | Nearly 99% phase-out [V1] | Few producers, substitutes available, producers could profit from patented substitutes, compensation for poor countries [M] |
| **Technology mandates** (RPS, CAFE) | Deliver abatement at $80-210/t (RPS) [V1]; loopholes cheaply exploited (CAFE) [V1 abstract] | Costs hidden in prices, so politically easy; inefficient across margins (no incentive to drive less or conserve) |
| **Subsidies** (IRA) | Large modelled abatement at moderate fiscal cost per tonne [V1 abstract, V2]; partial repeal within three years [M] | No losers at passage, but fiscal cost was uncapped and tripled [V2], creating a budget target |
| **Extended producer responsibility** | Raised collection and recovery rates for packaging, electronics and batteries [V2, OECD via search summary]; evidence that it changes product design is thin [V2] | Fees are usually pooled by weight across producers, so no individual producer captures the return to better design; eco-modulated fees are recent (France 2018) and unevaluated [V2] |
| **Border carbon adjustment** (EU CBAM, definitive phase from 2026 [M]) | Too early | Intended to allow auctioning without leakage; administratively heavy; trade-law and retaliation risk [M] |
| **Extension of pricing to households** (EU ETS2 for buildings and road fuels) | Start postponed from 2027 to 1 January 2028 by legislation before it began [V2] | The same visibility problem as Canada and France, anticipated in advance |

Gaming and unintended consequences worth remembering: flex-fuel credits in CAFE [V1 abstract]; over-allocation and windfall profits in ETS Phase I-II [M]; offset quality problems [M]; allowance flows toward high-damage locations [V1 abstract]; cyclist injuries rising inside the NYC zone [V1 abstract, lower-tier source].

---

## 5. Design implications and candidate improvements

Each item: proposal -> tradeoff -> what would change my mind.

1. **Price firms upstream; do not make the household pump price the flagship.** [INF from Canada, France, Washington 2016/18 vs EU ETS, Washington CCA, California.] Tradeoff: upstream prices on fuels still reach consumers, and hiding them is in tension with democratic transparency [NORM]; free allocation used to buy acceptance wastes revenue. Would change my mind: EU ETS2 launching in 2028 and surviving a full electoral cycle at a price above EUR 45 with its Social Climate Fund.
2. **Make dividends physically visible and pre-paid, or do not rely on them for durability.** Evidence says invisible rebates do not register [V1 abstract]. Candidate: pay the first dividend before the charge starts, as a separately labelled cheque, with the amount printed on fuel and energy bills [SPEC]. Tradeoff: administrative cost; lump sums forgo the efficiency gain of cutting distorting taxes. Would change my mind: a randomised or staggered rollout showing salience raises support among opposing partisans; Mildenberger et al. suggests it may not.
3. **Trial-then-vote for local externalities.** Stockholm is the model [V1]. Tradeoff: requires up-front capital for infrastructure that may be scrapped; works when benefits are fast and local (congestion), unlikely to transfer to climate where benefits are global and delayed [INF]. Would change my mind: NYC support failing to rise after two years of operation.
4. **Define the permit in damage units, not tonnes, when marginal damages vary by place or time.** Trading ratios or damage-weighted fees for local air pollutants [INF from Chan et al.; proposal associated with Muller & Mendelsohn [M]]. Tradeoff: complexity, litigation over the damage model, thinner markets. Would change my mind: evidence that spatial heterogeneity in damages is small relative to model error for the pollutant in question, as it is for CO2.
5. **Separate the conservation instrument from the efficiency instrument.** In fisheries the hard, enforced total allowable catch delivers the stock outcome; tradability delivers rents [V1 abstracts]. So set caps scientifically and monitor at sea first; then decide on tradability with explicit community or owner-operator provisions and limited-duration or auctioned shares so rents are not gifted permanently [NORM]. Tradeoff: restrictions on transfer reduce efficiency gains. Would change my mind: a credible causal study showing tradability itself raises biomass conditional on the cap.
6. **Pair pricing with border adjustment and phase out free allocation.** The no-leakage finding depends on shielding that cannot continue [V1 abstract]. Tradeoff: administrative burden, trade conflict, burden on poor exporters. Would change my mind: ex-post CBAM evidence of large resource shuffling (exporters routing clean output to the EU with no global abatement).
7. **Price floors and predictable escalators to make the future price credible.** Credibility appears to drive abatement even at low spot prices [V1 abstract, Bayer & Aklin]. Tradeoff: escalators are what triggered France 2018 and Canada 2025; a pre-announced path is also a pre-announced political target. Would change my mind: evidence that investment responds to spot rather than expected prices.
8. **Where a price is unavailable, use tradable performance standards and report their implicit price.** Shapiro & Walker show implicit prices from regulation can be large and effective [V1 abstract]; RPS at $80-210/t passes a benefit-cost test at a $190 social cost but fails a cost-effectiveness test against a $21 average price [INF]. Proposal: require every mandate and subsidy to publish an estimated cost per tonne so the dispersion is visible [NORM]. Tradeoff: estimates are fragile, as the two-fold revision of Greenstone & Nath shows [V2].
9. **Hypothecate revenue to something with a constituency.** Washington 2024 and transit-funded cordon charges suggest programs with identifiable beneficiaries are defended [INF; small-n]. Tradeoff: earmarking is inefficient public finance and can lock in spending. Would change my mind: a broader sample of repeal attempts showing no difference by revenue use.
10. **Make producer responsibility individual rather than collective** (fees modulated by each product's actual end-of-life cost) [INF from the weak design effect of pooled EPR]. Tradeoff: tracing cost; evidence base is thin, so this is the least supported recommendation here [SPEC].
11. **Protect the measurement institutions.** The EPA's social-cost page was taken down and the metric dropped from federal use in 2025 [V1 for the dead page; V2 for the policy]. An externality price that can be set to zero by an executive order is not a stable incentive. Candidate: statutory or independent-body ownership of the damage estimate, as with central-bank inflation targets [SPEC/NORM]. Tradeoff: delegating a value-laden parameter (the discount rate) to technocrats.

---

## 6. Open questions and what could not be verified

- **EPA 2023 report not opened**: epa.gov returns 404 and the Wayback copy was unreachable through the proxy. The $120/$190/$340 values come from an EPA staff presentation hosted by Vermont [V2].
- **Colmer et al. published version not opened** (Imperial repository under maintenance); the 14-16% figure is from a search summary of the abstract. The 2020 working paper (8-12%) was opened [V1]. The size of that revision between versions deserves a check.
- **Costello et al. 2008 full text not opened**; only the abstract. The "half the collapse rate" magnitude is from memory.
- **Birkenbach et al. 2017**: abstract unavailable; relied on memory for content.
- **NYC air quality**: official 22% PM2.5 reduction vs Cook et al. "little effect". Not reconciled; I did not open the Cornell study.
- **London's long-run effect**: I did not find a primary source for the claim that congestion returned to pre-charge levels; treat as weakly supported.
- **Singapore ERP**: not researched beyond memory; dropped for time. [M]: 1975 area licence cut peak entries by over 40%.
- **Australia post-repeal rebound**: only commentary-level sources plus a World Bank working paper seen via search summary.
- **Canada**: I did not open PBO distributional reports; search summaries indicate the PBO's fiscal-only analysis showed most households net gainers and that its broader-economy analysis was corrected for an error in 2024 [V2]. No ex-post estimate of emissions after the April 2025 repeal was found.
- **EPR**: no causal ex-post study located; the OECD 2024 page did not load. Conclusions rest on search summaries.
- **Pollution liability** (CERCLA/Superfund, Oil Pollution Act, judgment-proof firms and bonding): not researched this session; dropped for time. [M]: liability works poorly when the injurer can be insolvent or damage is diffuse and long-latency, which is the argument for ex-ante bonding or mandatory insurance.
- **IRA rollback details and IMF fossil-fuel subsidy figure ($7tn in 2022 including implicit subsidies)**: memory only [M]; the IMF page was blocked.
- **Deeper question**: whether the roughly -10% average effect scales linearly with price. The meta-analysis reports no clear relation between price level and effect size as I recall [M], which, if right, means design, coverage and credibility matter more than headline price and the standard elasticity-based extrapolation is unsafe.
- **Dropped sub-directions**: general-equilibrium modelling of optimal carbon taxes (not empirical); voluntary offsets (belongs to a different strand and evidence is mostly negative); Singapore; Superfund.

---

## 7. Sources

Opened = content retrieved this session (full text, publisher abstract, or OpenAlex copy of the abstract as noted).

| # | Citation | URL | Opened? | Supports |
|---|---|---|---|---|
| 1 | Döbbeling-Hildebrandt et al. (2024) "Systematic review and meta-analysis of ex-post evaluations on the effectiveness of carbon pricing", Nature Communications 15:4147 | https://www.nature.com/articles/s41467-024-48512-w | Yes, full PDF | -10.4% average, -6.8% corrected, scheme estimates |
| 2 | Green (2021) "Does carbon pricing reduce emissions? A review of ex-post analyses", Environ. Res. Lett. 16 | https://doi.org/10.1088/1748-9326/abdae9 | Abstract (OpenAlex) | 0-2%/yr; "limited impact" |
| 3 | Colmer, Martin, Muûls & Wagner (2020 WP; 2025 REStud 92(3)) "Does Pricing Carbon Mitigate Climate Change?" | https://www.wiwi.uni-bonn.de/bgsepapers/boncrc/CRCTR224_2020_232.pdf ; https://doi.org/10.1093/restud/rdae055 | WP full text yes; published no | EU ETS -8 to -12% (WP), 14-16% (published), no contraction |
| 4 | Dechezleprêtre, Nachtigall & Venmans (2023) JEEM 118 | https://doi.org/10.1016/j.jeem.2022.102758 | Abstract (OpenAlex) | EU ETS about -10%, no profit/employment loss |
| 5 | Andersson (2019) "Carbon Taxes and CO2 Emissions: Sweden as a Case Study", AEJ: Economic Policy 11(4) | https://www.aeaweb.org/articles?id=10.1257/pol.20170144 | Abstract (publisher) | -11% transport CO2; tax elasticity 3x |
| 6 | Metcalf (2019) "On the Economics of a Carbon Tax for the United States", BPEA | https://www.brookings.edu/wp-content/uploads/2019/03/Metcalf_web.pdf | Yes, full PDF | BC -5 to -8% |
| 7 | Pretis (2022) "Does a Carbon Tax Reduce CO2 Emissions? Evidence from British Columbia", Environ. Resource Econ. | https://doi.org/10.1007/s10640-022-00679-w | Abstract (OpenAlex) | No significant aggregate effect in BC |
| 8 | Metcalf & Stock (2020) "The Macroeconomic Impact of Europe's Carbon Taxes", NBER w27488 | https://doi.org/10.3386/w27488 | Abstract (OpenAlex) | No GDP/employment harm; -4 to -6% |
| 9 | Känzig (2023) "The Unequal Economic Consequences of Carbon Pricing", NBER w31221 | https://www.nber.org/papers/w31221 | Abstract (OpenAlex) | Contractionary and regressive GE effects |
| 10 | Cui et al. (2021) PNAS 118 | https://doi.org/10.1073/pnas.2109912118 | Abstract (OpenAlex) | China pilots -16.7% |
| 11 | Bayer & Aklin (2020) PNAS 117 | https://doi.org/10.1073/pnas.1918128117 | Abstract (OpenAlex, truncated) | Reductions despite low prices; credibility |
| 12 | Grubb et al. (2022) "Carbon Leakage, Consumption, and Trade", Annu. Rev. Environ. Resour. | https://doi.org/10.1146/annurev-environ-120820-053625 | Abstract (OpenAlex) | No leakage found, partly due to shielding |
| 13 | Martin, Muûls, de Preux & Wagner (2014) Ecological Economics | https://doi.org/10.1016/j.ecolecon.2014.05.010 | Abstract (OpenAlex) | Over-broad exemptions; EUR 3bn/yr |
| 14 | Rennert et al. (2022) "Comprehensive evidence implies a higher social cost of CO2", Nature 610 | https://www.nature.com/articles/s41586-022-05224-9 | Yes | $185 ($44-413) |
| 15 | US EPA (2023) Report on the Social Cost of Greenhouse Gases; EPA NCEE slide deck, April 2024 | https://outside.vermont.gov/agency/anr/climatecouncil/Shared%20Documents/SCGHG_VTClimateCouncil_final_20240424.pdf | Deck yes; report no (EPA page 404) | $120/$190/$340 |
| 16 | World Bank (2026) press release for State and Trends of Carbon Pricing 2026 | https://www.worldbank.org/en/news/press-release/2026/05/19/direct-carbon-pricing-covers-nearly-one-third-of-global-emissions | Yes | 29% coverage, $21 average, $107bn |
| 17 | OECD (2023) Effective Carbon Rates 2023 brochure | https://www.oecd.org/tax/tax-policy/effective-carbon-rates-2023-brochure.pdf | Yes | 42% priced; 16% >= EUR 30; 7% > EUR 60 |
| 18 | Muller, Mendelsohn & Nordhaus (2011) AER 101(5) | https://www.aeaweb.org/articles?id=10.1257/aer.101.5.1649 | Abstract (publisher) | Damages exceed value added in several industries |
| 19 | Tschofen, Azevedo & Muller (2019) PNAS 116 | https://doi.org/10.1073/pnas.1905030116 | Abstract (OpenAlex) | GED down over 20%; farms largest |
| 20 | Shapiro & Walker (2018) AER 108(12) | https://www.aeaweb.org/articles?id=10.1257/aer.20151272 | Abstract (publisher) | Regulation drove 60% fall |
| 21 | Schmalensee & Stavins (2013) JEP 27(1) | https://www.aeaweb.org/articles?id=10.1257/jep.27.1.103 | Abstract (publisher) | SO2 ironies; market collapse |
| 22 | Chan, Chupp, Cropper & Muller (2018) JEEM 88 | https://econpapers.repec.org/RePEc:eee:jeeman:v:88:y:2018:i:c:p:180-209 | Abstract (EconPapers) | $200m saving; $2.1bn higher damages vs no-trade |
| 23 | Deschênes, Greenstone & Shapiro (2017) AER 107(10) | https://www.aeaweb.org/articles?id=10.1257/aer.20131002 | Abstract (publisher) | NOx Budget benefits |
| 24 | Fowlie, Holland & Mansur (2012) AER 102(2) | https://doi.org/10.1257/aer.102.2.965 | Abstract (OpenAlex) | RECLAIM -20%, no demographic gradient |
| 25 | Hernandez-Cortes & Meng (2023) J. Public Econ. | https://doi.org/10.1016/j.jpubeco.2022.104786 | Abstract (OpenAlex) | California market narrowed EJ gap |
| 26 | Cushing et al. (2018) PLoS Medicine | https://doi.org/10.1371/journal.pmed.1002604 | Abstract (OpenAlex) | Facilities concentrated in disadvantaged areas |
| 27 | Eliasson (2014) "The Stockholm congestion charges: an overview", CTS WP 2014:7 | https://www.transportportal.se/swopec/CTS2014-7.pdf | Yes, full PDF | -20% traffic; support path |
| 28 | Leape (2006) "The London Congestion Charge", JEP 20(4) | https://doi.org/10.1257/jep.20.4.157 | Abstract (OpenAlex) | London outcome and popularity |
| 29 | TfL (2004) press release on first annual report | https://tfl.gov.uk/info-for/media/press-releases/2004/april/tfl-publish-ccharge-annual-report | No (JS page); via search summary | -18% traffic, -30% congestion |
| 30 | NY Governor's Office (5 Jan 2026) first-anniversary release | https://www.governor.ny.gov/news/less-traffic-better-transit-its-first-anniversary-governor-hochul-celebrates-transformational | Yes | 27m fewer vehicles, -11%, $550m |
| 31 | Cook, Kreidieh, Vasserman, Allcott et al. (2025, rev. 2026) NBER w33584 | https://www.nber.org/papers/w33584 | Abstract (NBER page) | +11% speeds; little air-quality or commerce effect |
| 32 | "Traffic safety effects of congestion pricing in New York City" (2026) Discover Cities | https://doi.org/10.1007/s44327-026-00431-9 | Abstract (OpenAlex) | Motorist injuries down, cyclist up |
| 33 | Costello, Gaines & Lynham (2008) Science 321 | https://doi.org/10.1126/science.1159478 | Abstract (OpenAlex) | Catch shares halt collapse trend |
| 34 | Melnychuk et al. (2012) Fish and Fisheries | https://doi.org/10.1111/j.1467-2979.2011.00429.x | Abstract (OpenAlex) | 9/13/41% overexploitation; no biomass effect |
| 35 | Essington et al. (2012) Conservation Letters | https://doi.org/10.1111/j.1755-263x.2012.00226.x | Abstract (OpenAlex) | Variance dampening, no biomass effect |
| 36 | Ban et al. (2009) Science 323 letter | https://doi.org/10.1126/science.323.5912.338 | Abstract (OpenAlex) | External-validity critique |
| 37 | Birkenbach, Kaczan & Smith (2017) Nature 544 | https://doi.org/10.1038/nature21728 | No (title only) | Race to fish slows |
| 38 | WMO/UNEP (Jan 2023) release on Scientific Assessment of Ozone Depletion 2022 | https://wmo.int/media/press-release/ozone-layer-recovery-track-helping-avoid-global-warming-05degc | Yes | Nearly 99% phase-out; 0.3-0.5°C |
| 39 | Greenstone & Nath (rev. July 2024) "Do Renewable Portfolio Standards Deliver Cost-Effective Carbon Abatement?", BFI WP 2019-62 | https://bfi.uchicago.edu/wp-content/uploads/2020/11/BFI_WP_2019-62.pdf | Yes, full PDF | $80-210/t; emissions -11 to -24% at 7 years |
| 40 | Davis & Knittel (2019) "Are Fuel Economy Standards Regressive?", JAERE | https://doi.org/10.1086/701187 | Abstract (OpenAlex) | CAFE as implicit tax/subsidy |
| 41 | Anderson & Sallee (2011) AER 101(4) | https://doi.org/10.1257/aer.101.4.1375 | Abstract (OpenAlex) | Loophole-revealed cost $9-27 |
| 42 | Bistline et al. (2023) Science 380 | https://doi.org/10.1126/science.adg3781 | Abstract (OpenAlex) | IRA 43-48% below 2005 by 2035 |
| 43 | Bistline, Mehrotra & Wolfram (2023) NBER w31267 | https://www.nber.org/papers/w31267 | No (403); search summary | $36-87/t |
| 44 | Stechemesser et al. (2024) Science 385 | https://doi.org/10.1126/science.adl6547 | Abstract (OpenAlex) | 63 of 1,500 policies; price in mixes |
| 45 | Mildenberger, Lachapelle, Harrison & Stadelmann-Steffen (2022) Nature Climate Change 12 | https://www.nature.com/articles/s41558-021-01268-3 | Abstract (publisher) | Rebates underestimated; partisan |
| 46 | Douenne & Fabre (2022) AEJ: Economic Policy 14(1) | https://doi.org/10.1257/pol.20200092 | Abstract (OpenAlex) | French rejection, pessimistic beliefs |
| 47 | Comment/replication of Douenne & Fabre (2026), ZBW Journal Data Archive | https://doi.org/10.15456/j1.2026330.0445276286 | Abstract (OpenAlex) | Average effect reproduces |
| 48 | Andersson & Atkinson (2026) Environ. Resource Econ. | https://doi.org/10.1007/s10640-026-01093-2 | Abstract (OpenAlex) | Regressivity rises with inequality |
| 49 | Department of Finance Canada (March 2025) "Removing the consumer carbon price, effective April 1, 2025" | https://www.canada.ca/en/department-finance/news/2025/03/removing-the-consumer-carbon-price-effective-april-1-2025.html | Yes (WebFetch) | Repeal; industrial pricing retained |
| 50 | Ballotpedia pages for Washington I-732 (2016), I-1631 (2018), I-2117 (2024) | https://ballotpedia.org/Washington_I-2117,_Prohibit_Carbon_Tax_Credit_Trading_Initiative_(2024) | Yes | Vote shares |
| 51 | O'Gorman & Jotzo (2014) ANU CCEP WP 1411 | https://ageconsearch.umn.edu/record/249493/files/ccep1411.pdf | Yes | Australia NEM -8.2% |
| 52 | ICAP (2025) "EU officially adopts 2040 climate target, postpones ETS 2 one year" | https://icapcarbonaction.com/en/news/eu-officially-adopts-2040-climate-target-postpones-ets-2-one-year | No; search summary | ETS2 to 2028 |
| 53 | OECD (2024) Global landscape of extended producer responsibility | https://www.oecd.org/en/publications/global-landscape-of-extended-producer-responsibility_cdab7f59-en.html | No (did not load) | EPR recovery vs design effects |
