# Fact-check of Dossier 01 — Innovation incentives: private vs social returns

Checked 2026-12-21 against public sources only. Dossier: `/home/user/Scratch/research/dossiers/01_innovation_returns.md`.
Labels: [V1] primary source opened this session; [V2] secondary source opened; [M] memory, unchecked; [INF] inference; [NORM] judgment.

## Summary

- No listed number was wrong against the source the dossier cited. All ten listed claims reproduce.
- Three substantive problems were found:
  1. **Outdated number.** Fieldhouse & Mertens: the dossier's "150 to 300 percent" and "about one quarter" of TFP growth are from a superseded draft. The revised and published version says 140 to 210 percent and one-fifth.
  2. **Misattributed mechanism.** Budish, Roin & Williams: the published AER text attributes the 890,000 life-years to "longer commercialization lags" and says the paper does not separate the patent-term channel from corporate short-termism. The dossier attributes the whole loss to fixed patent terms and builds a patent-clock recommendation on it.
  3. **Headline rests on the non-instrumented estimate.** Bloom, Schankerman & Van Reenen: the 55% / 20.7% figures come from the row that treats R&D as exogenous. The tax-credit-instrumented row of the same table gives 59.4% / 39.3% (ratio 1.5, gap 20.1 pp). The dossier's table lists the IV as the method beside the non-IV numbers.
- Several claims need caveats the dossier omitted (Lucking et al., Howell Phase II, the AMC, Kyle & McGahan), and several pieces of counterevidence were missing (listed at the end).

## Listed claims

### 1. Bloom, Schankerman & Van Reenen (2013): social 55%, private 20.7%, gap 34.3 pp; larger firms have a larger gap
**Verdict: confirmed with caveat.**
Source opened: https://cep.lse.ac.uk/pubs/download/dp0675.pdf (CEP DP 675, revised December 2012), text and Table 9. [V1]

- "we find that the gross social returns are estimated at 55% and the gross private returns at 20.7%, again indicating a substantial divergence between social and private returns of 34.3 percentage points."
- Period: "a panel of U.S. firms over the period 1981-2001"; data are Compustat 1980–2001.
- Table 9 size splits (private / social / wedge): largest quartile 21.1 / 67.1 / 46.0; second 20.5 / 55.0 / 34.5; third 20.7 / 50.8 / 30.1; smallest 20.6 / 47.3 / 26.6. "larger firms have a larger gap between social and private returns."

Caveats the dossier omitted:
- Table 9 row 3 ("Jaffe, IV", using the tax-credit instruments) gives private 39.3%, social 59.4%, wedge 20.1 pp. The authors: "Row 3 shows the IV results which shows the smallest gap between private and social returns, but even here social returns are almost twice as big as private returns." The dossier's table pairs the IV method with the non-IV numbers. The causally identified ratio is about 1.5, not 2.7. [V1]
- Row 2 (Mahalanobis distance) gives 27.6 / 73.7 / 46.1, so the range across the authors' own specifications is a ratio of 1.5 to 2.7. [V1]
- Private returns are flat across size quartiles (20.5–21.1%); the size gradient comes entirely from the social return. [V1]
- On small firms the authors say: "Our Compustat sample has very few observations from small firms and thus is not informative on this issue." The smallest quartile has a median of 370 employees. The dossier's bottom-line point 2 ("undercuts the common practice of giving small firms more generous R&D tax credits") is stronger than the authors' "suggests a reconsideration", and they flag capital-market imperfections as a separate reason to favour small or young firms. [V1]
- Returns are gross of depreciation. [V1]

### 2. Lucking, Bloom & Van Reenen (2018): ratio of social to private returns rose from 3 to 4
**Verdict: confirmed with caveat.**
Sources opened: NBER w24622 abstract page; full text as CEP DP 1548, https://cep.lse.ac.uk/pubs/download/dp1548.pdf. [V1]

