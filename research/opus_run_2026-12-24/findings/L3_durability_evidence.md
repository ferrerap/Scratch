# L3 - Durability of "aligning" rules: full-population evidence

Status: COMPLETE for this pass. The coding rule below was written 2026-12-24 06:55 UTC, before any survival comparison was run, and was not changed afterwards.

## Coding rule for `household_visible` (fixed before survival was compared by group)

Coded from the legal design of the instrument as first implemented, never from its political fate.

**yes** only if ALL hold:
1. it is a tax or charge with a legislated rate (not an allowance or credit obligation);
2. the charge attaches to fuel at delivery for consumption, in excise or retail fashion (per litre, m3, kg), whoever remits it;
3. the base includes motor fuel OR fuel households burn for heating.

**no** if the obligation is an allowance/credit system (including upstream fuel-supplier ETSs such as California, Quebec, Ontario, Nova Scotia, Germany, Austria, Washington), or falls on facilities, power plants, F-gases, or on import/extraction of crude (Japan).

`covers_road_fuel` is coded separately, so an ETS that covers road fuel upstream is `no / yes`. That gives a second, broader test: "does the cost reach the pump at all".

Pre-stated borderline cases (kept at the value the rule gives, flagged in confidence): Germany nEHS and Austria nEHS (fixed price, widely known, but legally allowances on suppliers = no); Japan (upstream = no); Colombia, Argentina, Mexico (collected at first sale of the refined product = yes); South Africa (facility tax plus a carbon levy inside the petrol/diesel fuel levy = yes); Australia 2012 (facility obligation, private road fuel excluded, but shown on electricity bills = no).

Unit of analysis: a distinct legal instrument. Successor instruments in the same jurisdiction are separate rows, with end_mode "replaced" when the obligation continued under a system at least as strict or a linked/higher-level one. An instrument struck down or cancelled before any compliance obligation began is not in the at-risk set; it is recorded with status "never operated".

## Results

### Short version

1. Consumer-visible carbon charges were reversed more often than other carbon instruments (7 of 29, 24%, against 9 of 88, 10%), but the difference is not robust. Remove Canada and it is 3 of 22 (14%) against 7 of 73 (10%), Fisher p = 0.69. Per 100 instrument-years the gap is small in the full set (1.84 against 1.28) and reverses without Canada (0.89 against 1.15).
2. A broader marker, "the cost reaches road fuel at all, visibly or not", separates the groups a little better (25% against 8%, p = 0.02). That comparison was coded in advance but tested alongside about a dozen others, with no correction. Without Canada it weakens to 5 of 29 (17%) against 5 of 66 (8%), p = 0.17.
3. Cash back to households did not prevent reversal. All four rebated or tax-offset consumer charges in Canada ended. Panel evidence from Canada finds that rebates were poorly noticed and read through party identity.
4. Party turnover is common among reversals but not necessary. Of 12 legislative or executive reversals, 6 followed a change of governing party, 5 did not, and 1 is not applicable. Four of the ten dated wealth-tax repeals with a coded cabinet happened under a social-democratic prime minister.
5. Outside carbon, very visible charges often survive once running: 1 of 10 US local soda taxes and 1 of 12 congestion-charge spells was repealed. Many more proposals died before starting. Visibility may be mostly a problem of adoption and early life, not of permanent fragility.

None of this identifies a causal effect of design. Events are few, clustered and coded by one reader.

### A. Carbon pricing

File: `data/L3_carbon_instruments.csv`, 124 rows. 117 instruments that operated, 2 state memberships in RGGI (kept out of the counts), 5 never operated.

Reconciliation: the World Bank reports 87 instruments in force on 1 April 2026 (47 taxes, 40 ETSs). My in-force set is 86: it drops Hungary (repealed July 2026) and Saskatchewan (paused), and adds the Boulder climate tax, which the World Bank does not list. **Pass.**

Of the 117: 86 in force, 15 replaced by a linked or successor system, 16 reversed (8 by legislature, 4 by executive, 3 by courts, 1 pilot that lapsed).

| Group | n | Reversed | Replaced | In force | Instrument-years | Reversals per 100 years |
|---|---|---|---|---|---|---|
| household_visible = yes | 29 | 7 (24%) | 3 | 19 | 380 | 1.84 |
| household_visible = no | 88 | 9 (10%) | 12 | 67 | 703 | 1.28 |
| covers_road_fuel = yes | 40 | 10 (25%) | 5 | 25 | 435 | 2.30 |
| covers_road_fuel = no | 77 | 6 (8%) | 10 | 61 | 648 | 0.93 |
| national | 59 | 6 (10%) | 4 | 49 | 670 | 0.90 |
| subnational | 57 | 10 (18%) | 11 | 36 | 391 | 2.56 |
| tax | 62 | 10 (16%) | 5 | 47 | 640 | 1.56 |
| allowance ETS | 35 | 4 (11%) | 5 | 26 | 341 | 1.17 |
| baseline-and-credit | 20 | 2 (10%) | 5 | 13 | 101 | 1.98 |

