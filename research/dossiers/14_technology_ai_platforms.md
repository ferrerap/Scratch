# Dossier 14 — Technology, Automation, AI and Digital Platforms

Question: how can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity? This strand: does the direction of technology (automation, AI) and the structure of digital platforms convert private gain into shared gain, and which designs improve the conversion?

Research date: 21 December 2026. Independent investigation; public web sources only.

Labels: [V1] verified in a primary source opened this session (paper, abstract on the publisher/NBER/arXiv/RePEc record, official report); [V2] verified only in a secondary source opened; [V2-s] seen only in a search-result summary, page not opened; [M] memory, not checked; [INF] inference; [SPEC] speculation; [NORM] normative.

Note on "V1 abstract": for many papers I read the authors' abstract (NBER page, arXiv, or the OpenAlex copy of the publisher abstract), not the full text. Numbers quoted are those in the abstract. Where I read the full text (Acemoglu-Manera-Restrepo BPEA; Acemoglu 2024; Allcott et al. 2020; Bursztyn et al.; Humlum-Vestergaard April 2025 version; Brynjolfsson-Chandar-Chen August 2026; Tucker 2026; TPC brief) I say "full text".

Companion data: `/home/user/Scratch/research/data/14_technology_ai_platforms_evidence.csv` (41 studies; design, estimate, label, URL).

---

## 1. Bottom line

1. [V1] The US tax code taxes labor far more heavily than automation capital, and the gap has widened. Acemoglu-Manera-Restrepo (BPEA 2020, full text): effective labor taxes of "25.5-33.5 percent" versus software and equipment at "10 percent in the 2010s and 5 percent after the 2017 tax reforms", down from "about 20 percent in 2000". The 2025 reconciliation act cut effective marginal tax rates on new investment by a further ~6 points (C-corps) and ~8 points (pass-throughs), mostly through permanent 100% bonus depreciation (Tax Policy Center, full text). [INF] The wedge is now at or near its widest.
2. [V1/INF] Whether that wedge causes job-destroying "so-so automation" is contested, and the best quasi-experimental evidence cuts both ways. US bonus depreciation raised both investment and plant employment with no wage or productivity gain (Curtis et al., Census microdata DiD). But Korea's 2018 cut to automation tax credits reduced robot installation and raised employment at affected firms, with better investment quality at unconstrained firms (Holtmann et al. 2025). [INF] Subsidies to capital in general are not clearly labor-displacing; subsidies targeted at automation specifically appear to be, and to be wasteful.
3. [V1] Firm-level findings that automating firms hire more (Aghion et al., France, employment elasticity 0.28; Koch et al., Spain, ~10% net job creation) do not settle the aggregate question: adopters grow at competitors' expense (Acemoglu-Lelarge-Restrepo), and when automation exposure is instrumented the firm-level effect turns negative (Bonfiglioli et al. 2024). Local-market estimates differ by country: negative in the US (Acemoglu-Restrepo: -0.18 to -0.34 pp employment/population per robot per 1,000 workers), neutral in aggregate in Germany but with the cost falling on young entrants (Dauth et al.).
4. [V1] Generative AI raises measured task productivity in most controlled studies (15% in call centres; 26% more completed tasks for 4,867 developers; 40% less time in writing tasks) and usually compresses performance within a job. Important exceptions: experienced open-source developers were 19% slower while believing they were 20% faster (METR RCT); low-performing Kenyan entrepreneurs did ~10% worse; consultants were 19% less likely to be right on a task outside the model's frontier.
5. [V1] Through mid-2026 the aggregate labor-market effect is small, but the entry-level margin is moving. Denmark: precise nulls on earnings and hours two years after ChatGPT, ruling out effects above 2% (Humlum-Vestergaard, revised). US: employment of 22-25-year-olds in AI-exposed occupations is 19% below a kept-pace counterfactual as of June 2026, widening from 15% (Brynjolfsson-Chandar-Chen, August 2026, full text); independent Census administrative data show a 12% decline over 10 quarters (Tucker 2026). Both sets of authors state the pattern is descriptive, attenuates with education controls, and partly pre-dates ChatGPT.
6. [V1/INF] Productivity gains from AI are passing through to workers weakly: Humlum-Vestergaard estimate "only 3-7% of workers' productivity gains are passed through to higher earnings" (April 2025 version, full text). Adjustment in the US is through hiring, not pay (Canaries fact 6). [INF] The incentive problem to solve is less "mass layoffs" than "who captures the gains, and who pays for training the next cohort".
7. [V1] Social media is a documented case where individually rational consumption yields collectively negative outcomes. Users value TikTok/Instagram at $59/$47 individually yet would pay $28/$10 to have everyone including themselves deactivated; 64%/48% of active users prefer the platform not exist (Bursztyn et al., full text; college-student sample). Deactivation RCTs find small wellbeing gains (0.09 SD in 2018; 0.060 SD Facebook and 0.041 SD Instagram in 2020).
8. [V1/V2] Tried platform remedies have a consistent pattern: findings of liability, weak or slow remedies, and unintended effects. Courts declined structural relief in US v. Google ad-tech (September 2026 [V2]); a field experiment finds data-sharing mandates have small effects on search competition while exposure to alternatives matters (Allcott et al. 2025 [V1]); GDPR raised vendor concentration 17% in the short run and cut app entry by half [V1]; only four EU states met the Platform Work Directive deadline of 2 December 2026 [V2]. UK open banking is the main positive case but took seven years to reach 13.3m users [V1].
9. [V1/M] No country has enacted a robot tax. Optimal-tax theory supports at most a small, temporary one (Guerreiro-Rebelo-Teles: tax robots only while current routine workers are in the labor force, then zero [V1 abstract]; Thuemmel: "additional gains from taxing robots differently from other equipment capital are close to zero" [V1 abstract]). [INF/NORM] Removing the existing subsidy to automation capital dominates adding a new tax on it.
10. [NORM/INF] The most defensible package: (a) neutralise the labor-capital tax wedge at the margin rather than tax "robots"; (b) put the entry-level training externality on the policy agenda now; (c) regulate attention platforms as coordination traps (defaults, collective opt-outs), not only as privacy or competition problems; (d) prefer interoperability plus active user exposure to alternatives over pure data-sharing; (e) create broad capital ownership claims on AI rents before, not after, the rents appear. Each rests on thinner evidence than its advocates admit; see section 5.

---

## 2. Evidence: how the incentive structure succeeds or fails

### 2.1 The direction of technology: is there a bias toward labor-replacing automation?

Mechanism. A firm choosing between a worker and a machine compares private costs. If the tax system, labor-market frictions, or market structure make labor privately dearer than its social cost, firms automate tasks where the machine is only marginally better ("so-so automation": displaces workers, adds little productivity) [M: term from Acemoglu-Restrepo 2019 JEP]. The private return to automating exceeds the social return.