- Abstract: "there does seem to have been some increase in the wedge between marginal social returns to R&D and marginal private returns with the ratio of marginal social to private returns increasing to a factor of 4 from 3."
- Full text: marginal social return 57.7%, marginal private return 13.6% (ratio 4.2 by my division), against BSV's 55.0% and 20.7% (ratio 2.66, which the authors round to 3).

Caveats:
- The social return did not rise in any meaningful way (57.7% vs 55.0%). The ratio rose because the estimated private return fell: "we find a similar marginal social return (57.7% versus 55.0%) and a smaller private return (13.6% versus 20.7%). The smaller private return is due to a smaller output elasticity with respect to R&D capital". Dossier bottom line 1 ("has, if anything, widened") is accurate as a ratio but reads as growing spillovers; the abstract itself says spillover magnitude was "broadly similar". [V1]
- The 2018 figures use the simple symmetric formula evaluated at the median output-to-R&D-stock ratio, not the full Table 9 method, so the comparison of 4 with 3 is not like for like. [V1; INF for the comparability point]

### 3. Jones & Summers (2020): $13.3 baseline, $4.9 with 20-year delay, about $5 conservative; average not causal
**Verdict: confirmed.**
Source opened: author-hosted NBER w27863 PDF (Kellogg URL in the dossier). [V1]

- "$1 of R&D investment today produces, on average, a $13.3 benefit" (g = 1.8%, R&D share 2.7%, discount rate 5%).
- "Even taking a very conservative 20-year average delay ... one would still see a $4.9 present value benefit for each $1 spent"; internal social rate of return falls to 11%.
- "a conservative estimate of the average social gains is about $5 in benefit per $1 invested."
- "Our calculations throughout are explicitly about the average return."

Caveat: the paper does give calibrated marginal returns (Section IV, Table 7): marginal benefit-cost ratios from 3.7 to 11.4 depending on the intertemporal spillover parameter. These are model calibrations, not causal estimates, so the dossier's characterisation holds, but "not the marginal dollar" should note the authors argue marginal returns are also high. [V1]

### 4. Bloom, Jones, Van Reenen & Webb (2020): 23x effort, 41x productivity decline, 18x for Moore's Law
**Verdict: confirmed.**
Source opened: https://web.stanford.edu/~chadj/IdeaPF.pdf. [V1]

- "research effort has risen by a factor of 23"; research productivity fell "by a factor of 41 (or at an average growth rate of −5.1 percent per year)".
- Moore's Law: researchers required are "more than 18 times larger than the number required in the early 1970s"; productivity fell at 6.8 percent per year.

Caveats: research effort is R&D spending deflated by the high-skilled wage, not a headcount. The result is disputed; see "Omitted counterevidence" (Fort et al. 2026; Alston & Pardey 2026).

### 5. Bloom, Van Reenen & Williams (2019, JEP) Table 2 and the tax-price elasticity
**Verdict: confirmed.**
Source opened: https://researchonline.lse.ac.uk/id/eprint/105018/1/Ffff.pdf. [V1]

- Table 2: R&D tax credits High / High; skilled immigration High / High; patent box Medium / Medium, net benefit "Negative"; mission-oriented policies Low / Low. Direct R&D grants are Medium / Medium.
- "a 10 percent fall in the tax price of R&D results in at least a 10 percent increase in R&D in the long run; that is, the absolute elasticity of R&D capital with respect to its tax-adjusted user cost is unity or greater."
- Table note: "This is our highly subjective reading of the evidence." The dossier says this.

Caveat: dossier bottom line 5 says "R&D tax credits and direct public funding have the strongest causal evidence base". The table rates direct grants only Medium / Medium; the High / High pair is tax credits and skilled immigration. [V1]

