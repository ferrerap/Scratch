# Line 5 findings: does removing the conflict of interest work?

Opus run, 2026-12-24. Plan 09_L5_REMOVE_CONFLICT_PLAN.md was fixed before searching, 10_FINAL_OUTCOME_CHECK_PLAN.md before the follow-up check. 62 studies, 149 rows. Shares of studies, not effect sizes.

## Answer
**Cutting the link between a decision and the decider's own gain usually corrects that decision. It does not reliably leave people better off, and the money often finds another route.**

| Outcome | Studies | Improved | Worse |
|---|---|---|---|
| The targeted decision (prescribing, steering, rating, lending) | 41 | 76% (64% to 87%) | 2% |
| Welfare: health, returns, defaults, pollution, crime* | 17 | 35% | 29% |
| Where a shift to another channel or lost access was reported | 29 | | 23 of 29 got worse |

*Sorted by two readers who saw no results.

## Predictions
- **R1, the decision improves in at least 65% of studies, interval above 50%: supported.** It holds on each search route (81% and 72%) and without doubtful studies (78%).
- **R2, final outcomes improve less often, by at least 15 points: supported as written** (34% against 76%), but ten or so of those rows measured spending. On welfare alone the gap to behaviour is 25 points, p = 0.06.
- **R3, side effects in at least a third: supported** (23 of 29). Authors choose what to report.
- **R4, full removal beats flatter pay: not supported** (76% against 78% on the decision).

## The follow-up check corrected my first reading
I suspected that fixes change behaviour without reaching people. **Across Lines 4 and 5 together that is not established:** welfare improved in 59% of studies and targeted behaviour in 58% (p = 0.88). For Line 4's safeguards, welfare did slightly better (67% against 57%, p = 0.17). The shortfall is confined to conflict removal, mostly in health care:
- Health care: welfare improved in 1 of 8 studies and got worse in 4 of 8. The one improvement is a simulated ban.
- Other sectors: improved in 5 of 9, worse in 1. Examples are pollution after auditors were assigned independently, loan defaults after volume pay ended, and client portfolios under flat fees.

## A likely reason, suggested by the data and not tested
Three of the four health studies with worse results replaced volume pay with salary, per-diem or fixed payment (Quebec hospital specialists, Norwegian GPs, and US Medicaid mental-health care, where the outcome was jail use). **Flat pay does not remove the conflict; it reverses it.** The provider now gains by doing less. That fits Line 2: what matters is who gains if the outcome gets worse, under the new rule as well as the old one. The fourth compares physician-owned cardiac hospitals with others and cannot separate ownership from specialisation.

Money also moves. Chinese hospitals barred from marking up drugs cut drug spending, while spending on tests and services rose enough to offset most of it.

## Limits
- Nearly all designs are moderate: 58 of 62 studies. Half were read as abstracts only.
- Many decisions have a debatable good direction (10 of 20 audited). Fewer treatments can mean less waste or less care.
- Of the null results on welfare and similar outcomes, almost none was precise enough to rule out a real effect.
- Several studies overlap: two on one Beijing pilot, two on one Quebec reform. Two studies of commission bans in finance disagree.
- No usable causal study was found for investor-paid credit ratings, Australian advice reform or US college recruiters.
- One collector fetched one paper by another route after a refusal, then deleted it and used only the public abstract.

## Checks
Independent readers agreed on 32 of 35 effects in the first audit and 87 of 90 in the second, which covered Lines 4 and 5. Differences concern which direction counts as good. Outcome labels: 96% agreement.

## Files
Data: L5_*.csv, final_*.csv. Output: L5_output.txt, L5_output_strict.txt, L5_final_output.txt. Code: L5_*.py.