Evidence on the tax wedge.

| Item | Finding | Label |
|---|---|---|
| Acemoglu-Manera-Restrepo, BPEA Spring 2020 (full text) | Effective tax on labor 25.5-33.5%; on software and equipment ~10% in the 2010s, ~5% after 2017, from ~20% in 2000. "About half of this decline is due to the greater generosity of depreciation allowances." | V1 |
| Same paper, abstract | Moving to optimal taxes "would raise employment by 4.02% and the labor share by 0.78 percentage points"; modest reforms +1.14-1.96%. This is a calibrated model result, not an estimate. | V1 |
| Tax Policy Center, Aug 2025 (full text) | OBBBA "reduces EMTRs for C corporations and pass-through businesses by approximately 6 and 8 percentage points in 2025 ... Most of the decrease can be attributed to 100 percent bonus depreciation, as well as the expensing of R&D". | V1 |

Evidence on whether the wedge actually displaces labor.

| Study | Setting / design | Result | Label |
|---|---|---|---|
| Curtis, Garrett, Ohrn, Roberts, Suarez Serrato (NBER w29485) | US manufacturing plants, confidential Census data, DiD on bonus depreciation | "tax policies increased both investment and employment, but did not stimulate wage or productivity growth ... capital and production workers are complementary inputs ... tax policies that incentivize capital investment do not lead manufacturing plants to replace workers with machines." | V1 abstract |
| Holtmann, Braun, Cho, Koch, Langenmayr (arqus DP 308, 2025) | Korea 2018 cut in automation investment tax credit; industry robot data + Orbis | "sharp decline in automation investments"; "affected firms increased employment, consistent with the notion that robots replaced workers"; unconstrained firms "reallocated resources toward more productive uses ... suggesting that the tax credit induced inefficient overinvestment in automation." ITIF summary gives -28% installations vs Japanese counterparts. | V1 abstract; magnitude V2 |
| Acemoglu-Restrepo, Robots and Jobs (NBER w23285) | US commuting zones 1990-2007, shift-share | "one more robot per thousand workers reduces the employment to population ratio by about 0.18-0.34 percentage points and wages by 0.25-0.5 percent." | V1 abstract |
| Acemoglu-Restrepo, Econometrica 2022 | US wage structure 1980-2016 | "between 50% and 70% of changes in the U.S. wage structure over the last four decades are accounted for by relative wage declines of worker groups specialized in routine tasks in industries experiencing rapid automation." | V1 abstract |
| Autor-Chin-Salomons-Seegmiller (NBER w30389) | US 1940-2018, new job titles, patents, IV from breakthrough innovations | "the majority of current employment is in new job specialties introduced after 1940"; augmentation innovations raise occupational labor demand, automation innovations depress it; "the demand-eroding effects of automation innovations have intensified in the last four decades while the demand-increasing effects of augmentation innovations have not." | V1 abstract |

[INF] Reading these together: generic capital subsidies (bonus depreciation covers all equipment) scale up plants and employment but do not raise wages, so they do not obviously deliver shared prosperity either. Subsidies aimed at automation equipment specifically (Korea) look like the Acemoglu case: over-investment and fewer jobs. The Korean paper is the closest thing to a real-world robot-tax experiment and it supports removing automation-specific subsidies. Weakness: single country, discussion paper, industry-level comparison against Japan; I read the abstract only.

### 2.2 Generative AI 2023-2026: productivity

| Study | Sample / design | Effect | Distribution | Label |
|---|---|---|---|---|
| Brynjolfsson-Li-Raymond, QJE 2025 | 5,172 support agents, staggered rollout | +15% issues resolved per hour | Less experienced gain most; top agents small speed gain, small quality loss | V1 abstract |
| Noy-Zhang, Science 2023 | 453 professionals, preregistered online RCT | Time -40%, quality +18% | "Inequality between workers decreased" | V1 abstract |
| Dell'Acqua et al., Org. Science 2026 | 758 BCG consultants, preregistered RCT | +12.2% tasks, 25.1% faster inside the frontier; 19% less likely correct outside it | Jagged frontier | V1 abstract |
| Cui-Demirer-Jaffe-Musolff, Mgmt Science 2026 | 4,867 developers, three company RCTs | +26.08% completed tasks (SE 10.3%) | Less experienced gain more | V1 abstract |
| Becker et al. (METR), arXiv 2507.09089 | 16 experienced OSS developers, 246 tasks, task-level RCT, Feb-Jun 2025 tools | Completion time +19% (slower) | Developers forecast -24%, afterwards believed -20% | V1 abstract |
| Otis et al. 2023 | Kenyan entrepreneurs, field RCT | No average effect on revenue/profit | Low performers ~10% worse, high performers ~15% better | V1 abstract |
| Bick-Blandin-Deming (NBER w32966) | US representative surveys, late 2024 | Self-reported time savings = 1.4% of all work hours; 23% of employed used genAI at work in prior week | — | V1 abstract |
| Humlum-Vestergaard (BFI WP, Apr 2025, full text) | Denmark, 11 exposed occupations | Average time savings 2.8% of work hours | 3-7% pass-through to earnings | V1 |

[INF] Three things matter for the design question. First, most positive RCTs measure well-defined tasks over short horizons; the one study in a mature, high-context setting found a slowdown and a 39-point gap between perceived and actual effect (believed -20%, actual +19%). Self-reported time savings (the basis of the 1.4% and 2.8% figures) therefore deserve a discount. Second, compression within jobs (novices catch up) is not the same as compression across the income distribution: if novices become substitutable, fewer are hired (section 2.3). Third, the METR result is from early-2025 tools and 16 developers; it should not be extrapolated to late-2026 agents [INF].

### 2.3 Generative AI 2023-2026: labor market and distribution