### 6. Howell (2017, AER): Phase I doubles VC probability; Phase II no measurable effect
**Verdict: confirmed with caveat.**
Sources opened: published abstract (EconPapers URL in the dossier) [V1]; Howell's job-market draft of the same paper, https://www.suomenpankki.fi/globalassets/en/research/seminars-and-conferences/conferences-and-workshops/documents/bofcepr2014/howell_innovation_finance_jmp_oct14.pdf [V1, draft not the published text]; Howell's own summary in the NBER Reporter 2022 no. 4, https://www.nber.org/reporter/2022number4/mechanisms-and-impacts-innovation-policy [V1 for the author's description]. The published AER full text was not opened (paywalled).

- Abstract: "An early-stage award approximately doubles the probability that a firm receives subsequent venture capital and has large, positive impacts on patenting and revenue."
- Draft: "increase the probability that a firm receives subsequent venture capital from 10 to 19 percent". So "doubles" is about 9 percentage points on a 10% base.
- Phase II, author's summary: "This larger grant had no measurable effect, except for a small positive effect on citation-weighted patents."
- Phase II, draft: "if a Phase 2 effect exists, it is tiny or negative (the estimates are imprecise)."

Caveats the dossier omitted:
- The Phase II null is imprecise, not a tight zero. [V1, draft]
- Selection: "Almost 40 percent of Phase 1 winners did not apply to Phase 2, and these were disproportionately VC recipients", which Howell attributes to Phase II eligibility rules (no change of business strategy; no more than 50% investor ownership). The Phase II result is therefore about the adversely selected firms that still apply under those rules. It is not evidence that large, later-stage grants are ineffective in general. [V1]
- One agency (DOE), energy technologies.
- Contrary evidence on larger grants exists and was omitted: Santoleri et al. (2024), below.

### 7. Pneumococcal AMC: Kremer, Levin & Snyder numbers vs. Gavi's second evaluation
**Verdict: confirmed with caveat.**
Sources opened: NBER w26775 abstract page [V1]; Gavi evaluation summary page, https://www.gavi.org/our-impact/evaluation-studies/pcv-amc-pilot-2nd-outcomes-impact [V1]; a draft of Kremer, Levin & Snyder, "Designing Advance Market Commitments for New Vaccines", https://www.aeaweb.org/conference/2020/preliminary/paper/eFKthkYk [V1, marked preliminary]. The full Dalberg report and the full text of w26775 were not opened.

- Kremer et al.: "donors committed $1.5 billion ... Three vaccines have been developed and more than 150 million children immunized, saving an estimated 700,000 lives."
- Gavi/Dalberg: "The evaluation did not find evidence that the PCV AMC pilot accelerated new product R&D amongst those in the pipeline, despite one new TPP-compliant PCV product coming to market during the PCV AMC pilot."

Caveats:
- The 700,000 figure is the estimated mortality effect of the vaccine rollout. The abstract does not claim the AMC caused it, and the dossier is right to treat its $2,100-per-life division as non-causal. The Gavi evaluation adds: "it is plausible demand for PCV would have been high without an AMC". [V1]
- The authors disclose that they "were members of the Economic Expert Group that helped to design the pilot". They are assessing their own design. [V1]
- By the designers' own account the AMC was aimed at a technologically close product: "Several firms had a second-generation vaccine ... in late-stage clinical trials", and for such products "most of the required R&D investment has already been sunk", so the target becomes capacity. A null on R&D acceleration is therefore weak evidence against pull funding for early-stage R&D; the pilot was not a test of that. The dossier's bottom line 7 ("Pull mechanisms have a weaker empirical record than their reputation") over-generalises from one late-stage case. [V1 for quotes; INF for the conclusion]
- The Gavi page also reports the AMC "was relatively ineffective at driving price competition" and that it "was very successful at driving presentation innovation" (multi-dose vials). The designers' draft records the rent critique: "critics have contended that actual costs turned out to be much lower than the operating estimates, charging that the program gave away too much rent to firms". [V1]
- The evaluation's counterfactual is uptake of three other Gavi vaccines plus 71 interviews. It is a theory-based evaluation, not causal identification. [V1]

