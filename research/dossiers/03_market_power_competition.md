# Dossier 03 — Market power, competition and entry

Question: has market power risen, does it break the link between private profit and social value, and which competition-policy designs have causal evidence of improving welfare?

Labels: [V1] primary source opened this session; [V1-abs] the paper's own abstract opened this session (via publisher/NBER/OpenAlex metadata) but not the full text; [V2] secondary source opened; [M] memory, unchecked; [INF] inference; [SPEC] speculation; [NORM] normative. Companion table: `/home/user/Scratch/research/data/03_market_power_competition_evidence.csv` (40 rows).

---

## 1. Bottom line

1. **The "economy-wide surge in market power" claim is not established; the "specific, identifiable pockets of harmful market power" claim is.** The headline markup result (aggregate US markup 21% -> 61% over marginal cost since 1980 [V1-abs, De Loecker-Eeckhout-Unger]) is not robust to treating SG&A as a variable cost (Traina [V1]), to letting output elasticities vary (Foster-Haltiwanger-Tuttle [V1-abs]), or to the choice of flexible input (Raval [V1-abs]). Basu's review concludes existing methods "cannot determine whether markups have been stable or whether they have risen modestly" [V1-abs]. [INF]
2. **Concentration rose nationally but not in the markets where consumers actually choose.** National/sectoral concentration is up (>75% of US industries, Grullon et al. [V1-abs]); at antitrust-relevant product-market level the *level* is high (44.4% of markets "highly concentrated") but the *trend* is down (median HHI 2,362 -> 2,045, 1994-2019; Benkard-Yurukoglu-Zhang [V1-abs]); local concentration fell (Rossi-Hansberg et al. [V1-abs]; Rinz [V1-abs]). The policy-relevant fact is the high level, not the trend. [INF]
3. **Where causal identification is clean, harm is concentrated in a tail of deals and sectors, not the average.** Average consumer-packaged-goods merger: price effect -0.6% to +1.0%, but SD 4.0-7.5 pp (Bhattacharya-Illanes-Stillerman [V1-abs]). Hospitals: close-proximity mergers raise prices >6% (Cooper et al. [V1-abs]); 20% of >1,000 hospital mergers 2002-2020 were predictably anticompetitive using the FTC's own screens, yet the FTC acted on 13 (Brot-Goldberg et al. [V1]).
4. **Merger review deters, and holes in it are exploited.** When the HSR filing threshold was raised in 2001, investigations of newly exempt deals fell to "almost zero" and competitor mergers "rise sharply" (Wollmann [V1-abs]); 5.3-7.4% of pharma acquisitions are "killer acquisitions" and they cluster just below HSR thresholds (Cunningham-Ederer-Ma [V1-abs]).
5. **Labour-market power is the better-evidenced half of the story.** "A growing consensus is that firms have some wage-setting power" (Card [V1-abs]); average manufacturing markdown 1.53, i.e. the worker receives 65 cents of the marginal dollar (Yeh-Macaluso-Hershbein [V1-abs]) — though this estimate inherits the production-approach problems in bullet 1 [INF].
6. **The cleanest "it worked" evidence in the whole strand is on noncompete bans.** Oregon's 2008 ban for hourly workers: +2-3% hourly wages (Lipsitz-Starr [V1-abs]). Hawaii's 2015 tech ban: +11% mobility, +4% new-hire wages (Balasubramanian et al. [V1-abs]). Stricter enforceability cuts citation-weighted patenting 16-19% over 10 years (Johnson-Lipsitz-Pei [V1-abs]). The federal rule nonetheless died: set aside by a Texas district court in 2024; the FTC voted 3-1 on 5 Sept 2025 to drop its appeals [V2, NPR opened; FTC page blocked].
7. **Antitrust enforcement has measurable real-economy benefits, on thinner evidence than one would like.** DOJ suits 1971-2018 "permanently increase employment by 5.4% and business formation by 4.1%" in targeted non-tradable industries (Babina et al. [V1-abs], working paper, DiD); cross-country evidence links competition policy to TFP growth (Buccirossi et al. [V1-abs]) and lower non-tradable margins (Besley et al. [V1-abs]).
8. **Common ownership: unresolved, not a basis for structural policy yet.** The airline result (Azar-Schmalz-Tecu [V1-abs]) was directly contradicted in the same journal (Dennis-Gerardi-Schenone [V1-abs]: the correlation "stems from the market share component ... not the ownership and control components").
9. **Regulation is itself a major source of entry barriers.** Occupational licensing costs ~12% of occupational surplus (Kleiner-Soltas [V1-abs]) and cuts labour supply 17-27% (Blair-Chung [V1-abs]); GDPR raised web-vendor concentration 17% in the short run (Johnson-Shriver-Goldberg [V1-abs]). Pro-competition design must audit the state's own rules, not only firms. [INF]
10. **Ex-ante platform regulation (EU DMA) has changed gatekeeper behaviour but has not yet demonstrably shifted market structure.** Choice screens raised Firefox usage 91% on iOS / 13% on Android (Akesson et al. [V1-abs], Mozilla data and co-authors), from a small base; the Commission's own April 2026 review says the DMA "has not yet achieved its full potential" and proposes no revision [V1, Commission Q&A].

