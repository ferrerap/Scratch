# F1 plan: does the main finding survive a different judge?

Fixed 2026-12-25 before any Fable coder ran.

## Why
The 24 December finding rests on one judgement, "does the provider gain by neglecting this outcome?", made only by Opus coders. If a different model, blind in the same way, judges differently, or if the prediction fails with its codes, the finding depends on who judges.

## Frozen inputs
- data/F1_blind_holdout.txt (323 outcomes, sha256 189a58c6...) and data/F1_blind_confirm.txt (107 outcomes, sha256 b7d148b7...). These are the exact files the Opus coders saw. Results are hidden in them.
- The coder instruction is the 24 December confirmation instruction, word for word, apart from file names and row counts. The holdout coders on 24 December had a near-identical instruction; any difference is a limitation.
- Two Fable coders, each in a fresh context, with no access to other files, earlier codes or the web.

## Measures and pass marks
1. **Agreement.** Share of rows on which a Fable coder and an Opus coder give the same gain_from_neglect code, averaged over the four cross-model pairs. Pass: at least 80%, kappa at least 0.60.
2. **Prediction with Fable codes (primary).** Balanced accuracy of "neglect only" for harm, study-weighted, same code as 24 December, on non-cost rows of studies that none of the four coders recognised.
   - Third sample (confirm): pass if at least 0.65 with permutation p below 0.05.
   - Holdout: pass if at least 0.60 with p below 0.05.
3. **Verdict.** "Holds" if both pass. "Weakened" if the third sample scores below 0.60 or p is 0.05 or more. Otherwise "partly holds".
4. **Descriptive only:** the Fable coders' own forecast against their neglect code; how many studies they recognise; the split by full text and abstract; the result in the 24 December frame whatever Fable recognises.

## Human-check kit (F1b)
- Frame: non-cost rows in holdout and third sample, studies no Opus coder recognised.
- Sample by seed 20261225: 25 rows both Opus coders coded yes, 25 both coded no, 10 where they split; at most 2 rows per study.
- Extra block: up to 20 rows where the Fable and Opus majorities disagree, marked as extra and not used for the agreement estimate.
- Raters see setting, outcome and good direction only. The key is kept in a separate file.
- Pass mark for the human check, fixed now: each rater agrees with the Opus label on at least 80% of the 50 unsplit rows.
