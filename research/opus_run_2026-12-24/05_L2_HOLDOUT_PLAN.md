# Line 2 holdout: does the rule predict studies the coders do not remember?

Written 07:09 UTC, 2026-12-24, before any holdout study was searched for.

## Why
On the first 168 studies the rule met its pre-stated bar (balanced accuracy 0.69; sector and treatment type 0.53 to 0.65). But the coders recognised most studies. Their own forecasts scored 0.94, which is recall, not foresight. On the 36 studies with rows neither coder recognised, Rule A scored 0.52. The first test therefore cannot separate a real pattern from remembered results.
The breakdown also suggested a sharper rule, found after seeing the data: harm follows where the provider gains by neglecting the outcome and nothing enforces it. Measurement without consequences made no difference.

## Frame
OpenAlex search with fixed queries, published 2024-07-01 or later, fewer than 25 citations, abstract available. Queries and the full candidate list are saved before screening. Screening uses design and topic only: a causal design (randomised, lottery, difference-in-differences, instrument, discontinuity, event study) of a change that strengthens or weakens a provider's profit or payment incentive. Studies in the first set are excluded.

## Procedure
1. Assemblers write the setting (who pays, what triggers payment or penalty, who measures what) and outcomes, then record the sign separately.
2. Two new blind coders use the same codebook as before, and flag recognised studies.
3. Rows recognised by either coder are left out of the main test.

## Predictions fixed now
- H1 (main): Rule B, exactly as in the first plan, has balanced accuracy of at least 0.60 with permutation p below 0.05 on unrecognised, non-cost rows.
- H2: simplified conflict rule (gain from neglect = yes and enforced = no) does at least as well as Rule A.
- H3: among unpaid outcomes, harm is no less common when the outcome was measured than when it was not.
- H4: the rule works for pay-for-performance and outsourcing but adds little for private equity and for-profit ownership.
Verdict: "predictive" if H1 holds; "descriptive only" if balanced accuracy is below 0.55; "undecided" in between or if fewer than 40 unrecognised studies remain.
Also reported: the same test pooled with the unrecognised rows of the first set, and the coders' own forecasts as a yardstick.

## Clarification (07:36 UTC, after collection, before any coding)
Signs are flipped for studies where the reform weakened the incentive. Coders are told to code those settings for the reverse change (incentive made stronger), so codes and signs point the same way. The first round left this open. Assemblers flagged some borderline studies; a sensitivity run without them is reported.