### 8. Budish, Roin & Williams: 890,000 life-years, $89bn, CI $7bn–$172bn, "rough at best"
**Verdict: confirmed with caveat (numbers right; attribution wrong in the dossier).**
Sources opened: conference draft (URL in the dossier) [V1]; published AER version via PubMed Central, PMC4557975 (efetch XML) [V1].

- All numbers match in both versions: "around 890,000 lost life-years"; "$89 billion, with a 95 percent confidence interval that ranges from $7 billion to $172 billion"; "this life-lost estimate is rough at best". Valuation is $100,000 per life-year. The published text also gives a net present value of $2.2 trillion (CI $170 billion to $4.2 trillion).
- Correction to the dossier's open-questions note: the published text does state these numbers. Only the published abstract omits them.

The attribution changed between draft and publication:
- Draft: "the fixed patent term distortion resulted in around 890,000 lost life-years".
- Published: "longer commercialization lags generated around 890,000 lost life-years".
- Published: "Given that our empirical work does not quantify the relative importance of corporate short-termism and patents, our analysis of patent reforms as a policy lever should be considered suggestive rather than conclusive."
- Published: "While surrogate endpoints and targeted R&D subsidies would address the distortion regardless of the source, the patent design change only addresses the fixed patent term distortion."

Consequence: dossier bottom line 8 ("fixed patent terms penalise long trials (890,000 life-years lost ...)"), section 2.5 and design implication 3 ("Fix the patent clock ... or starting exclusivity at approval. Near-zero fiscal cost against an estimated $89bn per cohort") credit the full loss to the patent term. The published paper supports surrogate endpoints and targeted subsidies as robust to the mechanism, and only tentatively supports patent-clock reform. The counterfactual is also an extrapolation from haematologic cancers (where surrogate endpoints are accepted) to all other cancers. [V1; INF for the consequence]

### 9. Galasso & Schankerman (+50% citations after invalidation) vs. Farre-Mensa, Hegde & Ljungqvist (+55% employment, +80% sales growth)
**Verdict: confirmed with caveat.**
Sources opened: NBER w20269 abstract page [V1]; Farre-Mensa et al. abstract via OpenAlex record for doi 10.1111/jofi.12867 [V1, abstract only].

- Galasso & Schankerman: "Patent invalidation leads to a 50 percent increase in citations to the focal patent, on average ... Patent rights block downstream innovation in computers, electronics and medical instruments, but not in drugs, chemicals or mechanical technologies. Moreover, the effect is entirely driven by invalidation of patents owned by large patentees that triggers more follow-on innovation by small firms."
- Farre-Mensa et al.: "startups that win the patent 'lottery' by drawing lenient examiners have, on average, 55% higher employment growth and 80% higher sales growth five years later."

Caveats:
- Galasso & Schankerman's sample is patents litigated to the Federal Circuit, a small and highly selected set of valuable, contested patents. The estimate is a local effect for those. Outcome is citations, a proxy for follow-on innovation. [V1 for the setting; INF for external validity]
- A larger-sample study at the European Patent Office finds a smaller average effect with a different pattern: "patent invalidation increases follow-on innovation, measured in citations, by 16% on average", U-shaped in the value of the original invention (Gaessler, Harhoff, Sorg & von Graevenitz, Management Science 2024, doi 10.1287/mnsc.2019.02294). [V1, abstract]
- Examiner-leniency designs (Farre-Mensa et al.; Sampat & Williams) assume quasi-random assignment. Righi & Simcoe (Research Policy 2019; NBER w23913) report that examiners specialise in technologies and that specialised examiners grant less, which they argue weakens that assumption. I read this only through a search summary; the OpenAlex record has no abstract. [V2]
- The two findings are not in tension, as the dossier's "by contrast" implies. One is the private value of a first patent to a startup; the other is the effect of a patent on other firms' follow-on work. [INF]