---

## 2. Evidence: how the incentive structure succeeds or fails

### 2.1 Mechanism
Profit tracks social value when it is earned by lowering cost or raising quality under threat of entry. It decouples when profit is earned by (a) restricting output/raising price, (b) suppressing wages below marginal product, (c) acquiring or foreclosing rivals, or (d) capturing rules (licensing, compliance burdens) that keep entrants out. The empirical question is the relative size of the "good" channel (superstar reallocation) and the "bad" channels.

### 2.2 Aggregate markups

| Study | Data / method | Finding | Label |
|---|---|---|---|
| De Loecker, Eeckhout, Unger (QJE 2020) | US public firms 1955-2016; production approach, COGS as variable input | Aggregate markup "from 21% above marginal cost to 61% now"; median unchanged; rise driven by upper tail and reallocation; profit rate 1% -> 8% | [V1-abs] |
| Traina (Stigler WP 2018) | Same data; adds SG&A to variable cost | "public firm markups increased only modestly ... within historical variation"; "flat or even decreasing aggregate markup" after representativeness calibration | [V1] |
| Basu (JEP 2019) | Review | "Existing methods cannot determine whether markups have been stable or whether they have risen modestly" | [V1-abs] |
| Raval (REStud 2023) | 6 manufacturing datasets + a US retailer | Labour-based and materials-based markups are "negatively correlated ... and have opposite time trends" | [V1-abs] |
| Foster, Haltiwanger, Tuttle (NBER 2022) | US Census manufacturing plants | With flexible elasticities, "the measured increase in markups is substantially dampened, if not eliminated" | [V1-abs] |

Reading: the upper-tail/reallocation pattern is common ground (Autor et al. also predict "the aggregate markup will rise more than the typical firm's markup" [V1-abs]); the *magnitude* and whether it reflects market power or a shift toward fixed/intangible cost is not settled. [INF] De Ridder (AER 2024) offers a technology account: intangibles "reduce marginal costs and raise fixed costs", deterring entry and eventually lowering productivity growth [V1-abs] — i.e. rising measured markups can coexist with *lower* welfare without any antitrust violation.

Welfare stakes if the high estimates are right: Baqaee-Farhi estimate that eliminating markup-induced misallocation "would raise aggregate TFP by about 15%", but also that reallocation toward high-markup firms accounted for "about half of aggregate TFP growth" 1997-2015, and warn "these exact numbers should be interpreted with care" [V1-abs]. Edmond-Midrigan-Xu find the cost of markups is large, two-thirds from the aggregate markup acting as an output tax, and — importantly for design — that "size-dependent policies aimed at reducing concentration ... have the side effect of greatly increasing misallocation and reducing aggregate productivity", and entry subsidies barely move the aggregate markup [V1-abs].

### 2.3 Concentration

| Level of market | Trend | Source | Label |
|---|---|---|---|
| National industry (US) | Up: >75% of industries since late 1990s; higher margins, "no evidence for a significant increase in operational efficiency" | Grullon-Larkin-Michaely 2019 | [V1-abs] |
| National industry (US Census) | Up; concentrating industries "exhibit faster growth of productivity" | Autor et al. 2020 | [V1-abs] |
| Product market, antitrust-style definition (US, 1994-2019) | Level high (44.4% highly concentrated); trend down (median HHI 2,362 -> 2,045) | Benkard-Yurukoglu-Zhang (AEJ Micro 2026) | [V1-abs] |
| Local (US, NETS 1990-2014) | Down; top-firm plant entry lowers local concentration for >=7 years | Rossi-Hansberg-Sarte-Trachter 2021 | [V1-abs] |
| Local employment vs sales (Census 1992-2017) | Employment HHI -5% (would be +9% at fixed industry mix); local *sales* concentration rose | Autor-Patterson-Van Reenen 2023 | [V1-abs] |
| Europe and N. America 2000-2014 | Up 4-8 pp in average industry in *both* regions; ~3 of 4 industries | Bajgar et al. (OECD 2019) | [V1-abs] |

The NETS-based local result is disputed by the Census-based sales result, so "local concentration fell" holds for employment but not clearly for sales. [INF]

