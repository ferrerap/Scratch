# Line 2 confirmation: does "who gains if this gets worse?" hold outside health care?

Written 08:08 UTC, 2026-12-24, before searching for any study in this sample.

## Why
The holdout showed that harm follows where the provider gains by neglecting an outcome (balanced accuracy 0.69, or 0.67 with audited signs). Two weaknesses remain. The written holdout plan did not name that single question as a main test, and most holdout studies are about health care. This sample removes both.

## Frame
OpenAlex, fixed queries, published 2022-01-01 or later, fewer than 40 citations, abstract and a design word required. Health and long-term care are excluded at screening. Studies already used in the first set or the holdout are excluded. Up to 12 hits per query, saved before screening.

## Procedure
As in the holdout: assemblers record settings and signs, two blind coders use the same codebook, rows recognised by either coder leave the main test.

## One primary test
**C1.** "Provider gains by neglecting the outcome" alone, on unrecognised, non-cost rows outside health: balanced accuracy at least 0.60 and permutation p below 0.05.
Verdict: "confirmed outside health" if both hold; "not confirmed" if balanced accuracy is below 0.55; "undecided" otherwise, or if fewer than 35 unrecognised studies remain.

## Secondary, reported whatever they show
- C2. The same test without volume, price and sales outcomes, where the answer is closer to true by definition.
- C3. Inside single studies, sign test.
- C4. Rule A and Rule B, for comparison.
- C5. The coders' own forecasts as a yardstick.

## Note on the frame (08:21 UTC, before screening)
The first attempt lost 10 queries to the search service's rate limit. The same queries were rerun until all returned. No query was changed and no candidate had been read.