### 10. Bell, Chetty, Jaravel, Petkova & Van Reenen: 1.2 million inventors; 10x gap; causal, class-specific exposure effects
**Verdict: confirmed with caveat.**
Sources opened: NBER w24062 abstract page [V1]; full text, https://opportunityinsights.org/wp-content/uploads/2018/03/inventors_paper.pdf [V1].

- "Children born to parents in the top 1% of the income distribution are ten times as likely to become inventors as those born to families with below-median income."
- "exposure to innovation during childhood has significant causal effects on children's propensities to become inventors. Growing up in a neighborhood or family with a high innovation rate in a specific technology class leads to a higher probability of patenting in exactly the same technology class."
- The dossier's [M] claim is verified: "if women, minorities, and children from lower-income families were to invent at the same rate as white men from high-income (top-quintile) families, the total number of inventors in the economy would quadruple." Note it is the number of inventors, not "innovation", and it is an accounting counterfactual.

Caveats:
- "Causal" rests on an over-identification argument (class- and gender-specificity of transmission, plus movers), not on an experiment. No intervention is evaluated. The dossier says this in bottom line 9. [V1]
- Omitted contrary evidence: Aghion, Akcigit, Hyytinen & Toivanen (NBER w24110), Finnish register data with IQ: "the estimated impact of parental income is greatly diminished once parental education and the individual's IQ are controlled for", although parental income still matters and an IQ × father-income interaction "suggests a misallocation of talents". The US 10x raw gap is therefore not a measure of lost talent on its own. [V1, abstract]

## Additional load-bearing claims checked

### A. Fieldhouse & Mertens: "implied returns of 150 to 300 percent"; "about one quarter" of TFP growth
**Verdict: materially wrong (outdated).** Corrected in place.
- The dossier quotes the 2023 Dallas Fed draft (doi 10.24149/wp2305r1). [V1, OpenAlex abstract]
- The Dallas Fed page for the paper (revised November 2024), https://www.dallasfed.org/research/papers/2023/wp2305: "implied returns of 140 to 210 percent over the postwar period. The estimates indicate that government-funded R&D accounts for one-fifth of business-sector TFP growth since WWII". [V1]
- The published version (American Economic Review 116(11), 3959–4002, doi 10.1257/aer.20231684, Crossref record) carries the same 140 to 210 percent and one-fifth. [V1, abstract]
- Identification is narrative classification of appropriations changes with long-horizon local projections on a short national time series. Estimates are imprecise and the range is across specifications. [V1 for method; INF for the weakness]

### B. Azoulay, Graff Zivin, Li & Sampat: "$10 million boost in NIH funding leads to a net increase of 2.3 patents"
**Verdict: confirmed.** The dossier worried the published number might differ. The published Review of Economic Studies abstract (doi 10.1093/restud/rdy034) says the same 2.3. [V1, abstract]

### C. Dechezleprêtre et al.: R&D tax-price elasticity "about 2.6"; UK business R&D "around 10% lower" without the scheme
**Verdict: confirmed with caveat.**
- The quotes match the 2016 NBER w22405 abstract. [V1]
- The published version (AEJ: Economic Policy 2023, doi 10.1257/pol.20200739) no longer states 2.6 or the 10% aggregate figure in its abstract. It says: "We can rule out elasticities of patenting with respect to R&D user cost of under 2 at the 5 percent level and show that our large effects are driven by financially constrained treated firms." The dossier should cite the published claim and note the estimate is local to small, financially constrained UK firms near the eligibility threshold. [V1, abstract]

### D. Kyle & McGahan (2012), used for "little evidence that strengthening patents raises R&D"
**Verdict: confirmed with caveat (selective quotation).**
The abstract (doi 10.1162/rest_a_00214) also says: "We find that patent protection in wealthy countries is associated with increases in R&D effort." The dossier quotes only the developing-country null. Bottom line 6's "there is little evidence that strengthening patents raises R&D" is too strong when one of its own sources reports a positive association where markets are large. [V1, abstract]