| Study | Data | Finding | Authors' own caveats | Label |
|---|---|---|---|---|
| Humlum-Vestergaard (NBER w33777, current abstract) | Danish admin records + adoption surveys, DiD | "precise null effects on earnings and recorded hours at both the worker and workplace levels, ruling out effects larger than 2% two years after the launch of ChatGPT"; task reorganisation and moves to higher-paying occupations but "too few to move average earnings" | Paper retitled "Still Waters, Rapid Currents"; first version said "larger than 1%" | V1 |
| Brynjolfsson-Chandar-Chen, Aug 2026 (full text) | ADP payroll, millions of workers through June 2026 | (1) "no evidence of widespread, economy-wide job displacement"; (2) ages 22-25 in AI-exposed occupations "19% below where it would be had it kept pace"; in levels, top-two-quintile young employment fell ~11% Nov 2022-Jun 2026 while least-exposed three quintiles grew ~10%; (4) via reduced hiring; (5) concentrated where AI use substitutes; (6) through employment not base pay | "attenuate when controlling for education, show some divergent trends predating generative AI, and are more pronounced in the ADP analysis sample than in national survey benchmarks"; "descriptive ... rather than causal". Headline changed from regression estimate (13% Jul 2025; 16% Sep 2025) to raw divergence | V1 |
| Tucker, Census CES-WP-26-27, Apr 2026 (full text abstract) | QWI matched employer-employee | Early-career (22-24) employment in most-exposed quintile of industry-state cells -12% over 10 quarters; hires fell immediately after ChatGPT | "some evidence of earlier trend shifts ... around the onset of the COVID pandemic"; "up to one quarter ... may be attributable to monetary policy shocks" | V1 |
| Atkinson-Yamco, Dallas Fed, Mar 2026 | US occupations | Correlation between employment decline and AI exposure "only for younger workers ... only a slight impact on the aggregate unemployment rate so far"; driven by fewer transitions from out of the labor force into jobs | Correlational | V1 summary page |
| Hui-Reshef-Zhou, Org. Science 2024 | Online freelance platform, DiD | Employment and earnings fell in exposed occupations; "top freelancers are disproportionately affected" | Spot market, not employment | V1 abstract |
| Chatterji et al. (NBER w34255) | ChatGPT consumer usage to July 2025 | ~10% of world adults; non-work messages rose from 53% to over 70% of use | Consumer product only | V1 abstract |
| Anthropic Economic Index, Mar 2026 | Claude usage, Feb 2026 sample | "About 49% of jobs have seen at least a quarter of their tasks performed using Claude"; augmentation share rose slightly; coding migrating to automated API workflows; top 20 countries 48% of per-capita usage; high-tenure users attempt higher-value tasks and succeed more often | Single vendor's own data | V1 (report page) |

[INF] The Danish null and the US entry-level divergence are compatible: Denmark measures incumbents' earnings and hours through about end-2024; the US studies measure the hiring margin for a narrow age band through mid-2026. Dauth et al. found the same incidence pattern for robots in Germany ("the incidence mostly falls on young workers just entering the labor force" [V1 abstract]). The repeated finding across two technologies and two countries is that firms protect incumbents and stop hiring juniors.

[INF] Why this is an incentive-design failure and not just adjustment: entry-level jobs are where general human capital is produced. A firm that stops hiring juniors saves cost today and free-rides on other firms' training; if all do it, the future supply of experienced workers shrinks. No firm prices that in. This is a classic training externality [M: Becker; Acemoglu-Pischke], newly activated.

[V1] Learning curves compound early advantage: the Anthropic March 2026 report states experienced users "not only attempt higher-value tasks, but are also more likely to elicit successful responses", and that usage is concentrated in high-income places. Otis et al. find the same sign in Kenya.

### 2.4 Macro forecasts (forecasts, not evidence)

| Source | Forecast | Label |
|---|---|---|
| Acemoglu 2024 (full text) | TFP "no more than a 0.66%" over 10 years, "less than 0.53%" after adjusting for hard tasks; GDP "around 1.1%", upper bound 1.6-1.8% with investment response; AI "predicted to widen the gap between capital and labor income"; manipulative-use tasks could raise measured GDP while lowering welfare | V1 |
| Goldman Sachs, as quoted by Acemoglu | "a 7% increase in global GDP ... and a 1.5% per annum increase in" productivity growth | V2 (quoted in Acemoglu) |
| McKinsey-type estimate, as quoted by Acemoglu | "up to a 1.5-3.4 percentage point rise in average annual GDP growth" | V2 |
| Korinek-Suh, as quoted by Acemoglu | Baseline GDP +100% over 10 years; aggressive AGI scenario +300% | V2 |
| CBO | ~0.1 pp per year added to TFP growth over the decade | V2-s |

[INF] The range spans two orders of magnitude. Acemoglu's number is mechanically bounded by 2023-era exposure and cost-saving estimates; it is a lower-end anchor, not a ceiling, if capabilities keep improving. Policy should be robust to both ends: designs that only work if AI is small (ignore it) or only if it is transformative (wait for the windfall) are both fragile.

### 2.5 Platforms: where private and collective value diverge

Attention platforms.

| Study | Design | Result | Label |
|---|---|---|---|
| Allcott-Braghieri-Eichmeyer-Gentzkow, AER 2020 (full text) | RCT, 4-week Facebook deactivation, 2018 | Subjective wellbeing +0.09 SD ("about 25-40 percent of the effect of" standard psychological interventions); polarization -0.16 SD; news knowledge -0.19 SD; median WTA $100, mean $180; post-experiment WTA fell up to 14% | V1 |
| Allcott et al. (NBER w33697) | Two RCTs, 6-week deactivation, 2020 | Emotional-state index +0.060 SD (Facebook), +0.041 SD (Instagram); Facebook effect driven by over-35s, Instagram by women under 25 | V1 abstract |
| Braghieri-Levy-Makarin, AER 2022 | Staggered Facebook rollout across US colleges, DiD | Negative effect on student mental health; mechanism "unfavorable social comparisons". Magnitude ~0.085 SD on the mental-health index [M] | V1 abstract; magnitude M |
| Bursztyn-Handel-Jimenez-Roth (BFI WP 2023-131, full text) | Incentivised elicitation, US college students | Individual surplus $59 (TikTok) and $47 (Instagram); "$28 and $10 to have others, including themselves, deactivate"; "Sixty-four percent and forty-eight percent of active TikTok and Instagram users" prefer a world without the platform; non-users would pay $67/$39 | V1 |
| Brynjolfsson-Collis-Eggers, PNAS 2019 | Incentive-compatible choice experiments | "the median user needed a compensation of about $48 to forgo Facebook for 1 mo" | V1 abstract |
| Beknazar-Yuzbashev et al., CESifo 2026 | RCT, browser extension hiding toxic posts, N=664, 6 weeks | Filtering toxicity raised a GAD-7/PHQ-8 index by 0.15 SD (worse) | V1 abstract |

[INF] The Bursztyn result is the cleanest statement of the strand's core problem: revealed preference at the individual level (positive WTA) coexists with negative collective welfare because the cost of abstaining depends on others' use. Standard consumer-surplus metrics, including the large uncounted-surplus estimates, take the network as given and so overstate welfare for these products. Caveats: college students, stated/incentivised valuations, two platforms; the deactivation effects are small in absolute terms (0.04-0.09 SD).

Gig work.

| Study | Result | Label |
|---|---|---|
| Chen-Chevalier-Rossi-Oehlsen, JPE 2019 | Uber drivers earn "more than twice the surplus they would in less flexible arrangements"; forced inflexibility would cut hours supplied "by more than two-thirds" | V1 abstract |
| Cook-Diamond-Hall-List, REStud 2021 | ~7% gender earnings gap among over a million drivers, fully explained by experience, location and speed | V1 abstract |
| Prop 22 pay studies | Estimates of net hourly earnings range from $6.20 (PolicyLink, 55 drivers) and $7.12 (Berkeley Labor Center, Jan 2022 data) to $34.46 (industry-funded) | V2-s |