Covarrubias-Gutierrez-Philippon's timing claim — "efficient concentration" in the 1990s, "inefficient concentration ... increasing barriers to entry" after 2000, associated with "lower investment, higher prices and lower productivity growth" [V1-abs] — is the most useful synthesis but is correlational.

### 2.4 Dynamism
"The share of US employment accounted for by young firms has declined by almost 30 percent over the last 30 years" (Decker et al. 2014 [V1-abs]). Causes are not identified in that paper; candidates include demographics, intangibles (De Ridder) and entry barriers. The post-2020 surge in US business applications [M] complicates a monotone-decline story.

### 2.5 Mergers

| Setting | Identification | Effect | Label |
|---|---|---|---|
| 366 US hospital mergers 2007-11 | Event-study DiD, claims covering 28% of employer-insured | Prices "increased by over 6%" if <=5 miles apart; no effect >25 miles; monopoly hospitals 12% dearer than 4+ rival markets | [V1-abs] Cooper et al. |
| >1,000 US hospital mergers 2002-20 | FTC screens + DiD | 13 enforcement actions; 20% predictably anticompetitive; those raised prices >5%; only ~half were HSR-reportable | [V1] Brot-Goldberg et al. |
| Cross-market hospital mergers 1996-2012 | DiD | Within-state cross-market deals: +7-9% acquirer prices; out-of-state: none | [V1-abs] Dafny-Ho-Lee |
| Hospital-physician vertical integration | ML-identified events + insurer claims | Childbirth prices +3.3% (hospital), +15.1% (physician), no quality change | [V1-abs] NBER w34039 (2025) |
| Hospital mergers, labour side | Event-study | Wage growth slows only where concentration jump is large and skills industry-specific; attenuated by strong unions | [V1-abs] Prager-Schmitt |
| MillerCoors JV (2008) | Structural + DiD | Prices 6-8% above Nash-Bertrand counterfactual | [V1-abs] Miller-Weinberg |
| Comprehensive US CPG mergers | Event-study + enforcement model | Mean -0.6% to +1.0%; SD 4.0-7.5 pp; agencies act as if threshold were a 4.8-6.3% price rise | [V1-abs] Bhattacharya et al. |
| Pharma acquisitions | Overlap vs non-overlap projects | 5.3-7.4% killer acquisitions; bunching below HSR threshold | [V1-abs] Cunningham et al. |
| 2001 HSR threshold increase | DiD | Newly exempt: investigations ~zero, horizontal mergers up sharply | [V1-abs] Wollmann |

Kwoka's meta-analysis (average post-merger price increase ~7% across studied deals [M]) is contested: FTC economists Vita and Osinski identify "serious flaws in the size, construction, and composition of his sample, and in the statistical analysis" [V1-abs, rejoinder abstract]. Retrospective samples over-represent marginal, controversial deals, so they cannot be read as the average effect of all mergers. [INF]

### 2.6 Labour-market power
- Markdown 1.53 on average in US manufacturing; aggregate markdown fell late-1970s to early-2000s, "sharply increasing since" (Yeh et al. [V1-abs]).
- Going from 25th to 75th percentile of labour-market concentration is associated with posted wages 5% (OLS) to 17% (IV) lower (Azar-Marinescu-Steinbaum [V1-abs]) — vacancy-based concentration; the IV is a leave-one-out instrument open to common-shock critiques [M].
- But local labour concentration *declined* 1976-2015; counterfactually that raised earnings ~1% (Rinz [V1-abs]). So concentration is not the main source of monopsony power; search frictions and job differentiation are (Card: "many questions remain about the sources of that power" [V1-abs]). In six European countries wage elasticities to concentration are "relatively low", plausibly because sector bargaining sets wages [V1-abs, JHR 2024].

### 2.7 Contractual restraints: noncompetes
~18% of US labour-force participants bound, 38% ever; only 10% negotiate; about one-third are presented with the clause after accepting the offer; common even "in states where noncompetes are unenforceable" (Starr-Prescott-Bishara [V1-abs]). Enforceability lowers earnings and mobility, with spillovers across state borders and wider gender/racial gaps (Johnson-Lavetti-Lipsitz [V1-abs]).

### 2.8 State-created entry barriers
- Licensing: welfare loss 12% of occupational surplus, workers bear 70%, consumers 30%; consumers' higher willingness-to-pay offsets 80% of the price rise (so quality effects are real but insufficient) (Kleiner-Soltas [V1-abs]). Labour supply -17-27% (Blair-Chung [V1-abs]). State-specific exams: interstate migration 36% lower (Johnson-Kleiner WP [V1-abs]), though the published version says this "can only account for a small part of the overall decline" in migration [V1-abs].
- Compliance-cost regulation: GDPR cut vendor use 15% and raised vendor concentration 17% in the first week, favouring Google/Facebook-owned vendors; aggregate effects "dissipate by the end of 2018" (Johnson-Shriver-Goldberg [V1-abs]). GDPR cut profits of exposed tech firms 2.1%, with "the main burdens ... borne by smaller companies" (Economic Inquiry 2024 [V1-abs]).

