# L2 health and care dataset: notes

File: `data/L2_studies_health.csv`. 89 studies, 241 study-by-outcome rows. 49 studies have both a paid/enforced and an unpaid outcome.
Access by study: 28 full text (or full working-paper text), 61 abstract only. No row relies on a source that was not opened.
Every `quote` was machine-checked as a substring of the text downloaded in this session (after normalising spaces, hyphens and ligatures).
The target was 25-45 studies. More were kept because dropping some would have meant selecting; abstract-only rows are thinner, so filter on `access` for a stricter set.

## Read before using
1. **Cost and volume rows.** 31 rows are spending, price, volume or margin. Their note starts "COST/VOLUME/PRICE ROW". They are coded paid = yes when they are the billing basis. Analyse them separately from health or service quality.
2. **Paid does not mean strongly paid.** US hospital penalties are a few percent of payment or less. Outcomes are coded paid only when they counted for more than half the study period; exceptions are marked "PARTIAL PERIOD" or "PARTIAL".
3. **Independently measured is a weak test here.** US outcomes in payer claims or death records are coded yes, even if nobody looked at them. It is coded no where no one attributed the result to the provider at the time (Stockholm ambulances, Swedish municipal mortality, UK 1990s heart attack deaths). A sharper variable would be "published or used by the payer".
4. **Reversed treatment.** Minchin 2018 studies *withdrawal* of payment. Flip its signs, or drop it, when testing "incentive strengthened". Eliason 2023 (dialysis bundling) removes a per-unit fee and adds a fixed price.
5. **Sign "null"** means not significant at 5%, not proof of no effect. For abstract-only economics papers the sign follows the authors' wording.
6. **Overlap.** Studies share data: Ryan 2017 and Figueroa 2016; Pozniak 2022 and Teshale 2021; Sutton 2012 and Kristensen 2014; Bonfrer 2014a and b; the PE hospital papers; Finkelstein 2018 and Einav 2020; Jha 2012 and Lindenauer 2007. Rows are not independent.

## Simple counts (vote counts, not effect sizes; cost/volume rows and Minchin 2018 excluded)
| Group | Outcome | benefit | null | harm |
|---|---|---|---|---|
| Ownership change or type (public to private, for-profit, PE, chain) | paid/enforced | 4 | 6 | 7 |
| same | not paid | 9 | 22 | 29 |
| Pay for performance | paid | 30 | 35 | 2 |
| same | not paid | 8 | 19 | 9 |
| Payment formula and competition | paid | 4 | 2 | 3 |
| same | not paid | 7 | 6 | 5 |

Harm share under ownership change is 41% for paid (7 of 17) and 48% for unpaid (29 of 60). That is a small gap from a small, weakly coded paid group, so it does not support a strong claim that paying for an outcome protects it from ownership effects. In pay for performance the harm share is 3% versus 25%.

## Coverage by frame item
1. **PE:** Borsa 2023 was used as a frame, plus a search for later work through 2026. 18 PE studies and 3 chain or merger studies (nursing homes, hospitals, urology, retina, primary care, home health, hospice, dialysis, IVF). Most of the 55 studies in Borsa were not opened one by one.
2. **For-profit versus nonprofit:** 4 meta-analyses (cross-sectional studies pooled), 2 US conversion studies, hospital privatisation, dialysis IV, hospice entry.
3. **Outsourcing:** Sweden (ambulances, elder care, home care) and England (outsourced spending, private surgical centres). No eligible causal study was found for Norway or Denmark; Italy yielded only an ecological study.
4. **Pay for performance:** QOF, Advancing Quality, Premier, HVBP, readmission penalties, hospital-acquired conditions, non-payment, nursing home, SNF, home health, dialysis QIP, home-dialysis RCT; LMIC trials or DiD in Rwanda, DR Congo (2), Nigeria, Cameroon, Afghanistan, Burundi (2), Zimbabwe, Zambia, Burkina Faso, India, China (2), Cambodia.
5. **Payment formula and competition:** US PPS, coding response, SNF PPS, dialysis bundle, fee changes, joint-replacement bundles, Norway and England price changes, English and US hospital competition, Medicaid managed care, Medicare Advantage.

## Not reached
- Most individual studies listed in Borsa 2023 and Diaconu 2021 (Cochrane, 59 studies).
- PE in dermatology, anaesthesia, gastroenterology and dentistry; the Dutch PE nursing home work.
- RBF trials in Tanzania, Philippines and others; Maryland global budgets; accountable care organisations; Kahn/Rogers PPS studies.
- Causal evidence on for-profit dialysis or hospitals in Germany and other social-insurance systems.
- Search was by PubMed, OpenAlex and author pages. NBER, Oxford, Wiley and AEA pages refused automated access; author copies or indexed abstracts were used instead.

## Excluded, with reason
- **Not an incentive change:** Abaluck 2021 (mortality differences among Medicare Advantage plans).
- **No comparison group:** Gupta 2018 JAMA Cardiology (readmission penalties, heart failure; found lower readmission and higher mortality); Norouzi 2020 (dialysis closures).
- **Cross-sectional or panel comparison of owner types:** Winblad 2017, Broms 2018 and 2023 (Sweden), Dalrymple 2014, Brunelli 2014 (US dialysis; difference disappears with fuller adjustment), Bach-Mortensen 2024 and 2026 (care-home closures England, Denmark), Holum 2016 (Norway, higher satisfaction under tendering).
- **Ecological:** Quercioli 2013 (Italy; more private spending went with higher avoidable mortality).
- **Transparency, not payment:** Strumann 2022 (Germany).
- **Narrative reviews:** Alayed 2024 (privatisation), Samaan 2024 (dialysis).
- **No clear good direction, or duplicate data:** Cerullo 2021 (service lines), Braun 2023 (hospice case mix), Coe and Rosenkranz (hospice cap), a second Kannan and Song paper (2025).

These exclusions remove mostly unfavourable ownership comparisons, plus two favourable or null ones.

## Doubtful codings (29 rows marked "DOUBTFUL" in notes)
- **Weak design, kept:** Goodair 2022 (area panel, no shock), Wadhera 2018 (no control group), Kim 2024 (county enrolment changes), Zuckerman 2016 (time series, significance not in abstract).
- **Paid status unclear:** nursing home deficiencies and staffing; Kannan 2023 hospital-acquired conditions (small penalty, provider coding); mortality in Sutton 2012 and Gupta 2021; Cameroon and Afghanistan quality items; DR Congo technical quality; Medicaid quality.
- **Good direction unclear:** home visits per episode, more patients seen, emergency treatments recorded, caesarean births in Zimbabwe, elective care volume (Clemens and Gottlieb).
- **Sign depends on comparator:** Nigeria and Zambia. Payment by results beat "no programme" but mostly not the same or half the money given without conditions. The CSV codes Nigeria quality and vaccination and Zambia births against unconditional money. Nigeria paid twice as much in the results arm, which favours it.
- **Conflicts between studies:** conversions and mortality (Picone 2002 harm, Joynt 2014 null); readmission penalties and mortality (Gupta 2021 benefit for heart attack, Wadhera 2018 harm for heart failure and pneumonia); DR Congo (Huillery and Seban harm, Shapira 2023 benefit).
- **Setting facts from general knowledge** rather than the study are flagged in `notes`; check them before relying on `setting_neutral` for those rows.