[INF] The flexibility surplus is real and large in the structural estimate, which is why binary reclassification (employee or not) is a blunt tool. The Prop 22 pay range (5x) shows the binding problem is measurement: whether expenses and unpaid waiting time count. A platform holds the data that would resolve it and has no incentive to release it.

Data, search, privacy.

| Study | Result | Label |
|---|---|---|
| Jones-Tonetti, AER 2020 | Data is nonrival; firms hoard it "fearing creative destruction"; consumer property rights in data "can generate allocations that are close to optimal" (theory) | V1 abstract |
| Arrieta-Ibarra et al., AEA P&P 2018 | Proposal to treat data as labor; argument, not evidence | V1 abstract |
| Allcott-Castillo-Gentzkow-Musolff (NBER w33410) | Field experiment: active choice screens "barely" raise Bing share; users paid to try Bing often stay; "eliminating demand frictions doubles Bing's market share"; "data sharing mandates have small effects" | V1 abstract |
| Johnson-Shriver-Goldberg, Mgmt Science 2023 | GDPR: website vendor use -15%, vendor concentration +17% in the first week; aggregate effect "dissipate[s] by the end of 2018" but persists in ad vendors | V1 abstract |
| Janssen-Kesler-Kummer-Waldfogel (NBER w30028) | GDPR "induced the exit of about a third of available apps"; entry of new apps "fell by half" | V1 abstract |

---

## 3. Disconfirming evidence and competing explanations

Against "incentives bias technology toward harmful automation":

- [V1] Curtis et al.: capital tax incentives raised plant employment; capital and production labor are complements in modern manufacturing.
- [V1] Aghion-Antonin-Bunel-Jaravel: "At all levels of analysis — plant, firm, and industry — the estimated impact of automation on employment is positive, even for unskilled industrial workers"; elasticities 0.28 (employment), 0.78 (profits), -0.05 (prices), 0.37 (sales); the industry effect is positive "only in industries that face international competition". Their policy conclusion: curbing domestic automation "may be self-defeating" in an open economy.
- [V1] Hubmer-Restrepo: the aggregate labor-share decline in manufacturing comes from large firms automating while "the median firm continues to operate a labor-intensive technology with a rising labor share". [INF] This is less a critique than a refinement: automation is a fixed-cost technology adopted by large firms, so its distributional effect runs through concentration. A blanket automation tax would hit the wrong margin; scale and market power matter.
- [V1] Dauth et al.: in Germany robots caused no net job loss; incumbents' jobs became more stable and better. [INF] Institutions (works councils, vocational training) plausibly mediate; this is suggestive, not identified.
- [V1] Thuemmel: once the income tax is set well, "additional gains from taxing robots differently from other equipment capital are close to zero".
- [V1] Counter-counter: Bonfiglioli et al. show that "demand shocks generate a positive correlation between robot imports and employment at the firm level" while "exogenous exposure to automation leads to job losses". Firm-level positive findings are vulnerable to this selection.

Against "AI is already harming workers":

- [V1] Humlum-Vestergaard nulls; Canaries fact 1 (no economy-wide displacement); Dallas Fed (slight aggregate impact).
- [V1] The entry-level divergence partly pre-dates ChatGPT (COVID-era trend shifts in both ADP and Census data), attenuates with education controls, and is larger in ADP than in national surveys. Competing explanations the authors could not fully exclude: post-2021 tech over-hiring correction, interest-rate shock (Tucker: up to one quarter), remote work and offshoring, rising educational attainment in exposed occupations.
- [INF] The Canaries headline moved from a firm-fixed-effects regression estimate (13%, then 16%) to a raw divergence (19%). The authors are transparent about it, but a raw divergence carries more confounding than the regression it replaced. The figure most comparable across vintages is 15% to 19% on the raw measure.

Against "AI helps the least skilled most":

- [V1] Otis et al. (low performers worse), Dell'Acqua (worse outside frontier), Anthropic (experienced users get more), Hui et al. (top freelancers not protected, i.e. compression by pulling the top down). Acemoglu 2024 shows theoretically that raising low-skill productivity in some tasks can still raise inequality.

Against "social media is net harmful":

- [V1] Effects are small (0.04-0.09 SD); deactivation reduced news knowledge; median user demands $48-100 per month to quit; an intuitive design fix (hiding toxic content) worsened mental health by 0.15 SD in an RCT. [INF] The harm evidence is stronger for coordination traps and for specific groups (young women on Instagram) than for average users.

Against "regulate platforms harder":

- [V1] GDPR raised concentration and cut app entry; data-sharing mandates predicted to do little in search. [INF] Compliance costs are regressive across firm size, so rules written against incumbents often entrench them.

Competing explanations for weak gain-sharing generally [INF]: (i) product-market power (rents exist before technology arrives); (ii) declining worker bargaining power; (iii) globalisation; (iv) slow diffusion, so gains are simply not there yet to share. Acemoglu-Restrepo 2022 report their task-displacement result is "unaffected when we control for changes in market power, deunionization" [V1 abstract], but that is one team's specification.

---

## 4. Institutional designs that have been tried