Sensitivity of the visible / not-visible comparison (share reversed, two-sided Fisher p, uncorrected):

| Variant | Visible | Not visible | p |
|---|---|---|---|
| Base | 7/29 | 9/88 | 0.07 |
| Without Canada | 3/22 | 7/73 | 0.69 |
| National and supranational only | 3/22 | 3/38 | 0.66 |
| Taxes only | 7/29 | 3/33 | 0.17 |
| Started 2020 or earlier | 7/24 | 6/51 | 0.10 |
| Canada's three April 2025 consumer endings counted as one | 5/27 | 9/88 | 0.31 |
| Without court cases, Saskatchewan, Mexico pilot, low-confidence rows | 6/26 | 5/80 | 0.02 |
| State of Mexico and UK CRC recoded as reversals | 7/29 | 11/88 | 0.15 |
| Borderlines, Australia 2012 and Boulder recoded visible | 8/36 | 8/81 | 0.09 |
| Among instruments that cover road fuel | 7/27 | 3/13 | 1.00 |

The last line matters. Once road fuel is covered, being a labelled charge rather than an upstream allowance makes no measurable difference.

**The 16 reversals**

| Instrument | Years | How | Visible | Governing party changed first |
|---|---|---|---|---|
| Australia carbon pricing mechanism | 2012-2014 | legislature | no | yes |
| Alberta carbon levy | 2017-2019 | legislature | yes | yes |
| Ontario cap and trade | 2017-2018 | legislature | no | yes |
| British Columbia carbon tax | 2008-2025 | legislature | yes | no |
| Canada federal fuel charge | 2019-2025 | executive, then statute | yes | no (new leader) |
| Northwest Territories | 2019-2025 | executive, large emitters kept | yes | not applicable |
| Saskatchewan industrial system | 2019-2025 | executive pause | no | no |
| Slovenia | 1996-2022 | executive, reinstated 2023 | yes | yes |
| Hungary CO2 quota tax | 2023-2026 | legislature, retroactive | no | yes |
| Italy | 1999-2004 | frozen 2000/01, cancelled 2004 | yes | no at the freeze, yes at cancellation |
| Baja California | 2020-2021 | court | yes | no |
| Tamaulipas | 2022-2023 | legislature, reinstated 2024 | no | yes |
| Washington Clean Air Rule | 2017 | court | no | no |
| Oregon CPP | 2022-2023 | court, reinstated 2025 | no | no |
| Mexico pilot ETS | 2020-2022 | lapsed | no | no |
| Montgomery County, Maryland | 2010-2012 | repealed after a court ruling | no | no |

**Same government, two instruments.** In four Canadian cases one government removed the consumer charge and kept the industrial price: Alberta 2019, federal 2025, British Columbia 2025, Northwest Territories 2025. This holds party constant and is the best evidence in the file for a design effect. Three cautions: all four are Canadian; federal law kept requiring an industrial price; and industrial systems charge only emissions above a benchmark, so they also cost payers less on average. Saskatchewan, which paused its industrial system, points the other way.

**Counterexamples to "visible charges die"**: 19 visible instruments remain, including Finland (1990), Norway and Sweden (1991), Denmark (1992), Switzerland (2008), Iceland and Ireland (2010).
**Counterexamples to "hidden charges live"**: Australia, Ontario, Hungary, Tamaulipas and Saskatchewan. Two more non-visible instruments are under announced abolition: UK Carbon Price Support (April 2028) and the Netherlands industry levy (delayed to January 2028, search summary only).

**Survival is not the same as working.** France's rate "has remained unchanged since 2018". Austria kept its price and abolished the dividend in 2025.

**Reversal is often not final.** Slovenia, Tamaulipas and Oregon reinstated; New Jersey and Virginia left RGGI and rejoined.

**Party exposure check (exploratory).** For 34 national instruments in countries covered by ParlGov (party data to June 2023; Canada extended to April 2025), monthly exposure gives 4 reversals in 382 instrument-years:

| Exposure | Years | Reversals | Per 100 years |
|---|---|---|---|
| Within 24 months of a new prime minister's party | 129 | 2 | 1.55 |
| Otherwise | 253 | 2 | 0.79 |
| Prime minister's party right of centre | 237 | 3 | 1.27 |
| Left of centre | 145 | 1 | 0.69 |
| Visible | 217 | 3 | 1.38 |
| Not visible | 165 | 1 | 0.61 |