### E. Nordhaus (2004): "minuscule fraction"
**Verdict: confirmed.** The NBER w10433 abstract page: "only a minuscule fraction of the social returns from technological advances over the 1948-2001 period was captured by producers". The 2.2% figure is not in the abstract and remains unverified here. [V1 for the quote; M for 2.2%]

### F. Sampat & Williams, Kantor & Whalley abstracts
**Verdict: confirmed.** "on average gene patents have had no quantitatively important effect on follow-on innovation" (w21666); "The iconic Moonshot R&D program had only modest economic effects for both the local and national space-related sectors" (w31471). The Kantor & Whalley abstract also says NASA contractor R&D "increased manufacturing value added, employment, and capital accumulation in space related sectors", so "modest" is relative to its reputation, not a null. [V1, abstracts]

## Omitted counterevidence

1. **The social–private gap shrinks when technology markets are counted.** Arqué-Castells & Spulber (Journal of Political Economy 2022, doi 10.1086/719908), same US listed-firm setting and the same tax-credit instruments: "Taking market channels into account decreases the observed difference between social and private returns to R&D as compared with the canonical approach." Directly qualifies bottom line 1. [V1, abstract; magnitude not read]
2. **BSV's own instrumented estimate** gives a ratio of about 1.5 (claim 1 above). [V1]
3. **"Ideas harder to find" is contested with new micro data.** Fort, Goldschlag, Liang, Schott & Zolas, "Growth Is Getting Harder to Find, Not Ideas" (2026; CESifo WP 12652): "average patents per R&D input are increasing, the elasticity of patents to R&D inputs is flat or rising, and there is not systematic evidence of a secular decline in patenting after controlling for research inputs." Alston & Pardey's critique is now published (Annual Review of Resource Economics 2026, doi 10.1146/annurev-resource-112024-022645): evidence for the national economy, agriculture and wheat breeding "negates the notion that research productivity is fading fast". The dossier calls the arithmetic "well documented"; the choice of numerator and denominator is exactly what these papers dispute. [V1, abstracts via OpenAlex]
4. **Larger grants can work.** Santoleri, Mina, Di Minin & Martelli (Review of Economics and Statistics 2024, doi 10.1162/rest_a_01233), regression discontinuity on the EU SME Instrument: "Grants trigger sizable impacts on a wide range of firm-level outcomes ... private returns that are positive and comparable to those of the U.S. Small Business Innovation Research program". This weakens the dossier's ranking of "small early-stage grants rather than large later-stage ones", which rests on one adversely selected DOE Phase II sample. [V1, abstract; INF for the implication; I did not verify which grant phase the estimates cover]
5. **Parental income and inventing.** Aghion et al. (w24110), claim 10 above. [V1, abstract]
6. **Smaller blocking effect in a larger sample.** Gaessler et al. (2024), 16% vs 50%, claim 9 above. [V1, abstract]
7. **Validity of examiner-leniency instruments.** Righi & Simcoe (2019), claim 9 above. [V2]
8. **AMC rent and price-competition critiques**, recorded by the AMC's own designers and by the Gavi evaluation, claim 7 above. [V1]

## Not checked / could not open

- Published AER full text of Howell (2017); Phase II rests on the author's draft and her own later summary.
- Full Dalberg evaluation report for Gavi; full text of NBER w26775.
- Full text of Farre-Mensa et al., Galasso & Schankerman, Arqué-Castells & Spulber, Fort et al. (abstracts only).
- CBO drug-pricing estimate, OWS cost, Goolsbee, Chen et al., Myers & Lanahan, Feldman, Dubois et al., GAO: not re-checked.
- JEP Table 2 "net benefit" column is graphical (light bulbs) and did not extract as text, apart from "Negative" for patent boxes.
