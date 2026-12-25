# F1 findings: does the main finding survive a different judge?

Fable run, 2026-12-25. The test and its pass marks were fixed in 11_F1_CROSS_MODEL_RECODE_PLAN.md before any coding. Output: data/F1_output.txt. Code: code/F1_rescore.py.

## Answer
**Yes.** Two blind Fable coders redid the judgement "does the provider gain by neglecting this outcome?" on the files the Opus coders had seen. With their answers the 24 December prediction passed both pre-set marks.

## Results
Scores run from 0.50 (chance) to 1.00 (perfect).

| | Third sample (outside health care) | Holdout (mostly health care) |
|---|---|---|
| Studies and outcomes tested | 34 and 78 | 79 and 229 |
| Score with the Fable coders' answers | 0.78 (range 0.65 to 0.90, p = 0.0005) | 0.67 (range 0.59 to 0.75, p = 0.0005) |
| Pass mark set in advance | 0.65 | 0.60 |
| Score with the Opus coders' answers, same studies | 0.79 | 0.70 |
| Harm found where the Fable coders said yes, and where they said no | 72% and 14% | 46% and 16% |

- **Agreement.** A Fable coder and an Opus coder gave the same answer on 90% of 429 outcomes (kappa 0.80). The pass mark was 80%. Two Opus coders agreed with each other on 93%, two Fable coders on 92%.
- **The Fable coders said yes less often:** 37% of outcomes against 43%. Among the outcomes in the test there are 13 clear disagreements, and all ran one way: both Opus coders yes, both Fable coders no. Harm was found in 38% of those, which is closer to the rate for yes answers than for no answers. Across all 429 outcomes there are 15 clear disagreements, 14 of them in that direction.

## What did not change
- **The question still does no better than a capable coder's own guess.** The Fable coders' own forecasts scored 0.81 in the third sample and 0.65 in the holdout. In the third sample, 94% of the outcomes they expected to be harmed were harmed. Either such results are predictable from the setting, or the model half-remembers studies it does not flag as recognised. The question's value is as a simple rule people can apply, not as a better predictor than informed judgement.
- **The weak spot remains.** In the third sample, studies read in full score 0.63 (12 studies, p = 0.13). Studies read as abstracts score 0.85.

## Limits
- Fable and Opus are related models. Agreement between them does not show that people would judge the same way. The human check is still needed; the kit is in human_check_kit/.
- The same blind files were used, so any hint in their wording carries over.
- The test drops every study that any of the four coders recognised, which is stricter than on 24 December. In the 24 December frame the scores are 0.81 and 0.66.
- One of the four code files (coder A, holdout) was made at the session's maximum effort before the run paused. The other three were made by fresh coders at High effort.
- The check on deaths and complications was not repeated.
- **An interim look took place.** When the run paused, one Fable coder's answers on the holdout were scored before the other three code files existed (data/F1_partial_output.txt). The planned test and its marks were not changed afterwards.
- The coders' instruction was the 24 December instruction for the third sample, word for word apart from file names and row counts. The holdout coders on 24 December had a near-identical instruction; any difference is a limitation.
- 322 of the 323 holdout outcomes are in the 24 December scored file. The remaining one was not scored then and is not scored now.