Party change and visibility have similar raw ratios (about 2 to 1), and four events cannot separate them. Most of the exposure was survival **through** party change: 254 of 382 instrument-years were under a prime minister from a different party than the one that started the instrument.

### B. Net wealth taxes, OECD since 1980

File: `data/L3_wealth_taxes.csv`, 18 rows (16 counted spells; Ireland ended in 1978, Italy not established). 12 of 16 spells ended; Norway, Switzerland, Spain (second spell) and Colombia remain.

| Prime minister's party at repeal (ParlGov) | Cases |
|---|---|
| Social democratic | Austria 1994, Denmark 1997, Netherlands 2001, Spain 2008 |
| Centre or centre-right, social democrats in cabinet | Finland 2006, Luxembourg 2006 |
| Centre-right, no social democrats | Germany 1997 (court ruling), Iceland 2006, Sweden 2007, France 2018 |

Only Sweden 2007 and France 2018 clearly followed a new governing party in opened sources. This is a population where party does **not** explain repeal well. Perret (2021) points instead to narrow bases, avoidance and exemptions that made the taxes look unfair. That supports a design account, but her evidence is comparative narrative, not a test against survivors.

Popularity did not protect the French tax: support was "in the range of 60-80 per cent between 1986 and 2018". These taxes are visible to few people and were still repealed, so mass visibility is not the common cause. Concentrated, mobile and organised payers are another route to repeal.

### C. Soda taxes and congestion charges

File: `data/L3_ssb_congestion.csv`, 37 rows.

- **US local soda taxes, believed complete:** 10 adopted, 1 repealed (Cook County, after four months, by the board that adopted it, 15-2). Berkeley voters doubled theirs in November 2026. Continued operation in 2026 was not separately confirmed for five of the nine survivors.
- **National soda taxes: stopped, not a full population.** WHO counts 116 countries with a national excise at July 2024 and I found no source listing repeals. Known repeals: Denmark (2014, after about 80 years), Norway (2021, after 40 years), Israel (2023, about one year). No rate can be computed.
- **US state soda excises: not a full population.** Washington's 2010 tax was repealed by voters (60.44%); West Virginia's has ended.
- **Congestion charges, near-complete:** 12 spells: 9 in force (Durham and Valletta not confirmed for 2026), 1 repealed (London Western Extension), 1 closed on schedule (Trondheim 2005), 1 replaced (Milan Ecopass). At least 5 proposals or pilots died before permanent operation (Hong Kong, Edinburgh, New York 2008, Manchester, West Midlands).
- **Useful contrast:** London's new mayor removed the Western Extension and kept the core zone. Same charge, same party change, different outcome; the extension was four years old and the core eight.
- **Attitudes moved after operation in Stockholm**, "from 2/3 against the charges to more than 2/3 in favor". The incoming centre-right government made the charge permanent. Eliasson argues self-interest and beliefs about effects explain only a minor part of the shift.

### D. Existing research on durability

Access: F = full text, A = abstract, S = search summary or institutional summary only.

