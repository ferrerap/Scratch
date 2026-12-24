# L2 notes: causal studies of strengthened profit/payment incentives, non-health sectors

Data: `data/L2_studies_other.csv` (199 rows, 93 study records). Retrieved 2026-12-24 from public web sources only.

## Read this first: limits that affect any use of the table

1. **Coding was not blind.** One coder wrote the setting facts and the codes `user_can_judge`, `outcome_paid_or_enforced` and `outcome_independently_measured` after seeing the results. Any correlation between those codes and `effect_sign` can be inflated by this. A blind recode from `setting_neutral` + `outcome_neutral` is needed before testing a theory.
2. **More studies than the 25-45 target.** The frame yielded more, and they were kept so that the choice would not follow results. Use the `ID=` tag in `notes` to restrict: strong 35 (RCT, lottery, RD, as-good-as-random), moderate 30 (DiD, IV, event study), weak 26 (matching or controls only, or design not visible), meta 1, unknown 1.
3. **Access:** 32 full text, 51 abstract, 9 secondary (through the Andersson-Jordahl-Josephson 2019 review), 1 not opened. For abstract and secondary records, setting details beyond the opened text are background knowledge and were not checked; each such row says so.
4. **`paid=yes, measured=no` never occurs.** Payment needs measurement, so the two codes are not independent. "Paid" also mixes payment, bid price, fines and dismissal threats.
5. **Sign for some studies is reversed by design.** In Duflo et al., Ding-Nakamura, Sokolinski and Barahona et al. the treatment WEAKENS the conflict of interest. `effect_sign` is for the treatment as run; `SIGN_IF_INCENTIVE_STRENGTHENED=` in `notes` is a mechanical flip, not a separate finding. `na` means the treatment is not a stronger or weaker incentive.
6. **Rows are not independent.** Same programme, several papers: Colombia vouchers (2), Israel teacher tournament (2), New York City bonus (2), Liberia (2), Sweden upper-secondary vouchers (2), DC scholarships (2 cohorts). Cluster by programme.
7. **Significance is often read from abstract wording.** Abstracts seldom give p-values.

## Descriptive counts (not a test)

Using the sign for a strengthened incentive, without cost and placebo rows (186 rows, 91 studies):

| Outcome | benefit | harm | null | na |
|---|---|---|---|---|
| Paid or enforced | 36 | 5 | 16 | 3 |
| Not paid, but measured by someone independent | 17 | 44 | 22 | 4 |
| Not paid, not independently measured | 20 | 12 | 6 | 1 |

Strong designs only (87 rows, 35 studies): paid 25 / 3 / 11; not paid 20 / 13 / 15 (benefit / harm / null).

The gap between paid and unpaid outcomes is smaller in strong designs. The strong set is dominated by teacher pay, vouchers and job placement; the harm rows sit mainly in moderate designs in finance, certification, prisons and higher education. Sector and design are therefore confounded.

## Results that do not fit a simple "paid improves, unpaid suffers" reading

- Unpaid outcomes improved: Andhra Pradesh teacher bonus (subjects without a bonus), Israel teacher tournament (earnings at about age 30), Argentina water (child deaths), Liberia (learning, though operators also had more money), Nashville grade 5 science and social studies.
- Paid outcomes fell or did not move: Portugal (national examination scores fell about half a standard deviation), New York City, Nashville overall, Punjab examination scores, French and German private job placement (worse than the public service), Danish and Swedish job placement (no difference).
- Private equity helped where outcomes are inspected or visible: Florida restaurant hygiene, workplace injuries, airports. A Danish thesis on restaurants finds no consistent effect (36 core units, low power).
- Brazil outsourced prisons: no quality deterioration, with public supervisors on site.
- The same Santiago bus incentive shortened waits and raised accidents.

## Sampling log

