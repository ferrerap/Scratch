# Line 4 findings: when profit conflicts with an outcome, what repairs it?

Opus run, 2026-12-24. Plan 06_L4_SAFEGUARDS_PLAN.md was fixed before searching. 289 candidate studies screened; 144 studies and 293 rows kept. Counts are shares of studies in which the at-risk outcome improved, not effect sizes.

## Answer
**Safeguards usually help, and they rarely make the protected outcome worse. The plan's main claim, that consequences beat information, is not established.** Audits with penalties stand out, but that comparison was not planned.

| Safeguard | Studies | Improved | Worse |
|---|---|---|---|
| Audit or inspection with penalties | 30 | 80% | 5% |
| Mission, ownership, community or worker control | 19 | 65% | 3% |
| Pay tied to the outcome | 16 | 56% | 6% |
| Flat or weaker incentive | 9 | 56% | 7% |
| Published results | 29 | 53% | 3% |
| Private feedback | 41 | 51% | 2% |
| Competition or choice | 6 | 50% | 33% |
| Legal liability | 6 | 36% | 17% |
| Changing who pays | 2 | 100% | 0% |
| Standards or licensing | 1 | 67% | 0% |

## Predictions
- **S1, consequences beat information by 15 points with p below 0.05: not established.** 68% against 53%, a gap of 15 points (95% interval 0 to 31, p = 0.065). With the auditor's codes the gap is 16 points (p = 0.062). Allowing for sector and design it is 13 points (p = 0.18). In health care there is no gap (52% against 51%, only 9 studies with consequences). Strong designs show 23 points (p = 0.025), which was a secondary run.
- **S2, disclosure works mainly where users can choose and read the measure: points that way, not established.** 65% against 37% (18 and 13 studies, p = 0.10).
- **S3, head-to-head studies favour consequences: weak support.** Of five comparisons between consequences and information, the version with consequences won three and tied two. Two of the wins are about tax payment. The auditor could confirm a formal test between arms only for the ties.

## Unplanned, worth testing
- **Audits with penalties against information:** 80% against 53% (p = 0.005); outside health care 79% against 56% (p = 0.04). Audits were mostly studied in tax, pollution and local government, where the outcome is easy to check. The lead may reflect where audits are used.
- **Pay tied to the outcome does no better than information:** 56% against 53%. "Pay for it" is therefore not a dependable substitute for checking.
- **Pressure moves problems elsewhere.** Where authors reported side effects, 4 of 7 audit studies and 7 of 10 disclosure studies found at least one got worse: covert discharge, less enforcement away from monitoring stations, steering to undisclosed commissions, fewer free services. Authors choose which side effects to report, so these shares are not rates.
- **Effects can fade.** In one Chinese study most of the fall in sulphur dioxide was gone within about ten weeks of inspectors leaving.

## What we cannot say
**The most structural fix has almost no evidence here.** Only two studies changed who pays, and both bundled it with other changes. The two are Indian pollution auditors and a financial adviser reform. This matters most for the overall question, because Line 2 says the conflict itself is the source of harm.

## Checks
- An independent reader agreed on the effect in 36 of 38 sampled rows and on 13 of 14 head-to-head winners that could be judged. Two more could not be judged from the abstract.
- The auditor marked all 38 sampled outcomes as ones the provider could gain by neglecting, so the sample fits the question. That also means it cannot show that safeguards work better where conflict is sharper.
- 110 of 293 rows rest on abstracts only.
- One assembler read two studies from open copies after a site refused access, and an assembler used alternatives for two more. Without all four, the main gap is 16 points (p = 0.051).
- Safeguards are adopted where people expect them to work, and studies that find an effect are published more. Both raise every row in the table.

## Files
Data: L4_candidates.csv, L4_rows_all.csv (with drop reasons), L4_rows.csv, L4_audit.csv, L4_audit_h2h.csv, L4_output.txt, L4_robust_output.txt. Code: L4_frame.py, L4_merge.py, L4_analyse.py, L4_robust.py.
