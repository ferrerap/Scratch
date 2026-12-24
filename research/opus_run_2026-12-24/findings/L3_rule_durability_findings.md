# Line 3 findings: how aligning rules fail after they are adopted

Opus run, 2026-12-24. Version 2 (replaces the 07:14 UTC copy on Drive). Drift sample: two coders, close agreement. Carbon table: second blind coder and an independent check of 35 outcomes, 16 reversals included.

## Main results

**1. Silent erosion is the normal state of US federal law, not the exception.** [original analysis]
We drew a random sample of 360 dollar amounts from the full US Code (one per section, from 5,096 sections left after spending authorisations were removed). 313 were real rule amounts: fines, fees, tax limits, thresholds, benefit rates, loan and pay ceilings.
- About 20% are protected from inflation (95% interval 15% to 25%).
- The typical unprotected amount was last set in 1996 and has lost 53% of its real value (interval 51% to 61%).
- About 58% of unprotected amounts have lost more than half.

**2. Our prediction that erosion favours payers was wrong.** [prediction P2, contradicted]
We predicted that amounts whose erosion helps the paying or regulated party (mostly fines) would be protected less often than amounts whose erosion hurts them (mostly tax thresholds). The gap runs the other way: 36% against 17% (difference 19 points, interval 6 to 33, p = 0.01).

**3. One general law explains most of that.** [exploratory, seen after the result]
| Amounts whose erosion helps | Protected by their own section | Protected by another law | Total |
|---|---|---|---|
| the payer (mostly fines), n = 120 | 8% | 28% | 36% |
| the public purse or coverage of the rule (mostly tax limits and size thresholds), n = 95 | 13% | 4% | 17% |
| nobody; a recipient loses (benefits, loan and pay ceilings), n = 77 | 7% | 1% | 8% |

Section by section, Congress rarely protects anything (7% to 13%). The Federal Civil Penalties Inflation Adjustment Act, as amended in 2015, covers agency-enforced civil fines across the Code at once. Fines it does not reach stay exposed: 32 of 33 sampled tax-code fines are unprotected, with a median loss of 73%.

Criminal fines need care. Most criminal amounts in the sample (often $1,000 or less) are overridden by 18 USC 3571, which lets courts fine up to $250,000 for an individual's felony and $100,000 for a serious misdemeanor. So their loss on paper overstates the practical loss. But the general amounts date from 1984 to 1987, are not indexed either, and have lost about 66%. The same section also allows a fine of twice the gain or loss. That form never erodes, because it scales with the offence.

**4. The general fix has a single point of failure, and it failed this year.** [verified in the original memo]
The 2015 law ties the yearly rise to the October price index and gives no fallback. The autumn 2025 shutdown meant that index was never produced. OMB memo M-26-11 (17 April 2026) then cancelled the 2026 rise for every agency.

**5. Automatic protection can also be repealed.** Missouri's 2025 law HB 567 removed the price indexing of the minimum wage that voters had approved in 2024. In November 2026 Missouri voters passed an amendment limiting lawmakers' power to overturn citizen-made laws (news search summary; not opened in an official source).

**6. "Hide the charge from households" is not established as a durability rule.** [earlier claim not supported]
Dossier 02 says firm-level carbon caps survive where visible consumer charges fail. Across all 117 carbon-pricing instruments that ever operated:
| | Visible to households | Not visible |
|---|---|---|
| All: share reversed | 7 of 29 | 9 of 88 (p = 0.07) |
| Without Canada | 3 of 22 | 7 of 73 (p = 0.69) |

A second coder, who worked from design facts only, agreed on visibility for 114 of 117 instruments. With that coding and independently checked outcomes the comparison is weaker still: 6 of 32 against 9 of 85 (p = 0.35), and 3 of 24 against 7 of 71 without Canada (p = 0.71).

The pattern is mostly Canada. A model that also allows for age, Canada and level of government leaves a wide, inconclusive range (odds ratio 2.3, p = 0.17). So the claim is not refuted either. In four Canadian cases one government dropped the consumer charge and kept the industrial price, which is the best evidence for it.

**7. Rules are most fragile early.** [exploratory] 10 of the 16 carbon reversals came within three years of the start: 3.3 per 100 instrument-years, against 1.3 in years 3 to 8 and 0.5 after that. Part of this is sorting, because weak schemes die first. Two of the 16 are arguable: the Northwest Territories tax still applies to large emitters, and Mexico's pilot rules may still govern.

## What this means for the wider question
- "More reliably" has a cheap, neglected component: how amounts are written. A general indexing statute did what hundreds of separate sections did not.
- Good design for it, on this evidence: cover a whole class of amounts by default, name a fallback index, and set the start value deliberately. Where possible, state the rule as a share of gain, harm or price, so that no index is needed. [inference]
- Erosion does not run in one political direction. It loosens fines and minimum cover, but tightens tax thresholds and shrinks benefits.
- Party loss, not program design, is the strongest predictor of outright repeal in the best US study (Berry, Burden and Howell 2010, 2,059 programs).

## Limits
- Amounts are counted, not weighted by the money they govern.
- Coders assumed that civil fines outside the tax and customs titles are covered by the 2015 law. The coordinator read all 58 non-tax fines: at least 18 of the 23 marked as covered say "civil penalty" outright, and up to five are doubtful. Whether each agency actually publishes the adjustment was not checked. If it were zero, the gap in result 2 would close or reverse slightly (8% against 13%).
- For a quarter of unprotected amounts the year was a best reading. Using only confident years, the median loss is the same (53%).
- Titles that were recodified understate age.
- Agreement between coders was 95% or more on every field, but both are the same kind of model and may share errors.
- Whether an eroded amount matters depends on whether it still binds. We did not test that.

## Files
Plan 04_L3B_DRIFT_PLAN.md (fixed before the data were opened) and 04b_L3B_CODEBOOK.md. Data: L3b_sample.csv, L3b_codes_*.csv, L3b_coded.csv, L3_carbon_instruments.csv. Audit data: L3_visible_codes_second.csv, L3_fate_audit.csv. Code: L3_carbon_audit_merge.py, L3b_extract_usc.py, L3b_sample.py, L3b_analyse.py, L3_carbon_recheck.py. Tables and literature: L3_durability_evidence.md.
Sources: [US Code, through Public Law 119-162](https://uscode.house.gov/download/download.shtml); [OMB memo M-26-11](https://www.fec.gov/resources/cms-content/documents/OMB-Memo-Cancellation-of-Penalty-Inflation-Adjustments-for-2026.pdf); [Labor Department notice, 27 May 2026](https://www.govinfo.gov/content/pkg/FR-2026-05-27/html/2026-10456.htm); [Ballotpedia on HB 567](https://news.ballotpedia.org/2025/07/11/missouri-governor-signs-law-repealing-provisions-of-2024-paid-sick-leave-and-minimum-wage-ballot-initiative/); [Missouri Independent on Amendment 6](https://missouriindependent.com/2026/11/03/missouri-voters-approve-amendment-6-curbing-lawmakers-power-to-overturn-citizen-laws/).