---

## 3. Disconfirming evidence and competing explanations

1. **Superstar/technology explanation.** Concentration rose most where productivity grew fastest (Autor et al. [V1-abs]); national chains entering local markets lower local concentration (Rossi-Hansberg et al. [V1-abs]); intangibles and falling cost of serving adjacent markets explain rising sector concentration with falling product-market concentration (Benkard et al. [V1-abs]; OECD "Supersize me": rising concentration associated with intangibles, "rising markups and reduced churning amongst the top firms, but falling industry prices" [V1-abs]).
2. **Shapiro-Yurukoglu (2024) review**: the evidence "does not actually show a widespread decline in competition. Nor does it provide a basis for dramatic changes in antitrust policy"; changes "are likely to reflect competition in action"; they favour "targeted interventions" [V1-abs]. This is the strongest statement against the thesis and it comes from a former Obama-era DOJ chief economist, i.e. not an ideological opponent of enforcement [M for biography].
3. **Markup measurement** — section 2.2. Raval's test is a direct rejection of the method's identifying assumption, not just of one result.
4. **Average mergers are roughly price-neutral** in the one comprehensive (non-selected) sample (Bhattacharya et al.). The case for tougher enforcement rests on the tail and on screening accuracy, not on "mergers raise prices".
5. **Common ownership**: Dennis-Gerardi-Schenone (contradiction above); Backus-Conlon-Sinkinson show the rise is "driven primarily by the rise of indexing and diversification" [V1-abs]; Hemphill-Kahan find "most proposed mechanisms either lack significant empirical support or else are implausible" [V1-abs]. Azar's own later paper finds Big Three common ownership "associated with lower airline prices" [V1-abs].
6. **Europe is not a clean counter-example.** Philippon's "Great Reversal" thesis (EU markets became more competitive than US because supranational regulators are more independent; Gutierrez-Philippon [V1-abs]) sits awkwardly with OECD evidence that concentration rose by a similar 4-8 pp in Europe and North America 2000-2014 (Bajgar et al. [V1-abs]). And lower EU prices in telecoms/airlines [M] coexist with weaker EU productivity growth and scale [M]; competition intensity and dynamic performance are not the same thing. [INF] I could not open a quantitative published critique of Philippon's household-cost estimate (reported in press as ~$300/month per median household [V2 via search summary only, not opened]).
7. **Kill zones**: tech-giant entry effects on startup financing are "transitory"; "no evidence that the M&As conducted by tech giants deter entries" (HICSS 2024 [V1-abs]; low-tier venue). Killer acquisitions are documented in pharma; generalisation to digital is not established. [INF]
8. **Optimal policy may be more concentration, not less.** Boar-Midrigan (REStud 2024): with markups rising in market share, a utilitarian regulator's "optimal policy increases product market concentration" because subsidising large efficient producers raises wages [V1-abs]. Direct implication: targeting bigness per se is the wrong instrument.
9. **Babina et al. is a working paper** with a staggered-DiD design on DOJ cases that are not randomly assigned; sales effects are insignificant and price/quantity are not separately observed [V1-abs]. Treat 5.4%/4.1% as suggestive.

---

## 4. Institutional designs tried

