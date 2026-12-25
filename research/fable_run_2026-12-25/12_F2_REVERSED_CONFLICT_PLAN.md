# F2 plan: reversed conflict

Fixed 2026-12-25 before any search.

## Question
When the basis on which a provider is paid changes, does asking "does the new basis make it pay better or worse than before to let this outcome slip?" predict which outcomes get worse and which get better?

The 24 December run suggested this after seeing three health studies. This is the first planned test.

## Studies
- Field studies with a credible comparison (randomised, natural experiment, before and after with a comparison group, instrument, discontinuity, provider panel around a change, matched comparison).
- The treatment is a change, or a designed comparison, in the unit the provider is paid for: per item, visit, day, hour or cost incurred; per case, episode or job; per person per period; salary or fixed budget; a price cap; or a blend.
- Excluded: pay tied to measured results, laboratory experiments with students, simulations, reviews, simple cross-sections, and every study already used in this project.
- Two collectors (health care; other sectors) follow a query list fixed below, take results in order, and record every outcome the abstract reports, up to six per study, in order of appearance. Collectors are not told the prediction.
- Stop rule per collector: 40 studies or 50 minutes.

## Query lists
Health: fee-for-service to capitation physicians effect; salaried versus fee-for-service physicians quality; capitation payment primary care reform outcomes; prospective payment system introduction quality of care outcomes; per diem to case-based hospital payment reform effect; diagnosis-related groups introduction mortality readmission; global budget hospital payment effect quality; bundled payment dialysis prospective payment outcomes; home health prospective payment visits outcomes; nursing home prospective payment staffing quality; Medicaid managed care capitation mandate health outcomes; dentist remuneration fee-for-service capitation salaried; blended payment physicians mixed remuneration effect; cost-based reimbursement to prospective payment effect; episode-based payment post-acute care outcomes; payment reform capitation hospital effect China Thailand.

Other sectors: flat fee versus hourly attorney compensation indigent defense outcomes; legal aid fixed fees lawyers effort outcomes; cost-plus versus fixed-price contracts performance quality; time and materials fixed price software contracts quality; price cap regulation service quality rate-of-return; incentive regulation electricity distribution service quality; piece rate versus hourly pay quality field experiment; commission versus salary sales compensation customer outcomes; financial advisers commission ban fee-based advice quality; real estate agents flat fee commission outcomes; per diem versus fixed payment contracts social services providers outcomes; fixed-price contracts defense procurement quality schedule; pay per mile versus hourly pay truck drivers safety; flat-rate pay mechanics hourly repair quality; highway construction contracts lump sum unit price cost-plus quality delays; piece rates agriculture workers injuries quality; home care workers paid per visit versus per hour quality.

## Blind coding
Two Fable coders see only a neutral description of the setting (old basis, new basis, other rule changes) and each outcome with its good direction. Results, names, places and dates are hidden. For each outcome they code:
- neglect_change: compared with the old basis, does the new basis make it more or less rewarding to do less on this outcome or let it get worse? more / less / same / unclear
- type: hurt mainly when the provider does too little for each client (U), too much (O), or neither (X)
- hard: an objective final result for the client or the public, yes or no
- forecast: the coder's own guess of the finding
- recognised, and whether the wording hints at the result

## Tests
Frame for all tests: outcomes with a good direction that are not activity volume, spending or price; studies neither coder recognises and that this project has not used.

- **T1a (primary).** Predicted harm = share of coders answering "more". Balanced accuracy for harm, study-weighted, permutation over studies. **Supported** if at least 0.60 with p below 0.05 and at least 30 studies. **Not supported** if below 0.55 or p is 0.05 or more. Otherwise suggestive.
- **T1b.** The same for benefit, with predicted benefit = share answering "less".
- **T2 (mechanical).** Order the bases from fine to coarse: per item or cost, per case, per person, salary or budget. Moving coarser predicts harm for U outcomes and benefit for O outcomes; moving finer predicts the reverse. Report the share of non-null results that match, and the harm rate in each cell.
- **T3 to T6 (descriptive).** Hard outcomes only; health against other sectors; blends against pure bases; with and without a stated safeguard.
- **Check.** Activity volume should fall when the basis becomes coarser.
- An independent reader rechecks the recorded direction of about 40 rows against the source.

## What would change our view
- T1a not supported: the direction of a payment change does not tell us which results will suffer, and the "reversed conflict" explanation is dropped.
- U outcomes rarely harmed under coarser pay: flat pay cuts activity without detectable harm, so the worry about neglect under flat pay is overstated.
