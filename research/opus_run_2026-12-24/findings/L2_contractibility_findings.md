# Line 2 findings: when does a stronger profit motive harm people?

Opus run, 2026-12-24. Two rounds: a first set of 168 studies, then a holdout of recent, little-cited studies with predictions fixed before collection (05_L2_HOLDOUT_PLAN.md). Vote counts of effect signs, not effect sizes.

## Answer
**The rule the earlier dossiers relied on does not predict. A simpler question does: does the provider earn more by doing worse on this outcome?**

| Holdout, studies no coder recognised (81 studies, 234 outcomes) | Harm | No clear effect | Benefit |
|---|---|---|---|
| Provider gains by neglecting the outcome | 44% | 36% | 20% |
| Provider does not | 12% | 36% | 52% |

Gap in harm: 32 points (95% interval 16 to 46).

## The tests
Balanced accuracy: 0.50 is chance, 1.00 is perfect.

| Rule | First set, 168 studies | Holdout, 81 studies | p in holdout |
|---|---|---|---|
| A. Payer is not the user, nothing enforces the outcome, users cannot judge it (the dossiers' rule) | 0.69 | **0.51** | 0.36 |
| B. Rule A, and the provider gains by neglect | 0.74 | **0.61** | 0.004 |
| Conflict rule: provider gains by neglect and nothing enforces the outcome | 0.74 | 0.65 | 0.0005 |
| Provider gains by neglect, alone (in the test code before the holdout arrived, but not in the written plan) | 0.74 | 0.69 | 0.0005 |
| Coders' own guess of the result | 0.94 | 0.66 | 0.0005 |

Verdicts against the predictions fixed in advance:
- **H1, Rule B reaches 0.60 with p below 0.05: met, narrowly** (0.605, interval 0.53 to 0.69). On quality outcomes alone it is 0.56, so the pass leans on volume-type outcomes.
- **H2, the conflict rule does at least as well as Rule A: met.**
- **H3, measuring an outcome without consequences does not protect it: met.** Harm was 29% for unpaid outcomes that were measured and 31% for those that were not.
- **H4, the rule works for pay-for-performance and outsourcing but not for private equity: half right.** Rule B scored 0.83 for pay-for-performance and 0.48 for outsourcing and privatisation (9 studies). For private equity it was 0.61, not distinguishable from chance (10 studies).

## Why the first round misled us
Rule A passed its bar in the first round. But coders recognised most of those studies, and their guesses were 94% right. In the holdout they recognised few, and their guesses fell to 0.66. Rule A fell to chance. **Any test that uses AI coders on famous studies should be assumed contaminated until a holdout shows otherwise.**

## How solid is the "gains by neglect" result?
- **Inside single studies**, where sector, country and design are held constant, the outcome predicted to suffer did worse in 19 studies and better in 3 (4 ties; p = 0.0004). Rule A split 4 to 4.
- It holds for each coder alone (0.71 and 0.67), without any one treatment type (0.66 to 0.71), and without China and Kazakhstan (0.70).
- It holds for quality outcomes such as deaths, complications and test scores (0.65, p = 0.002). It is stronger for volume-type outcomes (0.79), where the finding is less surprising.
- It adds information beyond the coders' own guess.
- Independent readers agreed with 48 of 48 result codes sampled from the first set and 39 of 40 from the holdout. Using the reader's codes instead gives 0.67. For 7 of the 40 the reader found it unclear whether the reform strengthened the incentive; without them the result is 0.68.

## What this changes
1. **Profit incentives are not generally harmful to what is left out of the contract.** Where no conflict exists, unpaid outcomes improved in 62% of cases and got worse in 11%.
2. **"Can it be measured?" is the wrong first question.** "Who gains if this gets worse?" comes first. Measurement matters only if something follows from it.
3. The dossiers' statement that high-powered incentives fail where outcomes are unmeasured or uncontracted should be **replaced**, not kept with a caveat.

## Limits
- "Gains by neglect" is a judgement. Coders agreed on it (94%), but both are the same kind of model. A human check would help.
- The single-factor version was coded into the test at 07:21 UTC, before the holdout data arrived, but the written plan did not name it as a main test. Checks inside single studies and on quality outcomes were added after seeing the results. A third, fresh sample would settle it.
- Harm is still the minority result (44%) where a conflict exists. This is a risk flag, not a forecast for one case.
- Much of the holdout is health care (hospital payment above all). Evidence for finance and general business is thin.
- Published studies over-represent clear effects. In the holdout, 31 of 99 studies were read only as abstracts; in the first set, most were.
- H3 compares different settings. Whether *adding* disclosure or penalties helps is a separate question, now being tested (06_L4_SAFEGUARDS_PLAN.md).

## Files
Plans: 02, 03 and 05. Data: L2_studies_*.csv, L2_codes_*.csv, L2_test_results.csv, L2_sign_audit.csv, L2_holdout_sign_audit.csv, L2_holdout_studies.csv, L2_holdout_codes_*.csv, L2_holdout_output.txt. Code: L2_contractibility_test.py, L2_decompose.py, L2_holdout_test.py, L2_holdout_stress.py.