| Design | Evidence | What worked / failed | Durability, gaming, distribution |
|---|---|---|---|
| **Pre-merger notification with size thresholds (US HSR)** | Wollmann; Cunningham et al.; Brot-Goldberg et al. | Notification deters; anything exempt is effectively unpoliced; ~half of anticompetitive hospital deals were sub-threshold | Firms bunch below thresholds [V1-abs]. Serial small acquisitions ("roll-ups") evade review [INF]. |
| **Case-by-case merger challenge under consumer-welfare standard** | Brot-Goldberg; Bhattacharya | Agencies behave as if tolerating expected price rises up to ~5-6% [V1-abs]; hospital enforcement ~1% of deals | Resource-constrained; litigation risk-averse; costs fall on insured patients and local workers (Prager-Schmitt). |
| **Conduct remedies / compulsory licensing (Bell 1956)** | Watzinger et al. | Lasting rise in follow-on innovation, "but only in markets outside the telecommunications sector" — foreclosure persisted where Bell stayed vertically integrated [V1-abs] | Supports structural over behavioural remedies where the incumbent retains the bottleneck [INF]. |
| **State noncompete bans (Oregon 2008 hourly; Hawaii 2015 tech; California long-standing)** | Lipsitz-Starr; Balasubramanian; Johnson et al. | Wages, mobility, patenting all improve | Firms keep using unenforceable clauses (Starr et al.: common where unenforceable) — in-terrorem effect; substitution to NDAs/non-solicits/training-repayment clauses [M]. |
| **Federal noncompete ban by agency rule (FTC, April 2024)** | Legal record | Failed: set aside nationwide by N.D. Tex. (Ryan LLC v. FTC, Aug 2024 [M for date]); FTC dismissed appeals Sept 2025 after 3-1 party-line vote [V2] | Lesson: strong evidence did not confer durability; rulemaking authority and a change of administration were decisive. State statutes (e.g. Minnesota 2023 [M]) have proved more durable. |
| **Occupational licensing reform: universal recognition (Arizona 2019 and ~20+ states [M])** | Only think-tank projections and descriptive counts found (8,000+ licences issued in AZ) [V2 via search summary] | Plausible (Johnson-Kleiner: national exams remove the migration penalty [V1-abs]) but I found no peer-reviewed causal estimate this session | Incumbent boards resist; reform is politically cheap when framed around military spouses/migration [M]. |
| **EU supranational competition authority (DG COMP)** | Gutierrez-Philippon | More independent than any national regulator; weaker-institution members benefit most [V1-abs] | Independence from national champions is the mechanism; current "competitiveness" push to relax merger control tests its durability [M]. |
| **EU DMA (ex-ante obligations on gatekeepers; in force March 2024 [M])** | Akesson et al.; Commission review; fines | Choice screens move rival usage (+91% iOS Firefox) [V1-abs]; first non-compliance fines 23 April 2025: Apple EUR 500m (anti-steering), Meta EUR 200m (consent-or-pay) [V1, Commission press release IP/25/1085] | Fines ~0.1% of revenue vs 10% cap [V2 via search summary]; "gatekeepers deploying measures to sidestep" obligations [V2]; review notes friction with data-protection and security law [V2]; feature delays in EU [M]. Share effects on dominant products small (<1-2.5 pp per one draft study [V2 via search summary, not opened]). |
| **Privacy regulation as de facto competition policy (GDPR)** | Johnson et al.; Economic Inquiry 2024 | Backfired on competition in the short run: concentration +17%, burden on small firms | Fixed compliance costs are regressive in firm size — a general design hazard. |
| **Broad national antitrust regimes (cross-country)** | Buccirossi et al.; Besley et al. | Stronger regimes -> higher TFP growth, lower non-tradable margins; effect stronger "with good legal systems" [V1-abs] | Index-based, cross-country: identification weaker than single-policy studies. |
| **Common-ownership limits (proposed, not enacted)** | Section 3 | No adoption; evidence contested | Would raise the cost of index investing for households on disputed evidence [INF]. |

---

## 5. Design implications and candidate improvements