| Study | Sample | What predicted survival or repeal | Design or party? | Access |
|---|---|---|---|---|
| Berry, Burden & Howell 2010 | 2,059 US federal programs, 1971-2003 | "when the enacting majority party loses an average of 10% of seats across the two chambers, the marginal probability of death approximately doubles"; a 10% gain cuts it by 80%. Presidential party change: no effect. About 1% terminated per year in the first decade | **Party.** "there do not appear to be large differences in the durabilities of different types of programs". Exceptions: larger initial budgets protect, insurance programs last longer, loans die more | F |
| Ragusa & Birkhead 2015 | Major US repeals 1877-2012 (89 repeals, S) | "the partisan factors in our model have the greatest overall effects on the probability of repeal"; tax laws are "among the most likely to be repealed" | **Party**, plus policy domain | F (authors' summary) |
| Ragusa 2010 | Landmark US laws 1951-2006 | Divided government lowers repeal | Institutions | S |
| Maltzman & Shipan 2008 | Significant US laws | "laws originally crafted by diverse political coalitions are less durable than those crafted by strong, unified coalitions"; later politics and law-specific factors also matter | Both. Contradicts "bipartisan laws last" | A |
| Texas dissertation 2018 | 268,935 US Code provisions, 1789-2012 | Long deliberation, multiple committees and open rules predict durability, "conditional on changes in control of Congress" | Both. Contradicts Maltzman & Shipan on compromise | A |
| Program terminations study 2022 | US federal, survey and budget data | Party control and the President's budget mattered; performance ratings "did not seem to influence the likelihood of terminations" | **Party**, not merit | A |
| Martinez-Alvarez and others 2022 (PNAS) | Fuel taxes and subsidies, 155 countries, 1990-2015 | Where leaders appeared to matter, reforms returned to earlier levels "within the first 12 mo 62% of the time, and within 5 y 87% of the time" | **Neither party nor leader.** Holds "regardless of the leader's age, gender, education, or political ideology" | A |
| Impact assessment study 2021 | More than 2,500 laws in France, Hungary, Italy, UK, 2006-2012 | Prior impact assessment associated with stability, most when party power shifts | Design or process **survives** party change (association) | A |
| Japanese sunset laws 2020 | All 208 postwar sunset laws | About half did not expire on schedule; up to 12 extensions; subsidy provisions and initial terms of 5+ years predict survival | Design: sunsets often do not end programs that create beneficiaries | A |
| Campos & Horvath | Transition economies | Different forces reverse different reforms: strikes raise price-liberalisation reversals | Neither | F (partial reading) |
| Mildenberger and others 2022 | Canada five-wave panel; Swiss survey | Low awareness and underestimation of rebates; information had modest or negative effects | **Party** identity over rebate design | S |
| Fremstad and others 2022 | US and Switzerland survey experiment | Rebates raise support, but with political messages the effects "are dampened or eliminated" | Design effect **removed by partisan contest** | A |
| Minnesota school referendums 2026 | 922 referendums, 2008-2023 | Renewing a tax wins 13.0-15.2 points more than an equivalent new tax | Status quo framing | A |
| Eliasson 2014 | Stockholm opinion | Support rose after operation | Experience and reframing | F (partial reading) |
| Stokes 2016 | Ontario wind siting | Incumbent lost about 4-10 points near turbines | Concentrated local costs | S |
| Patashnik 2008 | US case studies | Reforms last when they rebuild interests around them | Design through feedback; cases, not a population | S |
| Perret 2021 | OECD wealth taxes | Narrow bases, avoidance, ideas, interests | Design, narrative evidence | F |

**Evidence against design mattering once party is counted.** It is substantial. The best full-population study (Berry and others) finds seat loss dominant and program type mostly irrelevant. Ragusa and Birkhead rank party factors first. The 2022 terminations study finds performance does not matter. The rebate experiments show a design effect disappearing under partisan messaging.

**Evidence against party being the whole story.** The PNAS study finds ideology irrelevant to fuel-price reversals in 155 countries. Wealth-tax repeals crossed party lines. The federal and British Columbia carbon taxes were removed by the parties that were defending them. The four Canadian split decisions hold party constant.

**A reading that fits both** (hypothesis, not a finding): design affects which rules become worth attacking; party competition and price shocks decide when the attack succeeds. Testing it needs party exposure for every survivor, including subnational ones.

## What was not established

- **Rebate comparison is unusable as a statistic.** `rebate_or_dividend` is unknown for 104 of 117 instruments, and I looked harder at instruments that ended. The 5 of 8 figure in the data must not be quoted as a rate.
- Party change is coded only for ended instruments, plus the 34-instrument national check. No subnational exposure data.
- `household_visible` was coded by one reader. Albania, Andorra, Israel and Liechtenstein are weakly sourced.
- The two groups differ in more than visibility: age, region, price level, and national or subnational status. No adjusted model was fitted because 16 clustered events cannot support one.
- 2026 prices were read by pixel from a World Bank chart (about +/- 1 USD). 2025 table values are in `price_2025_quote`.
- Rows with a secondary source: Italy, Northwest Territories, Denmark's quota system, NSW and ACT schemes, the 2002 UK ETS, Quebec's 2007 duty. Several party-change and start-year notes are marked as background knowledge in the CSVs and need a source before use.
- World Bank lists miss abolished schemes. I added Italy 1999, Montgomery County, Boulder, UK CRC, NSW, ACT, UK 2002, Denmark 2001 and Norway 2005. Others may be missing, most likely small or voluntary ones; missing dead schemes would bias survival upward.
- IMF and OECD work on structural-reform reversals was found but the sites refused access, so no numbers are reported.
- Sites that refused automated access and were not worked around: World Bank dashboard, OECD wealth-tax report pages, IEA, Carbon Pulse, IMF PDFs, Cato, IZA paper 142.

## Next checks that would change conclusions most

1. Code governing-party change for all 117 instruments, then test party and visibility together with Canada as one cluster.
2. Have a second reader code `household_visible` without knowing outcomes.
3. Code effective price paid per household, to separate visibility from size of burden.
4. Build the national soda-tax population from the World Bank SSB database, which was not reached here.