| Frame | How searched | Kept |
|---|---|---|
| 1. Outsourcing and contractibility | Full text of Andersson-Jordahl-Josephson 2019 and its study table; then original papers | 33 records in employment services, prisons, water, waste, cleaning, roads, transport, food distribution |
| 2. Education | OpenAlex and web search for vouchers, charter and for-profit operators, teacher pay, for-profit colleges | 36 records |
| 3. Policing, bail, other public services | OpenAlex and web search | 5 records |
| 4. Certification, audit, rating | OpenAlex and web search | 7 records |
| 5. Finance, sales, corporate, private equity | OpenAlex and web search | 12 records |

## Not reached

- Private probation: no causal study found.
- Rail with a causal design: Japan (Evans 2010) had no abstract available; UK evidence found was before/after.
- Food-safety audits paid by the audited plant, and the US poultry self-inspection programme: no causal study found.
- Bus tendering with causal quality measures.
- Branch sales targets of the Wells Fargo type: no causal study found.
- UK probation payment by results: only official descriptive evaluations.
- Originals of nine studies known only through the review, including Laun-Skogman Thoursie 2014.
- Hsieh-Urquiola 2006 (Chile vouchers): neither abstract nor text could be opened; the row has blank results.
- Sites that refused automated access (NBER, EconStor, some university repositories) were left alone; abstracts were used.
- No search in languages other than English, and no systematic search for unpublished nulls.

## Excluded

- Accountability without payment: Jacob-Levitt 2003, Jacob, Neal-Schanzenbach, Cullen-Reback, Figlio-Winicki, Deming et al. on Texas. Relevant to gaming but not a payment incentive.
- No change in incentive: Manthei-Sliwka 2019 (better information for bank managers), Pierce-Snyder 2008, Pierce-Toffel 2013.
- Laboratory only: Jones-Tonin-Vlassopoulos.
- Cross-sectional or descriptive: Cellini-Goldin 2014, Vlachos 2018, UK rail comparisons, Lu et al. on investor-paid ratings in China.
- Mills-Wolf 2017: same Louisiana programme and direction as Abdulkadiroglu-Pathak-Walters; not entered, to avoid double counting.

## Doubtful inclusions and codings

- Weak fit to "profit incentive": Heaton et al. (university-funded police, extra patrols), Anderson et al. (healthier meal vendor), Carlson-Lavertu and Cellini-Darolia-Turner (enforcement), Merilainen-Tukiainen (private providers in both arms), Martinelli et al. (incentive to pupils).
- Weak identification: Spivak-Sharp, Bales et al., Short et al., Hill-Welsch, Toffolutti et al., Courty-Marschke (design not visible in abstract), Larkin (no separate control group).
- Overlap with the health lane: Knutsson-Tyrefors (ambulances) and Toffolutti et al. (hospital cleaning). Remove duplicates before pooling.
- Mukherjee: the daily bed payment rewards LONGER stays. Time served is coded unpaid because timely release is not rewarded; "rewarded in the wrong direction" would be a better category.
- Sign by convention: drug arrests, tickets issued, loans made, test-preparation sessions, enrolment in barred colleges, inflows to funds.
- Jiang et al.: higher ratings are coded as harm. A later paper, seen only in a search result, argues that ratings became more informative.
- Rehwald et al.: the working paper finds equal cost; the review describes the later version as finding private provision dearer.
- Muralidharan-Sundararaman 2015: private schools matched public scores at under a third of the cost. Coding this only as "null" on scores understates it.
- Khan et al.: satisfaction and accuracy were paid in some arms only; pooled effects are coded unpaid.
- Bennett et al.: lenient vehicle testing is illegal but coded not enforced.
- Seeberg-Espedal is a master thesis.

## Checks run

- Every non-blank quote was matched automatically, ignoring spacing and punctuation, against the downloaded texts; none failed. The match shows that the words exist in a downloaded text, not that they support the code.
- A few sizes (for example the 27% control rate in Behaghel et al. and year or grade labels) come from the table or neighbouring text, not the quote.
- No second person or agent has checked the sign codes.