| Design | Where / when | What happened | Why | Label |
|---|---|---|---|---|
| Cut automation investment tax credit ("quasi robot tax") | South Korea, 2018 | Automation investment fell sharply; affected firms hired more; investment quality improved at unconstrained firms; constrained firms cut all investment | Removes a distortion rather than adding one; cost is lower investment at credit-constrained firms | V1 abstract |
| Explicit robot tax | Nowhere enacted; New York bill A3719 in committee; US Senate proposals for AI/token taxes in 2026 | No evidence | Definition problem (what is a robot or an AI token), mobility of the tax base, competitiveness fears | V2-s |
| Accelerated depreciation / expensing | US 2002-, TCJA 2017, OBBBA 2025 (permanent; JCT cost ~$363bn over 10 years [V2-s]) | More investment and plant employment; no wage or productivity gains | Politically durable because benefits are concentrated and visible; widens the labor-capital wedge | V1 |
| Board-level codetermination | Germany (1994 reform natural experiment) | No effect on wages, wage structure, rent sharing or labor share; "if anything, increases capital formation" | Minority voice does not shift bargaining; does not deter investment either | V1 abstract |
| Worker representation right | Finland 1991, 150-employee threshold | "slightly raised labor productivity, firm survival, and capital intensity"; at most small job-quality gains | Information-sharing channel, not power | V1 abstract |
| Shop-floor employee representation and technology | 20,000+ European establishments; Italian size-threshold RD | Positive association with advanced technology use; more training and process innovation; "cast doubt on the idea that ER discourages technology adoption" (RD results sensitive to specification) | Voice may shape how, not whether | V1 abstract |
| German works councils and digital tech | IAB establishment panel 2016 | Works councils associated with lower digital equipment overall, higher where work is physically demanding | Councils steer technology toward relieving burdensome tasks | V1 abstract |
| Gig classification by ballot (Prop 22) | California 2020; upheld by state Supreme Court July 2024 [M] | Contractor status retained with an earnings floor on engaged time; net-pay estimates range 5x | Platforms funded the measure; floor excludes waiting time and understates expenses | V2-s / M |
| Presumption of employment (Riders' Law) | Spain 2021 | Model-based estimate: "a higher share of employees but failed to fully absorb the large flows of workers transiting out of self-employment". Glovo delayed compliance for four years; €450m social-security claim July 2025; moved ~14,000 riders to employment by mid-2025; Uber Eats shifted to subcontracted fleets | Evasion by redesign and subcontracting; enforcement lag | V1 abstract (IZA); V2-s for firm events |
| EU Platform Work Directive 2024/2831 | Transposition due 2 Dec 2026 | "All but four EU countries missed" the deadline | Left key definitions to member states; weak urgency | V2 (EUobserver, 3 Dec 2026) |
| Open banking mandate | UK, CMA order 2017, live 2018 | 13.3m active users March 2025, +40% y/y, "1 in 5" consumers and small businesses, up from 1 in 17 in March 2021; 31m payments in March 2025 = 7.9% of Faster Payments; 145 live third-party providers. Cross-country: adoption spurs fintech entry; UK users gain advice and credit access; costlier or privacy-conscious consumers may pay more | Mandated standardised APIs plus a funded implementation entity; slow start | V1 |
| GDPR | EU 2018 | Short-run vendor concentration +17%; app exit ~1/3, entry halved | Fixed compliance costs favour large firms | V1 abstract |
| Antitrust: US v. Google (ad tech) | E.D. Va.; liability April 2025 [M]; remedies opinion 2 Sept 2026 | Court declined AdX divestiture: "structural remedies are neither realistic nor needed"; ordered interoperability, data-sharing, non-discrimination, monitoring | Courts reluctant to break up integrated products; behavioural remedies need long supervision | V2 (National Law Review; TechPolicy.Press) |
| App-store fee litigation | Epic v. Apple | Ninth Circuit upheld contempt finding (Dec 2025); commission on link-out purchases barred pending district-court determination (Apr 2026); Apple seeking Supreme Court review; standard commission still 15-30% | Five-plus years of litigation to alter one fee term; malicious compliance (27% link-out fee) | V2-s |
| Digital services taxes | UK 2% revenue tax since April 2020 | "around £800 million" in 2024-25; implementation cost £6.3m; "no avoidance or fraud has been identified"; £944m in 2025-26 [V2-s]. Canada stopped collection June 2025 under US pressure [V2-s] | Simple base, hard to avoid; but tiny relative to rents, incidence partly on users and sellers [M], and exposed to trade retaliation | V1 (HMT review) |
| AI liability | EU AI Liability Directive withdrawn (2025 work programme, 11 Feb 2025); revised Product Liability Directive adopted Oct 2024 covers software [V2-s] | No dedicated AI fault-liability regime in the EU | Lack of agreement; competitiveness agenda | V2-s |
| Self-binding corporate structures | OpenAI capped-profit, recapitalised 28 Oct 2025 | Foundation holds 26% equity (~$130bn) plus a warrant if the share price rises more than tenfold after 15 years; profit cap gone | Voluntary caps do not survive capital needs; converted into an ordinary equity stake | V1 (OpenAI structure page) |
| Windfall clause | Proposed 2020 (O'Keefe et al.) | No firm has adopted one, to my knowledge | No private incentive to pre-commit | V1 abstract (proposal); M (non-adoption) |
| Universal resource dividend | Alaska Permanent Fund since 1982 | "no effect on employment, and increased part-time work by 1.8 percentage points (17%)" | Durable because universal; funded by a fixed resource rent | V1 abstract |
| Minimum age for social media | Australia, in force Dec 2025 | Share of under-16s with accounts fell from 52.4% to 42.1% after three months; most kept or regained access; five platforms flagged for compliance concerns; wellbeing effects not yet reported | Age assurance is leaky; platforms comply minimally | V2-s (eSafety pages blocked to my fetch) |

Patterns across the table [INF]:

1. Designs that remove an existing distortion (Korea's credit cut) or mandate a narrow technical standard with a funded implementer (open banking) have the best record. Designs that require a court or regulator to redesign a business (ad-tech, app stores, rider classification) are slow and gameable.
2. Worker voice neither blocks technology nor, on its own, raises wages. Its measurable effect is on how technology is deployed and on training.
3. Voluntary self-restraint by firms has not held under capital pressure.
4. Universal claims funded by a rent are politically durable and do not reduce employment at Alaskan scale (roughly $1,000-2,000 per person per year [M]); nothing is known at larger scale.

---

## 5. Design implications and candidate improvements

Each item: the design, the tradeoff, and what would change my mind.

**5.1 Close the labor-capital tax wedge at the automation margin; do not tax robots. [NORM, resting on V1 evidence]**
Options: restrict expensing for automation-specific equipment and software back toward economic depreciation; or keep expensing and cut the employer payroll tax so the relative price is neutral. The second is costlier fiscally but avoids defining "automation equipment".
Tradeoff: Curtis et al. show generic expensing raises plant employment, so removing it across the board would cost jobs; Aghion et al. warn about losing market share in traded sectors. Korea shows constrained firms cut all investment.
Would change my mind: a replication of the Korean result showing net employment losses at the industry level, or evidence that AI-era software investment is a complement to labor at the firm and market level (a Curtis-style study for software and AI spending).

**5.2 Price the entry-level training externality. [NORM/SPEC; novel emphasis]**
Candidates: a training levy with rebates for firms that hire and retain early-career workers (levy-grant schemes exist in several countries [M]); payroll-tax relief for the first two years of a worker's career; apprenticeship-style contracts for knowledge work in which the firm is compensated for general training.
Tradeoff: deadweight (subsidising hires that would occur anyway); risk of subsidising a transition that should instead run through education. If the entry-level decline is mostly a tech-sector and interest-rate correction, the subsidy is wasted.
Would change my mind: the ADP divergence closing as rates fall or as new job categories appear; evidence that exposed-occupation juniors are being reabsorbed elsewhere at similar pay; a causal design (for example firm-level AI adoption timing) showing no effect on junior hiring.

**5.3 Treat attention platforms as coordination traps. [NORM, resting on V1]**
Candidates: collective opt-out tools (school-, cohort- or community-level commitments, which change each individual's outside option); default time limits and friction for minors; interoperability of the social graph so leaving one platform does not mean leaving one's network.
Tradeoff: paternalism; the toxicity-filter RCT shows design fixes can backfire; Australia shows age gates leak. Average measured harms are small.
Would change my mind: replication of Bursztyn et al. in a representative adult sample finding positive collective welfare; longer deactivation trials showing wellbeing effects fade; Australia's evaluation finding no wellbeing gain among those who actually lost access.

**5.4 For platform competition, prioritise exposure and switching over data-sharing. [INF from V1]**
The search experiment finds that making users try an alternative shifts share, while choice screens and data-sharing do little. Open banking worked where an API standard was mandated and an implementation body was funded. So: default rotation or trial mandates, standardised portability APIs with a named implementer, non-discrimination rules with data access for auditors.
Tradeoff: forced exposure imposes costs on users who prefer the incumbent; standard-setting bodies can be captured by incumbents; open banking took seven years to reach a fifth of users.
Would change my mind: evidence from the Google search remedy (data-sharing, in force since 2025-26 [M]) that rivals' quality and share rise materially; or evidence that open-banking gains accrue mainly to already-advantaged consumers (Babina et al. flag higher prices for costlier consumers).

**5.5 Make gig pay measurable before arguing about classification. [NORM/INF]**
Mandate standardised disclosure of gross pay, platform take rate, engaged versus logged-in time, and an expense benchmark, auditable by a regulator. Then set floors on a base that includes waiting time. Portable benefits pro-rated to earnings preserve the flexibility surplus that Chen et al. measure.
Tradeoff: platforms can respond by rationing access (shift-style lockouts), which destroys the flexibility; disclosure alone does not raise pay.
Would change my mind: credible evidence that drivers under employment mandates (Spain after 2025) have higher net welfare including those who lost access.

**5.6 Worker voice in technology deployment. [NORM; evidence modest]**
Evidence says voice does not slow adoption and slightly raises productivity and training, but does not shift wages. So information and consultation rights over AI deployment are cheap and low-risk; they are not a redistribution tool. Combine with gain-sharing terms if distribution is the goal.
Tradeoff: adds process; effects are small; evidence is from manufacturing-era technologies in coordinated economies.
Would change my mind: a quasi-experiment showing consultation rights delay AI adoption materially, or one showing they change the augment/automate mix.

**5.7 Broad capital claims on AI rents: universal basic capital, public equity stakes, compute dividends. [NORM/SPEC]**
Rationale: if Acemoglu is right that AI "widen[s] the gap between capital and labor income", and pass-through to wages is 3-7%, then gains reach households mainly through ownership. Mechanisms: public equity stakes taken in exchange for public inputs (compute, data, energy siting, procurement); a sovereign fund paying a universal dividend; mandated broad-based employee ownership at frontier firms.
Evidence: Alaska shows a universal dividend is durable and does not cut employment. The OpenAI recapitalisation shows that a public-interest claim can be converted into a minority equity stake (26%) rather than vanish, but also that voluntary caps do not hold.
Tradeoff: valuation and governance risk; concentrated exposure to one sector; political temptation to raid the fund; if AI rents are small (Acemoglu's scenario) the dividend is trivial. Windfall clauses have had no takers, so reliance on voluntary pre-commitment is unrealistic; a statutory, pre-announced excess-profits rule conditioned on public inputs is more credible [SPEC].
Would change my mind: evidence that frontier AI margins are being competed away (open models, price declines), which would mean gains flow to users and there are few rents to share. That is itself the case for 5.8.

**5.8 Public compute and open models as competition policy. [SPEC]**
If open or public models keep the model layer competitive, rents shift to users. I found no causal evidence on public compute programmes' effects (NAIRR, EU AI factories) this session.
Tradeoff: public money subsidising a capital-intensive race; safety and misuse externalities of open weights; may entrench chip and cloud suppliers instead.
Would change my mind: any evaluation showing public compute changed research direction toward complementary uses, or none after several years.

**5.9 Steer public R&D and procurement toward labor-augmenting applications. [NORM/SPEC]**
Autor et al. show augmentation innovations raise labor demand and automation innovations lower it, and that the latter effect has strengthened. Public funders could weight grants and procurement toward tools that extend what nurses, teachers, technicians and tradespeople can do [M: Autor's "rebuild the middle class" argument].
Tradeoff: governments are poor at picking technologies; "augmenting" and "automating" are hard to distinguish ex ante (the two patent flows are "positively correlated across occupations" [V1]).
Would change my mind: evidence that the augment/automate distinction is not stable at the application level, i.e. the same tool is used both ways depending on the firm. The Anthropic data (same model, augmentative on chat, automated via API) already hints at this.

**5.10 AI liability. [NORM/SPEC]**
Liability internalises harms from deployment, including manipulative uses that Acemoglu notes can raise GDP while lowering welfare. The EU dropped its dedicated directive; product-liability law now covers software. I found no empirical evidence on effects of AI liability regimes.
Tradeoff: strict liability may chill beneficial deployment and favour firms large enough to self-insure.

Ranking by evidence strength [INF]: 5.1 and 5.4 rest on quasi-experimental or experimental evidence; 5.3 and 5.5 on good measurement but untested remedies; 5.2, 5.6 and 5.9 on plausible mechanisms with thin direct evidence; 5.7, 5.8 and 5.10 are largely speculative.

---

## 6. Open questions and what could not be verified

- Causal identification of AI's effect on entry-level hiring. All 2025-26 US evidence is descriptive; pre-trends exist. No firm-level adoption-timing design was found.
- Whether the Danish null persists in 2025-26 data.
- Whether AI productivity gains appear in official productivity statistics. St. Louis Fed pages were blocked to my fetch; the "1.1-1.3%" aggregate productivity figures are [V2-s] only.
- Magnitudes not opened this session: Costinot-Werning optimal robot tax (I recall low single-digit percent [M]); Braghieri et al. effect size [M]; Dell'Acqua quality gain (~40% [M]); Hui et al. magnitudes [M]; Guerreiro et al. quantitative tax path.
- Aghion et al. published version: I read the 2020 working-paper abstract on OpenAlex/HAL, not the final article.
- Prop 22: I did not open the pay studies or the Castellanos opinion. EU Platform Work Directive count is from one news source. Epic v. Apple, Australian age limit, Canadian DST, OBBBA JCT score and NY robot-tax bill are from search summaries only.
- Holtmann et al.: abstract only; the -28% figure is ITIF's summary; sources conflict on the size of the credit cut.
- NBER PDFs were blocked; for NBER papers I relied on abstracts unless an author or publisher copy was available.
- No evidence found on: public compute programmes' effects; any enacted windfall clause; AI liability regimes' effects; app-store fee pass-through to consumers after link-out rules.
- Dropped sub-directions: "data as labor" (remains a proposal with no implementation to evaluate); ad-tech market detail beyond the remedy outcome (legal process, little economic evidence of remedy effects yet); detailed DST incidence (peripheral to the incentive question).
- Anthropic Economic Index is a vendor's analysis of its own usage data; I am an Anthropic model, which is a reason for readers to weight that source cautiously.

---

## 7. Source list

Opened = I fetched and read the stated part this session.

| # | Citation | URL | Opened | Supports |
|---|---|---|---|---|
| 1 | Acemoglu, Manera, Restrepo (2020), "Does the US Tax Code Favor Automation?", BPEA Spring | https://www.brookings.edu/wp-content/uploads/2020/12/Acemoglu-FINAL-WEB.pdf ; https://www.nber.org/papers/w27052 | Full text + abstract | Effective tax rates on labor vs capital; +4.02% employment |
| 2 | Tax Policy Center (Aug 2025), "A Review and Assessment of the Main Business Tax Provisions of the 2025 Reconciliation Act" | https://taxpolicycenter.org/sites/default/files/2025-08/A-Review-and-Assessment-of-the-Main-Business-Tax-Provisions-of-the-2025-Reconciliation-Act.pdf | Full text (summary section) | OBBBA EMTR cuts of 6 and 8 pp |
| 3 | Curtis, Garrett, Ohrn, Roberts, Suarez Serrato (2021), "Capital Investment and Labor Demand", NBER w29485 | https://www.nber.org/papers/w29485 | Abstract | Bonus depreciation raised employment, not wages |
| 4 | Holtmann, Braun, Cho, Koch, Langenmayr (2025), "Investment effects of a quasi-robot tax: Evidence from South Korea", arqus DP 308 | https://econpapers.repec.org/RePEc:zbw:arqudp:335022 | Abstract | Korea credit cut reduced automation, raised employment |
| 5 | ITIF (9 Feb 2026), Fact of the Week on Holtmann et al. | https://itif.org/publications/2026/02/09/industries-impacted-by-quasi-robot-tax-south-korea-reduced-industrial-robot-installations/ | Yes | -28% installations figure |
| 6 | Acemoglu, Restrepo (2017/2020), "Robots and Jobs", NBER w23285 / JPE | https://www.nber.org/papers/w23285 | Abstract | Robot effects on US local employment and wages |
| 7 | Acemoglu, Restrepo (2022), "Tasks, Automation, and the Rise in U.S. Wage Inequality", Econometrica | https://doi.org/10.3982/ecta19815 | Abstract | 50-70% of wage-structure change |
| 8 | Autor, Chin, Salomons, Seegmiller (2022), "New Frontiers", NBER w30389 (QJE 2024) | https://www.nber.org/papers/w30389 | Abstract | New work; augmentation vs automation |
| 9 | Hubmer, Restrepo (2021), "Not a Typical Firm", NBER w28579 | https://doi.org/10.3386/w28579 | Abstract | Automation concentrated in large firms |
| 10 | Aghion, Antonin, Bunel, Jaravel (2020), "What Are the Labor and Product Market Effects of Automation? New Evidence from France" | HAL/CEPR record via https://api.openalex.org | Abstract | Positive employment elasticity 0.28 |
| 11 | Acemoglu, Lelarge, Restrepo (2020), "Competing with Robots", NBER w26738 | https://doi.org/10.3386/w26738 | Abstract | Adopters grow, competitors shrink |
| 12 | Koch, Manuylov, Smolka (2021), "Robots and Firms", Economic Journal | https://doi.org/10.1093/ej/ueab009 | Abstract | Spanish adopters' job creation |
| 13 | Bonfiglioli, Crino, Fadinger, Gancia (2024), "Robot Imports and Firm-Level Outcomes", Economic Journal | https://doi.org/10.1093/ej/ueae055 | Abstract | Exogenous automation causes job losses |
| 14 | Dauth, Findeisen, Suedekum, Woessner (2021), "The Adjustment of Labor Markets to Robots", JEEA | https://doi.org/10.1093/jeea/jvab012 | Abstract | Germany: offset by services; young bear cost |
| 15 | Guerreiro, Rebelo, Teles (2022), "Should Robots Be Taxed?", REStud | https://doi.org/10.1093/restud/rdab019 | Abstract | Temporary robot tax only |
| 16 | Costinot, Werning (2023), "Robots, Trade, and Luddism", REStud | https://doi.org/10.1093/restud/rdac076 | Abstract | Non-zero but declining optimal tax |
| 17 | Thuemmel (2023), "Optimal Taxation of Robots", JEEA | https://doi.org/10.1093/jeea/jvac062 | Abstract | Gains from robot-specific tax near zero |
| 18 | Brynjolfsson, Li, Raymond (2025), "Generative AI at Work", QJE | https://arxiv.org/abs/2304.11771 | Abstract | +15% productivity, 5,172 agents |
| 19 | Noy, Zhang (2023), Science | https://doi.org/10.1126/science.adh2586 | Abstract | -40% time, +18% quality |
| 20 | Dell'Acqua et al. (2026), "Navigating the Jagged Technological Frontier", Organization Science | https://doi.org/10.1287/orsc.2025.21838 | Abstract | 12.2%, 25.1%, 19% |
| 21 | Cui, Demirer, Jaffe, Musolff (2026), Management Science | https://doi.org/10.1287/mnsc.2025.00535 | Abstract | +26.08% tasks |
| 22 | Becker, Rush, Barnes, Rein (2025), METR, arXiv 2507.09089 | https://arxiv.org/abs/2507.09089 | Abstract | 19% slowdown |
| 23 | Otis, Clarke, Delecourt, Holtz (2023), "The Uneven Impact of Generative AI on Entrepreneurial Performance" | https://doi.org/10.31219/osf.io/hdjpk_v2 | Abstract | Heterogeneous effects in Kenya |
| 24 | Bick, Blandin, Deming (2024), "The Rapid Adoption of Generative AI", NBER w32966 | https://doi.org/10.3386/w32966 | Abstract | Adoption; 1.4% time savings |
| 25 | Humlum, Vestergaard (2025), NBER w33777 (now "Still Waters, Rapid Currents"); BFI WP 2025-56 "Large Language Models, Small Labor Market Effects" | https://www.nber.org/papers/w33777 ; https://bfi.uchicago.edu/wp-content/uploads/2025/04/BFI_WP_2025-56-1.pdf | Abstract (current) + full text (April 2025) | Null earnings/hours effects; 2.8%; 3-7% pass-through |
| 26 | Brynjolfsson, Chandar, Chen (Aug 2026), "Canaries in the Coal Mine? Six Facts..." | https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf | Full text (first 8 pages) | 19% shortfall; caveats |
| 27 | Tucker (Apr 2026), "You're (not) hired", Census CES-WP-26-27 | https://www2.census.gov/ces/wp/2026/CES-WP-26-27.pdf | Abstract page | -12% early-career employment; pre-trends |
| 28 | Atkinson, Yamco (Mar 2026), Dallas Fed | https://www.frbsf.org/research-and-insights/publications/system-research-dallas-fed/2026/03/young-workers-employment-drops-occupations-high-ai-exposure/ | Summary | Slight aggregate impact |
| 29 | Hui, Reshef, Zhou (2024), Organization Science | https://doi.org/10.1287/orsc.2023.18441 | Abstract | Freelancer employment and earnings fell |
| 30 | Chatterji et al. (2025), "How People Use ChatGPT", NBER w34255 | https://www.nber.org/papers/w34255 | Abstract | Usage composition |
| 31 | Anthropic Economic Index, March 2026 report | https://www.anthropic.com/research/economic-index-march-2026-report | Page (first sections) | Usage patterns; learning curves |
| 32 | Acemoglu (2024), "The Simple Macroeconomics of AI", NBER w32487 | https://www.nber.org/papers/w32487 ; https://economics.mit.edu/sites/default/files/2024-04/The%20Simple%20Macroeconomics%20of%20AI.pdf | Abstract + full text intro | TFP and GDP forecasts; rival forecasts quoted |
| 33 | Allcott, Braghieri, Eichmeyer, Gentzkow (2020), "The Welfare Effects of Social Media", AER | https://web.stanford.edu/~gentzkow/research/facebook.pdf | Full text intro | 0.09 SD; WTA $100/$180 |
| 34 | Allcott et al. (2025), NBER w33697 | https://www.nber.org/papers/w33697 | Abstract | 0.060 and 0.041 SD |
| 35 | Braghieri, Levy, Makarin (2022), "Social Media and Mental Health", AER | https://doi.org/10.1257/aer.20211218 | Abstract | Facebook rollout harmed mental health |
| 36 | Bursztyn, Handel, Jimenez, Roth (2023), "When Product Markets Become Collective Traps", BFI WP 2023-131 / NBER w31771 | https://bfi.uchicago.edu/wp-content/uploads/2023/10/BFI_WP_2023-131.pdf | Full text intro | $59/$47 vs $28/$10; 64%/48% |
| 37 | Brynjolfsson, Collis, Eggers (2019), PNAS | https://doi.org/10.1073/pnas.1815663116 | Abstract | $48 per month |
| 38 | Beknazar-Yuzbashev, Capozza, Rutherford, Stalinski (2026), "Social Media Toxicity and Mental Health", CESifo | https://doi.org/10.65864/d815h2wtjp | Abstract | Toxicity filter worsened mental health 0.15 SD |
| 39 | Chen, Chevalier, Rossi, Oehlsen (2019), "The Value of Flexible Work", JPE | https://doi.org/10.3386/w23296 | Abstract | Driver surplus more than 2x |
| 40 | Cook, Diamond, Hall, List (2021), REStud | https://doi.org/10.1093/restud/rdaa081 | Abstract | 7% gender gap |
| 41 | Dolado, Janez, Wellschmied (2025), "Riders on the Storm", IZA DP 17740 | https://www.iza.org/publications/dp/17740 | Abstract (partial) | Riders' Law effects |
| 42 | EUobserver (3 Dec 2026), "Only four EU countries meet deadline..." | https://euobserver.com/253585/only-four-eu-countries-meet-deadline-to-implement-law-protecting-delivery-drivers/ | Lead paragraph | PWD transposition failure |
| 43 | Jones, Tonetti (2020), "Nonrivalry and the Economics of Data", AER | https://doi.org/10.1257/aer.20191330 | Abstract | Data hoarding; consumer property rights |
| 44 | Arrieta-Ibarra et al. (2018), "Should We Treat Data as Labor?", AEA P&P | https://doi.org/10.1257/pandp.20181003 | Abstract | Proposal |
| 45 | Allcott, Castillo, Gentzkow, Musolff (2025), "Sources of Market Power in Web Search", NBER w33410 | https://doi.org/10.3386/w33410 | Abstract | Exposure beats data-sharing |
| 46 | Johnson, Shriver, Goldberg (2023), Management Science | https://doi.org/10.1287/mnsc.2023.4709 | Abstract | GDPR and concentration |
| 47 | Janssen, Kesler, Kummer, Waldfogel (2022), NBER w30028 | https://doi.org/10.3386/w30028 | Abstract | GDPR and app exit/entry |
| 48 | Babina, Bahaj, Buchak, De Marco (2025), JFE | https://doi.org/10.1016/j.jfineco.2024.103950 | Abstract | Open banking and fintech entry |
| 49 | Open Banking Ltd (16 May 2025), Impact Report 7 | https://www.openbanking.org.uk/insights/obl-impact-report-7/ | Yes | 13.3m users; 7.9% of Faster Payments |
| 50 | National Law Review (2026), "Google Keeps AdX..." ; TechPolicy.Press (Sept 2026) | https://natlawreview.com/article/google-keeps-adx-court-orders-behavioral-remedies-ad-tech-antitrust-case | Yes | Ad-tech remedies: no divestiture |
| 51 | HM Treasury (Nov 2025), Digital Services Tax Review report | https://www.gov.uk/government/publications/digital-services-tax-review/digital-services-tax-review-report | Yes | £800m; £6.3m cost; no avoidance |
| 52 | Jager, Schoefer, Heining (2021), "Labor in the Boardroom", QJE | https://doi.org/10.1093/qje/qjaa038 | Abstract | Codetermination effects |
| 53 | Harju, Jager, Schoefer (2021), "Voice at Work", NBER w28522 | https://doi.org/10.3386/w28522 | Abstract | Finland worker voice |
| 54 | Belloc, Burdin, Landini (2022), "Advanced Technologies and Worker Voice", Economica | https://doi.org/10.1111/ecca.12446 | Abstract | Representation and technology use |
| 55 | Genz, Bellmann, Matthes (2019), Jahrbucher fur Nationalokonomie und Statistik | https://doi.org/10.1515/jbnst-2017-0160 | Abstract | Works councils and digital tech |
| 56 | Kochan, Armstrong, Shah, Castilla (2024), "Bringing Worker Voice into Generative AI" | https://doi.org/10.21428/e4baedd9.0d255ab6 | Abstract | Qualitative; 50+ interviews |
| 57 | Jones, Marinescu (2022), AEJ: Economic Policy | https://doi.org/10.1257/pol.20190299 | Abstract | Alaska dividend and employment |
| 58 | O'Keefe, Cihon, Garfinkel, Flynn et al. (2020), "The Windfall Clause", AIES | https://doi.org/10.1145/3375627.3375842 | Abstract | Proposal |
| 59 | OpenAI, "Our structure" | https://openai.com/our-structure/ | Yes | 26% Foundation stake; warrant |
| 60 | Search-summary-only items (not opened): Prop 22 pay studies (Berkeley Labor Center; PolicyLink); Epic v. Apple coverage (MacRumors, Bloomberg Law); eSafety evaluation; CCIA/Law360 on UK DST £944m and Canada DST; CDT/IAPP on AI Liability Directive withdrawal; NY A3719 | various | No | As flagged [V2-s] in text |
