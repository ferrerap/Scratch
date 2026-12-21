# Dossier 01 — Innovation incentives: private vs social returns

Strand of: "How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?"
Compiled 2026-12-21 from public web sources only. Companion table: `/home/user/Scratch/research/data/01_innovation_returns_instruments.csv` (39 rows).

Labels: [V1] verified in a primary source opened this session; [V2] verified only in a secondary source opened; [M] memory, unchecked; [INF] inference; [SPEC] speculation; [NORM] normative.
"V1-abs" = I opened only the paper's own abstract (NBER page / RePEc / OpenAlex), not the full text. NBER full-text PDFs, cbo.gov and the NBER Digest returned HTTP 403 in this session; I did not route around those blocks.

---

## 1. Bottom line

1. Innovation is the clearest case where private pursuit under-delivers collective value by default: the best firm-level estimate puts the gross social return to R&D at 55% against a private return of 20.7% (US listed firms, 1981–2001), and the ratio of social to private return has, if anything, widened from ~3 to ~4 by 2015. [V1]
2. The wedge is not uniform. It is larger for big firms working in dense technology fields and smaller for small firms in niches, which undercuts the common practice of giving small firms more generous R&D tax credits on spillover grounds. [V1]
3. Economy-wide benefit-cost estimates are very large ($5 per $1 as the authors' "conservative" figure, $13.3 at baseline) but they are accounting calculations of the average return, not causal estimates of the marginal dollar. [V1]
4. "Ideas are getting harder to find" is well documented as arithmetic (US research effort up 23x since the 1930s while research productivity fell 41x, about -5%/yr) but its interpretation is contested; it implies that constant growth needs ever-rising research input, which makes the supply of researchers the binding constraint. [V1 for numbers; INF for implication]
5. Among instruments, R&D tax credits and direct public funding have the strongest causal evidence base; patent boxes are rated net negative; "mission/moonshot" policies have the weakest evidence (authors' own subjective table). [V1]
6. Patents are a mixed instrument: they raise growth for startups that obtain them (+55% employment growth over five years) but block follow-on innovation in complex technologies (invalidation raises later citations by 50%), and there is little evidence that strengthening patents raises R&D. [V1-abs]
7. Pull mechanisms have a weaker empirical record than their reputation: the pneumococcal AMC is credited with ~700,000 lives saved, but Gavi's own commissioned evaluation "did not find evidence that the PCV AMC pilot accelerated new product R&D". It worked as a supply scale-up and demand-assurance tool, not as an R&D incentive. [V1]
8. The largest documented cases of "missing innovation" come from features of the reward system, not from a shortage of money: fixed patent terms penalise long trials (890,000 life-years lost per annual US cancer cohort, with a very wide confidence interval), and markets with poor buyers or deliberately restrained use (neglected diseases, antibiotics) get almost nothing. [V1]
9. The cheapest-looking lever is on the supply side of talent: children of top-1% families are ten times as likely to become inventors as children from below-median families, and financial incentives such as top-rate tax cuts are predicted to do little for star inventors. But this is the area with the least intervention evidence. [V1-abs for facts; INF for ranking]
10. Best evidence per dollar, in my judgment: (a) regulatory fixes that cost almost nothing fiscally (validated surrogate endpoints; weakening blocking patents in complex technologies), (b) small early-stage grants rather than large later-stage ones, (c) open rather than tightly specified procurement topics, (d) public basic research. Large, late, or mobile-income tax subsidies (patent boxes, big Phase II awards) score worst. [INF/NORM]

---

## 2. Evidence: how the incentive structure succeeds or fails

### 2.1 The size of the wedge

| Estimate | Sample / period | Method | Result | Label |
|---|---|---|---|---|
| Bloom, Schankerman & Van Reenen (2013) | US listed firms, 1981–2001 | Separate technology-space spillovers from product-market "business stealing"; IV with federal/state R&D tax credit changes | "gross social returns are estimated at 55% and the gross private returns at 20.7%" (gap 34.3 pp; ratio 2.66 by my division) | [V1] full text, CEP DP 675 |
| Lucking, Bloom & Van Reenen (2018) | Same, extended to 2015 | Same | "ratio of marginal social to private returns increasing to a factor of 4 from 3" | [V1-abs] |
| Jones & Summers (2020) | US aggregate | Accounting: productivity gains / innovation spending, discounted | "$1 of R&D investment today produces, on average, a $13.3 benefit"; with a 20-year lag "$4.9"; "conservative estimate ... about $5 in benefit per $1 invested" | [V1] full text |
| Nordhaus (2004) | US non-farm business, 1948–2001 | Calibrated accounting | "only a minuscule fraction of the social returns from technological advances ... was captured by producers" [V1-abs]; the usual 2.2% figure I saw only in a search-result snippet of the NBER Digest, which I could not open [V2, weak] |
| Fieldhouse & Mertens (2023) | US appropriations shocks, postwar | Narrative identification, local projections | Non-defense government R&D: "implied returns of 150 to 300 percent"; "about one quarter of business-sector TFP growth since WWII" | [V1-abs] |

Mechanism: knowledge spills over to other firms (positive) while product-market rivals lose sales (negative, private-only). BSV find both operate and technology spillovers dominate. [V1]

Weaknesses. BSV cover listed firms only and identify spillovers from a constructed proximity measure. Jones–Summers attribute productivity growth to innovation spending by assumption and estimate the average, not the marginal, return. Nordhaus's figure excludes rents that reach workers and is model-dependent. [INF]

### 2.2 Are ideas getting harder to find?

Bloom, Jones, Van Reenen & Webb (2020): since the 1930s "research effort has risen by a factor of 23" and "research productivity has fallen ... by a factor of 41 (or at an average growth rate of −5.1 percent per year)"; for Moore's Law the number of researchers needed is "more than 18 times larger than the number required in the early 1970s" (-6.8%/yr). [V1, author-hosted full text]

Implication for incentive design: if each increment of growth takes more research input, then subsidies that only bid up the wages of a fixed pool of scientists achieve little, and the stock of capable researchers matters most. Goolsbee (1998) estimated that, because of wage effects, "conventional estimates of the effectiveness of R&D policy may be 30 to 50% too high". [V1-abs]

### 2.3 Instrument-by-instrument evidence

**R&D tax credits.** The review consensus is that a 10% fall in the tax price of R&D "results in at least a 10 percent increase in R&D in the long run" (Bloom, Van Reenen & Williams 2019). [V1] A regression-discontinuity study on UK small firms finds an elasticity of "about 2.6" and that aggregate business R&D would be "around 10% lower" without the scheme, with spillovers to technologically related firms. [V1-abs] Gaming is real: in China "relabeling accounts for 24.2% of reported R&D". [V1-abs]

**Direct grants.** DOE SBIR, regression discontinuity on applicant rank: a Phase I award "approximately doubles the probability that a firm receives subsequent venture capital and has large, positive impacts on patenting and revenue", stronger for financially constrained firms, working through prototyping rather than certification. [V1-abs] The much larger Phase II award had no measurable effect apart from a small effect on citation-weighted patents. [V2, search summaries of the paper and NYU Stern write-up] Spillovers: "for every patent produced by grant recipients, three more are produced by others", 60% within the US. [V1-abs]

**Public basic research.** "a $10 million boost in NIH funding leads to a net increase of 2.3 patents" in private firms (about $4.3m per patent by my division). [V1-abs] Defence R&D crowds in private R&D: "a 10% increase in government-financed R&D generates a 5% to 6% additional increase in privately funded R&D". [V1-abs]

**Grant design.** HHMI investigators (long horizons, tolerance of early failure) "produce high-impact papers at a much higher rate than a control group of similarly-accomplished NIH-funded scientists". [V1-abs] Identification is propensity weighting, so selection remains a concern. [INF]

**Procurement.** US Air Force SBIR: "Open awards increase both commercial innovation and technology adoption by the military. In contrast, Conventional awards have no positive effects on new technology, but do create more program lock-in." [V1-abs] For the ARPA model itself there is no credible causal evaluation; its proponents describe design features (empowered programme directors, organisational flexibility) rather than measured effects. [V1-abs for the description; INF for the absence]

**Patents.** See 2.4.

**Prizes.** Royal Agricultural Society of England, 1839–1939: "large effects of the prizes on competitive entry" and an effect on patents; "medals were more important than monetary awards". [V1-abs] Modern evaluations are scarce; Williams (2012) argues that "careful empirical evaluations of innovation inducement prizes are needed". [V1-abs]

**Advance market commitments / capacity contracts.** Pneumococcal AMC: $1.5bn committed; "Three vaccines have been developed and more than 150 million children immunized, saving an estimated 700,000 lives". [V1-abs] Naive division gives about $2,100 per life, but this is not a causal figure. [INF] COVID-19: installed capacity for 3bn annual courses "has a global benefit of $17.4 trillion, over $5,800 per course", against "prices of $6–$40 per course" — a social-to-price ratio of roughly 145–970x by my division, which is why firms under-built capacity. [V1, preprint full text; model-based]

### 2.4 Where patents help and where they distort

| Finding | Study | Design | Label |
|---|---|---|---|
| First patent raises a startup's employment growth 55% and sales growth 80% over five years, via access to finance | Farre-Mensa, Hegde & Ljungqvist (2019) | Examiner leniency | [V1-abs] |
| Invalidation raises citations to the patent by 50%; blocking occurs "in computers, electronics and medical instruments, but not in drugs, chemicals or mechanical technologies"; driven by large patentees blocking small firms | Galasso & Schankerman (2014) | Random judge assignment | [V1-abs] |
| Celera's gene-level IP cut follow-on research and product development "on the order of 20 to 30 percent" | Williams (2010) | Timing of public re-sequencing | [V1-abs] |
| Gene patents had "no quantitatively important effect on follow-on innovation" | Sampat & Williams (2015) | Examiner leniency; rejected applications | [V1-abs] |
| Compulsory licensing raised US domestic chemical invention by 20% | Moser & Voena (2012) | Diff-in-diff, WWI | [V1-abs] |
| Compulsory licensing of Bell patents (1956): patenting in affected subclasses +17%, from young and small firms | Watzinger et al. (WP 2016) | Diff-in-diff | [V1-abs] |
| 1988 Japanese broadening of patent scope: "no evidence of an increase in either R&D spending or innovative output" | Sakakibara & Branstetter (2001) | Before/after, 307 firms | [V1-abs] |
| Patents introduced in developing countries were "not ... followed by greater R&D investment in the diseases that are most prevalent there" | Kyle & McGahan (2012) | Timing x disease burden | [V1-abs] |

**Patent trolls.** Non-practising entities "sue cash-rich firms — a one standard deviation increase in cash holdings roughly doubles a firm's chance of being targeted", including cash unrelated to the alleged infringement; targeted firms "substantially reduce their innovative activity after settling". [V1-abs] A study with proprietary NPE data finds they encourage upstream and discourage downstream innovation, with ambiguous net effect. [V1-abs]

**Evergreening.** Of drugs associated with new patents in 2005–2015, "78% ... were not new drugs, but existing ones". [V1-abs] This is a count, not a welfare estimate; some secondary patents protect real improvements. [INF]

**Me-too and missing novelty.** Pharmaceutical firms respond to a cash windfall by developing more molecularly novel candidates, suggesting risk aversion holds back radical projects. [V1-abs] Innovation follows revenue: elasticity of new drugs to expected market size is 0.23, about "$2.5 billion ... in additional revenue to support the invention of one new chemical entity". [V1-abs]

### 2.5 Missing innovation

- **Long-horizon projects.** Fixed patent terms run from filing, so therapies needing long trials get less effective protection. Estimated cost for US patients diagnosed in 2003: "around 890,000 lost life-years", valued at "$89 billion, with a 95 percent confidence interval that ranges from $7 billion to $172 billion"; the authors call this "rough at best". [V1, conference draft full text]
- **Neglected diseases.** "Of the 850 new therapeutic products registered in 2000–11, 37 (4%) were indicated for neglected diseases"; only 4 of 336 new chemical entities (1%). [V1-abs]
- **Antibiotics.** "every SME sponsor of an FDA-approved antibacterial since 2010 has gone bankrupt, or had a disappointing exit at a loss" (Wells et al. 2024, citing Outterson et al. 2021). [V1 for the quote; the underlying Outterson paper not opened] Stewardship deliberately limits sales volume, so volume-based reward fails by design. [INF]
- **Lost Einsteins.** "children from high-income (top 1%) families are ten times as likely to become inventors as those from below-median income families", gaps persist conditional on early maths scores, and moving to a high-innovation area in childhood raises the probability of inventing in that area's specific technology class. [V1-abs] The claim that equalising rates would quadruple innovation is from memory. [M]

---

## 3. Disconfirming evidence and competing explanations

1. **Returns to public R&D are not always high.** NASA's space-race R&D "had only modest economic effects for both the local and national space-related sectors". [V1-abs] This sits badly beside the 150–300% estimate for non-defence R&D and suggests returns depend heavily on what is funded. [INF]
2. **Marginal grants may add little.** An NIH R01 yields "about one additional publication over the next five years" (+7%), plausibly because losers find other funding. [V1-abs] So grant-level estimates understate, and agency-level estimates may overstate, the effect of a marginal dollar. [INF]
3. **Subsidies partly become wages.** Goolsbee's 30–50% overstatement (above). Micro studies cannot see this general-equilibrium effect; the JEP review notes macro studies disagree. [V1]
4. **"Ideas harder to find" may be a measurement artefact.** Alston & Pardey object that the paper divides contemporaneous productivity growth by researchers with "no consideration to the stock-flow relationships" and lags between research and productivity. [V1-abs] Guzey et al. argue the definition of an "idea" guarantees the result. [V2, search summary only] A competing explanation is weaker translation of ideas into productivity (declining corporate science; Arora et al. describe a university–corporate division of labour that slowed conversion of knowledge into products). [V1-abs]
5. **Patents do not always block.** Sampat–Williams's null on gene patents contrasts with Williams's Celera result; the difference may be that Celera's IP was contract-based and harder to license around. Blocking is concentrated in complex technologies. [V1-abs; INF for reconciliation]
6. **Pull mechanisms.** The Gavi-commissioned evaluation found no R&D acceleration from the AMC, and "significant supply shortages in the first three or four years". [V1 for the R&D finding on the Gavi page; shortages via search summary, V2] Priority review vouchers: GAO found few studies and these found "little or no effect on drug development", although all seven sponsors interviewed said vouchers were a factor. [V1 via fetched GAO page summary]
7. **Lower prices do reduce innovation, but the size is disputed.** CBO's estimate of 13 fewer drugs out of ~1,300 over 30 years from the 2022 US drug-pricing law is far below industry-linked estimates; I saw both only in search snippets. [V2, weak] The 0.23 elasticity implies price cuts cost some innovation, without saying whether the lost drugs are valuable or me-too. [INF]
8. **Business stealing can dominate in specific markets.** BSV's framework allows social returns below private returns; their result is an average. The patent-lottery gains for startups could partly be diverted sales. [INF]

---

## 4. Institutional designs tried

| Design | What worked | What failed / gaming | Durability and distribution |
|---|---|---|---|
| R&D tax credit | Reliable volume response (elasticity >= 1); low administrative discretion | Relabelling (24.2% in China); funds whatever firms already wanted, so does not fix direction; wage inflation | Politically durable; JEP table marks it as raising inequality [V1] |
| Patent box | — | Rewards mobile income, not research; JEP: "harmful form of tax competition", net benefit "Negative" [V1] | Durable because of tax competition |
| SBIR-type grants | Small early awards relieve financing constraints; large spillovers | Large Phase II awards show no effect; repeat winners and lock-in under tightly specified topics [V1-abs / V2] | Durable; regionally popular |
| Public basic research (NIH etc.) | Measurable private patenting downstream | Short review cycles and risk-averse peer review; HHMI comparison suggests design matters | Vulnerable to appropriations cycles |
| ARPA model | Plausible design logic | No counterfactual evidence; JEP rates mission policies Low/Low [V1] | Depends on protected autonomy |
| Pneumococcal AMC | Supply scale-up, multi-dose vials, high coverage | No evidence of accelerated R&D; early shortages; price set by committee with poor cost information [V1/V2] | One-off pilot; not repeated at scale before COVID |
| Operation Warp Speed | Vaccines in about ten months versus a typical ten years, per its analysts [V1-abs]; cost of roughly $18bn [V2, snippet] | Not replicated for other targets; analysts stress it suits cases where the science is ready and demand is certain [V1-abs] | Lapsed after the emergency |
| UK antibiotic subscription | Pays a fixed annual fee unrelated to volume, removing the incentive to oversell [V2] | One country's payment is too small to move global R&D; no G7 member meets proposed targets [V2, search summary] | Needs coordination across buyers |
| Priority review vouchers | Sponsors say it matters | Little measured effect; value falls as more vouchers issued [V1 / M] | Cheap for the budget, so politically easy |
| Prizes | Entry and attention; non-monetary recognition effective historically | Hard to specify targets in advance; sparse modern evidence | Low cost, episodic |
| Compulsory licensing / invalidation | Follow-on innovation by small firms rises | Risk to originator incentives if anticipated; evidence is from one-off episodes | Contentious |

---

## 5. Design implications and candidate improvements

Each is [INF]/[NORM] unless marked.

1. **Match the instrument to where the wedge is.** Volume subsidies (tax credits) for diffuse spillovers; direct funding for basic research; pull contracts where the product is definable and the buyer is poor or the use must be restrained. Tradeoff: more discretion means more scope for capture. Would change my mind: evidence that targeted programmes systematically earn less than tax credits per dollar.
2. **Shift grant money from large late awards to many small early ones**, and from prescribed to open topics. Supported by Howell (2017) and Howell et al. (2021). Tradeoff: more awards to administer; single-agency evidence. Would change my mind: replication failure at NIH/NSF/DoD scale.
3. **Fix the patent clock for long-horizon projects** by validating surrogate endpoints or starting exclusivity at approval. Near-zero fiscal cost against an estimated $89bn per cohort. Tradeoff: weak surrogates approve ineffective drugs; longer exclusivity raises prices. Would change my mind: evidence that surrogate-approved drugs fail to deliver survival gains at scale.
4. **Weaken blocking power in complex technologies, keep it in drugs and chemicals.** Easier invalidation, fee-shifting against cash-targeting assertion, compulsory licensing as an antitrust remedy. Tradeoff: startups rely on patents to raise finance. Would change my mind: evidence that post-2014 US reforms reduced startup formation.
5. **Tie added pharmaceutical exclusivity to demonstrated clinical improvement** to curb evergreening. Tradeoff: administrative burden and litigation; the 78% figure does not establish harm. Would change my mind: welfare estimates showing secondary patents mostly protect valuable improvements.
6. **Use delinked, pooled pull payments for antibiotics and neglected diseases**, sized across countries. Tradeoff: the AMC evaluation shows pull contracts can pay for supply that would have arrived anyway; price-setting needs cost information the buyer lacks. Would change my mind: a pipeline response to the UK scheme alone.
7. **Pre-contract standby manufacturing capacity for pandemics.** Tradeoff: idle capacity is costly and politically exposed between emergencies. Evidence is simulation-based.
8. **Widen the inventor pipeline** through early exposure and mentoring for high-ability children from low-income families, and skilled immigration. The JEP table rates skilled immigration High/High and inequality-reducing. [V1] Tradeoff: long lags; exposure interventions are untested at scale. Would change my mind: randomised mentoring programmes showing no effect on later patenting or STEM careers.
9. **Fund some scientists rather than projects** with long horizons. Tradeoff: selection evidence only; concentrates money on established names.
10. **Novel suggestion [SPEC]:** make R&D tax credit generosity rise with measured spillover intensity (e.g. citation by other firms' patents, open publication, or licensing on non-exclusive terms), reversing the current small-firm tilt that BSV's results do not support. Risk: citation gaming.

---

## 6. Open questions and what could not be verified

- Nordhaus's 2.2% figure, CBO's 13-of-1,300 estimate, the OWS $18bn cost, and the Guzey critique were seen only in search-result summaries. Treat as unverified.
- Howell's Phase II null was not read in the published paper (paywalled); it rests on search summaries.
- Budish–Roin–Williams numbers come from a conference draft, not the published AER text; the abstract of the published version does not state them.
- Lucking et al. and Azoulay et al. were verified from abstracts only; the published Azoulay et al. paper may report a different patent count. [M]
- I found no causal evaluation of DARPA/ARPA-style programmes, and did not open the ARPA-E startup study (no abstract available).
- No source opened gives a credible cost-per-outcome comparison across instruments on a common metric; my ranking in bullet 10 is a judgment.
- Unknown: the marginal (not average) social return to public R&D today; whether exposure effects on becoming an inventor can be produced by policy; whether AI changes research productivity trends.
- Dropped: patent-troll aggregate cost estimates (the main paper had no retrievable abstract and is disputed); detailed Bayh-Dole and open-access publishing evidence (ran out of budget); COVAX.

---

## 7. Sources

Opened = Y (full text), A (abstract/landing page only), N (not opened).

| # | Citation | URL | Opened | Supports |
|---|---|---|---|---|
| 1 | Bloom, Schankerman & Van Reenen (2013), "Identifying Technology Spillovers and Product Market Rivalry", Econometrica 81(4); CEP DP 675 | https://cep.lse.ac.uk/pubs/download/dp0675.pdf | Y | Social 55% vs private 20.7%; firm-size heterogeneity |
| 2 | Lucking, Bloom & Van Reenen (2018), "Have R&D Spillovers Changed?", NBER w24622 | https://www.nber.org/papers/w24622 | A | Ratio rose from 3 to 4 |
| 3 | Jones & Summers (2020), "A Calculation of the Social Returns to Innovation", NBER w27863 | https://www.kellogg.northwestern.edu/faculty/jones-ben/htm/Social%20Returns%20_%20Jones%20Summers%20_%20NBER.pdf | Y | $13.3, $4.9, ~$5 per $1 |
| 4 | Nordhaus (2004), "Schumpeterian Profits in the American Economy", NBER w10433 | https://www.nber.org/papers/w10433 | A | "minuscule fraction" captured by producers |
| 5 | Bloom, Jones, Van Reenen & Webb (2020), "Are Ideas Getting Harder to Find?", AER 110(4) | https://web.stanford.edu/~chadj/IdeaPF.pdf | Y | Factor 23 / 41; -5.1%/yr; 18x for Moore's Law |
| 6 | Alston & Pardey (2022), "Are Ideas Really Getting Harder to Find?" | https://ideas.repec.org/p/ags/umaesp/320517.html | A | Stock-flow critique |
| 7 | Bloom, Van Reenen & Williams (2019), "A Toolkit of Policies to Promote Innovation", JEP 33(3) | https://researchonline.lse.ac.uk/id/eprint/105018/1/Ffff.pdf | Y | Table 2 ratings; tax-credit elasticity; patent boxes |
| 8 | Dechezleprêtre et al. (2016), "Do Tax Incentives for Research Increase Firm Innovation?", NBER w22405 | https://www.nber.org/papers/w22405 | A | Elasticity 2.6; 10% of UK R&D |
| 9 | Chen, Liu, Suárez Serrato & Xu (2018), "Notching R&D Investment...", NBER w24749 | https://www.nber.org/papers/w24749 | A | 24.2% relabelling |
| 10 | Goolsbee (1998), "Does Government R&D Policy Mainly Benefit Scientists and Engineers?", NBER w6532 | https://www.nber.org/papers/w6532 | A | 30–50% overstatement |
| 11 | Howell (2017), "Financing Innovation: Evidence from R&D Grants", AER 107(4) | https://econpapers.repec.org/RePEc:aea:aecrev:v:107:y:2017:i:4:p:1136-64 | A | Phase I doubles VC probability |
| 12 | Myers & Lanahan (2022), "Estimating Spillovers from Publicly Funded R&D", AER | https://doi.org/10.1257/aer.20210678 | A | 3 spillover patents per grantee patent |
| 13 | Howell, Rathje, Van Reenen & Wong (2021), "Opening up Military Innovation", NBER w28700 | https://www.nber.org/papers/w28700 | A | Open vs conventional topics |
| 14 | Azoulay, Graff Zivin, Li & Sampat (2015), "Public R&D Investments and Private-sector Patenting", NBER w20889 | https://www.nber.org/papers/w20889 | A | $10m -> 2.3 patents |
| 15 | Fieldhouse & Mertens (2023), "The Returns to Government R&D", Dallas Fed WP 2305 | https://doi.org/10.24149/wp2305r1 | A | 150–300% returns |
| 16 | Kantor & Whalley (2023), "Moonshot: Public R&D and Growth", NBER w31471 | https://www.nber.org/papers/w31471 | A | Modest effects |
| 17 | Moretti, Steinwender & Van Reenen (2019), "The Intellectual Spoils of War?", NBER w26483 | https://www.nber.org/papers/w26483 | A | Crowd-in 5–6% |
| 18 | Azoulay, Graff Zivin & Manso (2009), "Incentives and Creativity", NBER w15466 | https://www.nber.org/papers/w15466 | A | HHMI vs NIH |
| 19 | Jacob & Lefgren (2007), "The Impact of Research Grant Funding on Scientific Productivity", NBER w13519 | https://doi.org/10.3386/w13519 | A | +1 publication, +7% |
| 20 | Azoulay, Fuchs, Goldstein & Kearney (2018), "Funding Breakthrough Research: ... the ARPA Model", NBER w24674 | https://www.nber.org/papers/w24674 | A | ARPA design features |
| 21 | Kremer, Levin & Snyder (2020), "Advance Market Commitments: Insights from Theory and Experience", NBER w26775 | https://www.nber.org/papers/w26775 | A | $1.5bn; 700,000 lives |
| 22 | Gavi, "PCV AMC pilot: 2nd outcomes and impact evaluation" (summary page) | https://www.gavi.org/our-impact/evaluation-studies/pcv-amc-pilot-2nd-outcomes-impact | Y (summary page; full report not opened) | No evidence of R&D acceleration |
| 23 | Castillo et al. (2021), "Market design to accelerate COVID-19 vaccine supply", Science 371 (preprint) | https://sites.dartmouth.edu/csnyder/files/2021/03/Preprint-Market-design-to-accelerate-COVID-19-vaccine-supply-Third-revision-v03.pdf | Y | $17.4tn; $5,800 per course; $6–40 prices |
| 24 | D'Souza, Hoyt, Snyder & Stapp (2024), "Can Operation Warp Speed Serve as a Model...?", NBER w32831 | https://doi.org/10.3386/w32831 | A | Ten years to ten months |
| 25 | Farre-Mensa, Hegde & Ljungqvist (2019), "What Is a Patent Worth?", J. Finance | https://doi.org/10.1111/jofi.12867 | A | +55% / +80% |
| 26 | Galasso & Schankerman (2014), "Patents and Cumulative Innovation", NBER w20269 | https://www.nber.org/papers/w20269 | A | +50% citations after invalidation |
| 27 | Williams (2010), "Intellectual Property Rights and Innovation: Evidence from the Human Genome", NBER w16213 | https://www.nber.org/papers/w16213 | A | -20 to -30% |
| 28 | Sampat & Williams (2015), "How Do Patents Affect Follow-On Innovation?", NBER w21666 | https://www.nber.org/papers/w21666 | A | Null effect |
| 29 | Moser & Voena (2012), "Compulsory Licensing", AER 102(1) | https://doi.org/10.1257/aer.102.1.396 | A | +20% |
| 30 | Watzinger, Fackler, Nagler & Schnitzer (2016 WP), "Antitrust, Patents, and Cumulative Innovation: Evidence from Bell Labs" | via OpenAlex/RePEc record | A | +17% patenting in subclasses |
| 31 | Sakakibara & Branstetter (2001), RAND J. Econ. | https://doi.org/10.2307/2696399 | A | No response to stronger patents |
| 32 | Kyle & McGahan (2012), "Investments in Pharmaceuticals Before and After TRIPS", REStat | https://doi.org/10.1162/rest_a_00214 | A | No R&D response in poor-country diseases |
| 33 | Cohen, Gurun & Kominers (2014/2019), "Patent Trolls: Evidence from Targeted Firms" | https://www.nber.org/papers/w20322 | A | Cash targeting; reduced innovation |
| 34 | Abrams, Akcigit, Oz & Pearce (2019), "The Patent Troll: Benign Middleman or Stick-Up Artist?", NBER w25713 | https://www.nber.org/papers/w25713 | A | Two-sided effects |
| 35 | Feldman (2018), "May your drug price be evergreen", J. Law & Biosciences | https://doi.org/10.1093/jlb/lsy022 | A | 78% |
| 36 | Budish, Roin & Williams (2015), "Do Firms Underinvest in Long-Term Research?", AER 105(7); conference draft | https://conference.nber.org/conf_papers/f65343/f65343.pdf | Y (draft) | 890,000 life-years; $89bn; CI |
| 37 | Krieger, Li & Papanikolaou (2018), "Missing Novelty in Drug Development", NBER w24595 | https://www.nber.org/papers/w24595 | A | Risk aversion |
| 38 | Dubois et al. (2015), "Market size and pharmaceutical innovation", RAND J. Econ. | https://doi.org/10.1111/1756-2171.12113 | A | Elasticity 0.23 |
| 39 | Pedrique et al. (2013), Lancet Global Health | https://doi.org/10.1016/s2214-109x(13)70078-0 | A | 37 of 850 |
| 40 | GAO-20-251 (2020), "Drug Development: FDA's Priority Review Voucher Programs" | https://www.gao.gov/products/gao-20-251 | Y (via fetch summary) | Little or no effect |
| 41 | Wells, Nguyen & Harbarth (2024), Humanities & Social Sciences Communications | https://www.nature.com/articles/s41599-024-03452-0 | Y | Antibiotic SME failures |
| 42 | Brunt, Lerner & Nicholas (2012), "Inducement Prizes and Innovation", J. Ind. Econ. | https://doi.org/10.1111/joie.12002 | A | Prize effects |
| 43 | Williams (2012), "Innovation Inducement Prizes", JPAM | https://doi.org/10.1002/pam.21638 | A | Evaluation gap |
| 44 | Bell, Chetty, Jaravel, Petkova & Van Reenen (2017), "Who Becomes an Inventor in America?", NBER w24062 | https://www.nber.org/papers/w24062 | A | 10x gap; exposure effects |
| 45 | Bell et al. (2019), "Do Tax Cuts Produce More Einsteins?", JEEA | https://doi.org/10.1093/jeea/jvz013 | A | Financial incentives limited |
| 46 | Arora, Belenzon, Patacconi & Suh (2019), "The Changing Structure of American Innovation" | https://doi.org/10.1086/705638 | A | Decline of corporate research |
| 47 | Van Reenen (2021), "Innovation and Human Capital Policy", NBER w28713 | https://doi.org/10.3386/w28713 | A | Supply-side case |
| 48 | CBO (2023) letter on drug development effects of the 2022 reconciliation act | https://www.cbo.gov/system/files/2023-12/59792-Letter.pdf | N (403) | 13 of 1,300 — unverified |
| 49 | NBER Digest, "Who Gains from Innovation?" | https://www.nber.org/digest/oct04/who-gains-innovation | N (403) | 2.2% — unverified |