1. **Close the notification gap rather than rewrite the substantive standard.** Evidence (Wollmann, Cunningham, Brot-Goldberg) says harm concentrates where deals are unreviewed. Candidates: sector-specific lower thresholds for hospitals, physician practices, pharma pipeline overlaps; cumulative-acquisition (roll-up) triggers; transaction-value tests. Tradeoff: filing burden and agency load ("significantly greater agency burden", Bhattacharya [V1-abs]). Would change my mind: evidence that sub-threshold deals in other sectors are as benign as the CPG average. [INF/NORM]
2. **Target the tail with better screens, not the mean with presumptions against size.** Mean CPG merger effect ~0 with SD 4-7.5 pp; the FTC's existing hospital screens already flag the harmful 20%. Tightening the implicit ~5-6% tolerated price rise yields price gains "with minimal impacts on blocked price-decreasing mergers" [V1-abs]. Size caps or blanket deconcentration risk the Edmond-Midrigan-Xu / Boar-Midrigan misallocation cost. [INF]
3. **Ban or sharply limit noncompetes by statute, with a wage floor and notice rule.** Strongest causal support in this strand. Statute (state or federal) rather than agency rule, given the FTC outcome. Because clauses persist where unenforceable, pair with penalties for including void clauses and mandatory disclosure before offer acceptance (late-notice clauses are associated with the worst outcomes [V1-abs]). Tradeoff: possible under-investment in training/trade-secret protection; the patenting evidence suggests the net effect on innovation is positive. Would change my mind: credible evidence that bans reduced firm-sponsored training or R&D enough to offset the 16-19% patenting effect. [INF/NORM]
4. **Treat labour-market effects as a first-class merger criterion and attack monopsony through frictions, not only concentration.** Since local labour concentration has fallen while markdowns appear to have risen, tools aimed at outside options (noncompete bans, pay transparency, licence portability, no-poach enforcement) are better matched than HHI screens alone. [INF]
5. **Institute a standing "competition audit" of public rules.** Licensing (12% surplus loss) and fixed-cost compliance regimes (GDPR) are entry barriers the state itself creates. Candidates: sunset/review of licences against less-restrictive alternatives (certification, registration); default interstate recognition; size-graduated compliance obligations; mandatory competition-impact statements for new regulation. Tradeoff: graduated obligations create bunching below thresholds; quality/safety risk in genuinely hazardous occupations (Kleiner-Soltas find welfare effects "more favourable in occupations in which licensing is more common"). [INF/NORM]
6. **Prefer structural or access remedies where the incumbent keeps the bottleneck.** Bell 1956: licensing spurred innovation everywhere except where Bell remained vertically integrated. For platforms this argues for interoperability/data-portability obligations with real penalties; DMA fines at ~0.1% of revenue are unlikely to bind. Tradeoff: degraded product integration and security; EU users may get features later. Would change my mind: 3-5 year evidence that DMA obligations shifted entry, prices (e.g. app commissions) or innovation — currently absent. [INF/SPEC]
7. **Insulate enforcers and fund them by caseload.** Gutierrez-Philippon's mechanism is regulator independence; Brot-Goldberg et al. point to under-resourcing. Candidates: filing-fee-indexed budgets; multi-year appropriations; supranational or multi-state delegation. Tradeoff: independence reduces democratic control and can entrench a doctrine that turns out wrong. [NORM]
8. **Do not act on common ownership yet; fund the decisive test.** A pre-registered replication across several industries with exogenous ownership shocks (index reconstitutions) would resolve it. [NORM]
9. **Build measurement infrastructure (novel).** The central disputes exist because price and quantity are rarely observed economy-wide. A public, antitrust-grade product-market concentration and price panel (as Benkard et al. built privately) plus routine, pre-specified retrospectives on a *random* sample of cleared mergers would fix the selection problem that undermines Kwoka-style meta-analysis. [NORM/SPEC]

---

## 6. Open questions / not verified

- FTC primary pages (2024 final-rule release; Sept 2025 vacatur release) returned errors/blocks; the rule's fate is [V2] (NPR article opened; law-firm summaries via search). The FTC's own estimated earnings gains from the rule were not verified.
- Kwoka's headline numbers are [M]; only the Vita rejoinder abstract was opened.
- Azar-Schmalz-Tecu's fare magnitude (3-7% [M]) not verified beyond the abstract's qualitative statement.
- Akesson et al.: the NBER page (revision dated Nov 2026) abstract says +91%/+13%; Mozilla's May 2026 blog cites +113%/+12% at 15 months for what appears to be the same study. I did not reconcile the versions. Data and two co-authors are Mozilla's.
- No peer-reviewed causal evaluation of universal licence recognition was found.
- No causal evidence yet on DMA effects on prices, entry or innovation; claimed negative side-effects (feature delays, hotel direct-booking losses) were not verified this session.
- Philippon's household-cost estimate and published quantitative critiques of the EU-vs-US comparison were not opened.
- Whether post-2000 "bad concentration" (Covarrubias et al.) is causal remains open; whether the post-2020 business-formation surge reverses the dynamism decline is [M]/unverified.
- Minnesota's 2023 ban, the 2023 Merger Guidelines' status, and the 2025 HSR form changes are [M].
- Dropped: detailed treatment of digital "kill zones" (thin, low-quality evidence), Gutierrez-Philippon investment-gap literature (belongs to another strand), and cartel/leniency policy (no time to verify primaries).

---

## 7. Sources

Opened = abstract or full text retrieved this session. "abs" = abstract only (publisher/NBER/OpenAlex metadata).

