# Line 2 findings, version 3: when does a stronger profit motive do harm?

Opus run, 2026-12-24. Replaces L2_contractibility_findings.md and its v2, which overstated two points (see "Corrections"). Three samples, 312 studies collected in all. The tests below use only studies that no coder recognised. Results are counts of effect signs, not effect sizes.

## Answer
**Ask who gains if the outcome gets worse.** Where the provider earns more by neglecting an outcome, that outcome is far more likely to get worse when profit incentives are strengthened.

| 156 unrecognised studies, 383 outcomes | Got worse | No clear change | Improved |
|---|---|---|---|
| Provider gains by neglect | 46% | 37% | 17% |
| Provider does not | 14% | 33% | 54% |

## The tests
Balanced accuracy: 0.50 is chance, 1.00 is perfect.

| Sample (unrecognised studies) | "Gains by neglect" | Older rule* | Status of the test |
|---|---|---|---|
| First set (36) | 0.57, p = 0.15 | 0.52 | Found afterwards |
| Holdout, mostly health care (81) | 0.69, p < 0.001 | 0.51 | In the code beforehand, not named in the plan |
| Third sample, outside health care (39) | **0.78, p < 0.001** | 0.67, p = 0.002 | **The one primary test, fixed beforehand: confirmed** |
| All three (156) | 0.68 (0.64 to 0.72) | 0.55 (0.50 to 0.59) | Pooled afterwards |

*The dossiers' rule: someone other than the user pays, nothing enforces the outcome, and users cannot judge it.

## What kind of outcome?
Two readers who saw no results sorted outcomes, agreeing on 97%. The pass mark (0.60 and p below 0.05) was set first. Holdout and third sample together:
- **Quality or harm outcomes: passed.** 0.66 (0.60 to 0.72), p < 0.001, 88 studies. Worse in 43% against 14%.
- **Activity or money outcomes: 0.80.** Worse in 77% against 11%. The question works best here, where the result is least surprising.
- **Hard harms such as deaths, complications, test scores and pollution: mixed.** 0.62 overall (p = 0.02), but 0.54 (p = 0.30) in the holdout, which is mostly health care. **Do not claim that the question predicts deaths or complications.**

## Attempts to break it
| Challenge | Result |
|---|---|
| Independent readers recheck recorded results | 128 of 129 agree (48 of 48, 39 of 40, 41 checkable of which 40) |
| Use the reader's results in the third sample | 0.75 |
| Reader makes their own "who gains" judgement before opening sources | 0.84 on 29 studies |
| Keep only rows whose wording gives no hint of the result (third sample) | 0.71, p = 0.01 |
| Is it just "not the paid outcome"? | No. That scores 0.51 |
| Drop any treatment type, or any cluster of similar studies | 0.69 to 0.73 |
| Full texts only | 0.71 holdout, **0.63 third sample (p = 0.08)** |
| Outcomes inside the same study | Holdout 19 right, 3 wrong. Counting only actual harm, 12 to 1. Third sample 3 to 1, too few |
| Compare with the coders' own guess of the result | **No clear lead** (0.72 against 0.70) |

## Other results
- **Measuring without consequences did not protect outcomes.** Harm was about as common for unpaid outcomes that were measured as for those that were not (32% and 33%). This compares settings, so it is not proof of cause.
- **Profit is not harmful by default.** Without a conflict, outcomes improved in 54% of cases and got worse in 14%.
- Private equity: the question does not separate good from bad results (0.55). Something else is at work there, such as debt or short holding periods.

## Corrections to versions 1 and 2
1. "The older rule does not predict; replace it" is **withdrawn**. The rule shows nothing detectable in the holdout and a modest signal outside health care. It is a weaker, secondary flag.
2. The 0.65 for quality outcomes in the holdout came from unsaved keyword labels and is **withdrawn**. The blind labels give 0.61 there (p = 0.02).
3. The weak first-set result (0.57) had been left out.

## Limits
- "Gains by neglect" is a judgement by coders that are all the same kind of model. A human check is the most useful next test.
- The people who wrote the study descriptions knew the results. A blind reader found some hint in 43% of the rows rated.
- In the third sample 68 of 107 rows are borderline and 48 rest on abstracts.
- Studies that find clear effects are published more often.
- It is a risk flag. Even with a conflict, harm is not the usual result for quality outcomes.

## Files
Plans 02, 03, 05, 07, 08. Red-team report: REDTEAM_L2.md. Outputs: L2_holdout_output.txt, L2_confirm_output.txt, L2_pool_all_output.txt, stress/L2_labels_output.txt. Code: L2_*.py.
