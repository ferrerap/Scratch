# Line 3b plan: is silent erosion in US law one-sided?

Written 07:05 UTC, 2026-12-24, after downloading the US Code but before opening it.

## Why
The first drift result (rules losing 36% to 81% of real value) used a hand-picked list. That cannot show whether drift is general, or whether it favours one side. The US Code is a full population of federal dollar amounts.

## Question
When Congress writes a dollar amount into permanent law, which kinds does it protect from inflation, and who gains when the others erode?

## Data
All titles of the US Code, official XML, current through Public Law 119-162 (12 December 2026). Unit: a dollar amount in operative section text. Excluded: authorisations of appropriations, amounts in notes, repealed sections, one-off grants or claims, coin and land sales, amounts that are only examples.

## Method
1. Extract every dollar amount with its sentence, section, amendment notes and any inflation wording in the section.
2. Draw a random sample of amounts, one per section, with a fixed seed.
3. Coders (agents) read the section text and notes and record:
   - in_scope (yes/no, reason)
   - type: penalty_fine / liability_or_bond_minimum / liability_cap / specific_tax_or_fee / tax_threshold_or_exemption_or_deduction / benefit_or_wage_level / eligibility_limit_income_or_assets / regulatory_coverage_threshold / public_payment_or_loan_limit / other
   - gains_when_eroded: who gains if the amount stays fixed while prices rise: payer_or_regulated_party / government_or_public / neither_clear
   - indexed: yes_in_section / yes_by_other_law / no
   - year_set: the year this amount was last set, from the amendment notes
4. A second coder repeats a random third of the sample.

## Predictions, stated now
- P1: fewer than half of in-scope amounts are protected from inflation.
- P2 (one-sidedness): amounts whose erosion helps the payer or regulated party (fines, minimum liability cover, unit taxes and fees, minimum wages) are indexed less often than amounts whose erosion hurts the payer (tax thresholds, exemptions, contribution limits).
P2 counts as supported if the gap is at least 15 percentage points with p below 0.05; as contradicted if the gap runs the other way by the same margin; otherwise not established.
- Also reported: median real loss since the amount was last set, by type.

## Known limits
- Civil penalties outside the tax code are adjusted by agencies under a separate 1990/2015 law, so the text alone will look un-indexed. Coders are told this and use yes_by_other_law.
- Counting amounts ignores how much money each one governs.
- Federal statutes only. Amounts set by regulation are missed.

## Sampling refinement (07:06 UTC, after counting amounts by title, before reading any)
About 6,600 sections hold a dollar amount. Tax law (title 26) holds 505 of them. The sample is stratified so both sides of P2 are represented: 120 sections from title 26 and 240 from all other titles. Rates are weighted back to the population. Amounts with appropriation wording in the same sentence are dropped before sampling.