| # | Citation | URL | Opened | Supports |
|---|---|---|---|---|
| 1 | De Loecker, Eeckhout, Unger (2020) QJE 135(2) | https://doi.org/10.1093/qje/qjz041 | abs | Markup 21%->61% |
| 2 | Traina (2018) Stigler Center WP 17 | https://research.chicagobooth.edu/-/media/research/stigler/pdfs/workingpapers/17isaggregatemarketpowerincreasing.pdf | PDF p.1 | SG&A critique |
| 3 | Basu (2019) JEP 33(3) | https://doi.org/10.1257/jep.33.3.3 | abs | Markup methods inconclusive |
| 4 | Raval (2023) REStud | https://doi.org/10.1093/restud/rdad002 | abs | Production approach fails overidentification |
| 5 | Foster, Haltiwanger, Tuttle (2022) NBER w30491 | https://doi.org/10.3386/w30491 | abs | Markup rise dampened |
| 6 | De Ridder (2024) AER | https://doi.org/10.1257/aer.20201079 | abs | Intangibles explanation |
| 7 | Baqaee, Farhi (2020) QJE | https://doi.org/10.1093/qje/qjz030 | abs | 15% TFP misallocation |
| 8 | Edmond, Midrigan, Xu (NBER w24800) | https://doi.org/10.3386/w24800 | abs | Size-dependent policy backfires |
| 9 | Boar, Midrigan (2024) REStud | https://doi.org/10.1093/restud/rdae103 | abs | Optimal policy raises concentration |
| 10 | Grullon, Larkin, Michaely (2019) RoF | https://doi.org/10.1093/rof/rfz007 | abs | >75% industries more concentrated |
| 11 | Autor, Dorn, Katz, Patterson, Van Reenen (2020) QJE | https://doi.org/10.1093/qje/qjaa004 | abs | Superstar firms |
| 12 | Rossi-Hansberg, Sarte, Trachter (2021) NBER Macro Annual | https://doi.org/10.1086/712317 | abs | Local concentration falling |
| 13 | Benkard, Yurukoglu, Zhang (2026) AEJ Micro / NBER w28745 | https://doi.org/10.1257/mic.20240258 | abs | Product-market HHI high but falling |
| 14 | Autor, Patterson, Van Reenen (2023) NBER w31130 | https://doi.org/10.3386/w31130 | abs | Local employment vs sales concentration |
| 15 | Covarrubias, Gutierrez, Philippon (2019) NBER w25983 | https://doi.org/10.3386/w25983 | abs | Good -> bad concentration |
| 16 | Bajgar et al. (2019) OECD | https://doi.org/10.1787/2ff98246-en | abs | Concentration up in Europe too |
| 17 | Bajgar, Criscuolo, Timmis (2021) OECD "Supersize me" | https://doi.org/10.1787/ce813aa5-en | abs | Intangibles, falling prices |
| 18 | Shapiro, Yurukoglu (2024) NBER w32762 | https://doi.org/10.3386/w32762 | abs | No widespread decline in competition |
| 19 | Decker, Haltiwanger, Jarmin, Miranda (2014) JEP | https://doi.org/10.1257/jep.28.3.3 | abs | Young-firm share -30% |
| 20 | Cooper, Craig, Gaynor, Van Reenen (2019) QJE | https://doi.org/10.1093/qje/qjy020 | abs | Hospital mergers +6% |
| 21 | Brot-Goldberg, Cooper, Craig, Klarnet (2024) AER:Insights 6(4) | https://economics.yale.edu/sites/default/files/2024-12/brot-et-al-2024-is-there-too-little-antitrust-enforcement-in-the-us-hospital-sector.pdf | PDF p.1 | 13 of >1,000; 20% predictable |
| 22 | Dafny, Ho, Lee (2019) RAND | https://doi.org/10.1111/1756-2171.12270 | abs | Cross-market +7-9% |
| 23 | NBER w34039 (2025) hospital-physician integration | https://doi.org/10.3386/w34039 | abs | +3.3%/+15.1% |
| 24 | Prager, Schmitt (2021) AER | https://doi.org/10.1257/aer.20190690 | abs | Merger wage effects |
| 25 | Miller, Weinberg (2017) Econometrica | https://doi.org/10.3982/ECTA13333 | abs | MillerCoors 6-8% |
| 26 | Bhattacharya, Illanes, Stillerman (NBER w31123; AER 2026) | https://www.nber.org/papers/w31123 | abs (NBER page) | Mean ~0, SD 4-7.5pp |
| 27 | Cunningham, Ederer, Ma (2021) JPE | https://doi.org/10.1086/712506 | abs | Killer acquisitions 5.3-7.4% |
| 28 | Wollmann (2019) AER:Insights | https://doi.org/10.1257/aeri.20180137 | abs | Stealth consolidation |
| 29 | Vita (2018) rejoinder to Kwoka, Research in Law & Economics 28 | https://doi.org/10.1108/s0193-589520180000028010 | abs | Critique of Kwoka |
| 30 | Azar, Schmalz, Tecu (2018) JF | https://doi.org/10.1111/jofi.12698 | abs | Common ownership raises fares |
| 31 | Dennis, Gerardi, Schenone (2022) JF | https://doi.org/10.1111/jofi.13176 | abs | Contradiction |
| 32 | Backus, Conlon, Sinkinson (2021) AEJ Micro | https://doi.org/10.1257/mic.20190389 | abs | Indexing drives common ownership |
| 33 | Hemphill, Kahan (2018) ECGI | https://www.ecgi.global/sites/default/files/working_papers/documents/hemphillkahanfinal.pdf | abs | Mechanisms implausible |
| 34 | Yeh, Macaluso, Hershbein (2022) AER | https://doi.org/10.1257/aer.20200025 | abs | Markdown 1.53 |
| 35 | Card (2022) AER | https://doi.org/10.1257/aer.112.4.1075 | abs | Consensus on wage-setting power |
| 36 | Azar, Marinescu, Steinbaum (2022) JHR | https://doi.org/10.3368/jhr.monopsony.1218-9914R1 | abs | Concentration and posted wages |
| 37 | Rinz (2022) JHR | https://doi.org/10.3368/jhr.monopsony.0219-10025r1 | abs | Local concentration declined |
| 38 | Labor Market Concentration, Wages and Job Security in Europe (2024) JHR | https://doi.org/10.3368/jhr.0223-12757r1 | abs | Low EU wage elasticities |
| 39 | Lipsitz, Starr (2022) Management Science | https://doi.org/10.1287/mnsc.2020.3918 | abs | Oregon +2-3% |
| 40 | Balasubramanian et al. (2022) JHR | https://doi.org/10.3368/jhr.monopsony.1218-9931r1 | abs | Hawaii +11%/+4% |
| 41 | Johnson, Lipsitz, Pei (2023) NBER w31487 | https://doi.org/10.3386/w31487 | abs | Patents -16-19% |
| 42 | Johnson, Lavetti, Lipsitz (2023) NBER w31929 | https://www.nber.org/papers/w31929 | abs (NBER page) | Enforceability lowers earnings; spillovers |
| 43 | Starr, Prescott, Bishara (2021) JLE | https://doi.org/10.1086/712206 | abs | 18% bound |
| 44 | NPR, 5 Sept 2025, FTC abandoning noncompete ban | https://www.npr.org/2025/09/05/nx-s1-5528937/ftc-noncompete-ban-trump | yes | Rule's fate |
| 45 | FTC press release, Sept 2025 (accede to vacatur) | https://www.ftc.gov/news-events/news/press-releases/2025/09/federal-trade-commission-files-accede-vacatur-non-compete-clause-rule | NO (blocked) | Rule's fate |
| 46 | Kleiner, Soltas (2023) REStud | https://doi.org/10.1093/restud/rdad015 | abs | Licensing 12% loss |
| 47 | Blair, Chung (2018) NBER w25262 | https://doi.org/10.3386/w25262 | abs | Labour supply -17-27% |
| 48 | Johnson, Kleiner (2020) AEJ:Policy / NBER w24107 | https://doi.org/10.1257/pol.20170704 | abs | Migration -36% |
| 49 | Babina, Barkai, Jeffers, Karger, Volkova (2023) NBER w31597 | https://doi.org/10.3386/w31597 | abs | Enforcement +5.4% employment |
| 50 | Buccirossi et al. (2013) REStat | https://doi.org/10.1162/REST_a_00304 | abs | Competition policy -> TFP |
| 51 | Besley, Fontana, Limodio (2021) AER:Insights | https://ideas.repec.org/a/aea/aerins/v3y2021i2p251-65.html | abs | Antitrust -> lower margins |
| 52 | Watzinger et al. (2020) AEJ:Policy | https://doi.org/10.1257/pol.20190086 | abs | Bell consent decree |
| 53 | Gutierrez, Philippon (2018/2023) NBER w24700 / JEEA | https://doi.org/10.1093/jeea/jvac071 | abs | EU regulator independence |
| 54 | Akesson et al. (2026) NBER w35112 | https://www.nber.org/papers/w35112 | abs (NBER page) | DMA choice screens |
| 55 | Mozilla blog, 11 May 2026 | https://blog.mozilla.org/netpolicy/2026/05/11/six-million-selections-later-how-the-dma-is-giving-people-browser-choice/ | yes | 113%/12% version; interested party |
| 56 | European Commission press release IP/25/1085, 23 April 2025 | https://ec.europa.eu/commission/presscorner/detail/en/ip_25_1085 | yes (API text) | Apple EUR 500m, Meta EUR 200m |
| 57 | European Commission, DMA review Q&A (2026) | https://digital-markets-act.ec.europa.eu/about-dma/dma-review-qa_en | yes | "not yet achieved its full potential" |
| 58 | Johnson, Shriver, Goldberg (2023) Management Science 69(10) | https://econpapers.repec.org/RePEc:inm:ormnsc:v:69:y:2023:i:10:p:5695-5721 | abs | GDPR concentration +17% |
| 59 | Privacy regulation and firm performance (2024) Economic Inquiry | https://doi.org/10.1111/ecin.13213 | abs | GDPR burden on small firms |
| 60 | Tech Giants and New Entry Threats (2024) HICSS | https://doi.org/10.24251/hicss.2024.494 | abs | Kill-zone effects transitory |
