# Lines of inquiry and pre-stated tests

Written 2026-12-24 about 06:45 UTC, before any result in this run was seen.

## What the existing work leaves weakest
1. Its organising frame has three failures: ALLOCATION, DIFFUSION and META-INCENTIVES. The size of the DIFFUSION failure rests on one data family (WID). For the US, that family is actively disputed by Auten and Splinter. Q1 flagged this and did not test it.
2. The one design rule that recurs across strands (02, 05, 10, 11, 12) is: "high-powered profit incentives work where the outcome that matters can be measured and is what gets paid for". It was inferred after reading the cases that support it. It has never been tested for prediction.
3. The question asks for "more reliably". The dossiers rank instruments by effect while in force. They do not measure whether rules survive. Several of the best-evidenced rules died: the federal non-compete ban, Canada's consumer carbon charge, the federal use of the social cost of carbon.

Verifying dossiers 02-14 line by line was the previous plan. It would make the inputs cleaner without testing any of these three points, so it is done here only for claims a line depends on.

## Line 1: Is there a diffusion failure, and is the lever growth or share?
Tests:
- T1.1 Recompute US bottom-50 pass-through (group growth / mean growth, same income concept) under Piketty-Saez-Zucman and Auten-Splinter, pre-tax and after-tax, same years and same deflator. Add CBO if any open copy exists.
- T1.2 Decompose cross-country differences in bottom-50 growth (24 rich countries, 1980-2023) into a mean-growth part and a relative-share part.
- T1.3 Counterfactual: how much would the US bottom half gain from Nordic pass-through at US growth, versus US pass-through at faster growth?
What would change the conclusions:
- If AS after-tax pass-through is 0.9 or more, "diffusion failure" is a disputed premise even for the US, and the frame should be demoted.
- If both series give 0.75 or less, the US failure is robust to the dispute.
- If mean growth explains over 70% of cross-country variance in bottom-50 growth, growth is the dominant lever between rich countries.

## Line 2: Does the contractibility rule predict, or only describe?
Rule under test: raising the power of profit incentives (private or for-profit provision, private equity, performance pay, per-unit payment) harms NON-contracted outcomes when the payer is not the user AND the outcome is not independently verified or acted on. It does not harm them otherwise.
Method:
- Build a set of causal studies from sampling frames named in advance (existing systematic reviews and well-known natural experiments), including nulls and counterexamples.
- Separate coders score setting features from descriptions with all results removed.
- Analysis code then compares predicted with actual signs.
Rivals: (a) "for-profit is bad in care sectors" (sector alone), (b) "leverage / private equity is bad", (c) "competition is good".
What would change the conclusions:
- The rule is supported if it beats the majority-class base rate and the sector-only rival on leave-one-sector-out prediction.
- It is demoted to a description if it does not.
Known limit: model coders may recall the published results even when the text is blinded.

## Line 3: What makes a prosperity-aligning rule last?
Three ways a rule can fail after adoption: repeal, drift (un-indexed parameters eroded by inflation or growth), and hollowing (exemption, non-enforcement, gaming).
Tests:
- T3.1 Survival of all national and subnational carbon taxes and emissions trading systems: repeal hazard by instrument type and by household visibility.
- T3.2 Real-value drift of un-indexed versus indexed US parameters since they were last set in law.
- T3.3 Net wealth taxes and other broad reform sets, if a full population can be listed.
What would change the conclusions:
- Dossier 02 claims firm-level caps survive where visible consumer charges fail. If the full population shows no difference, that claim is withdrawn.
- If drift is comparable to or larger than repeal, automatic indexation deserves a place among the main design recommendations.

## Not chosen now, and why
- Common-currency ledger of all wedges (size as % of GDP): important, but its inputs are mostly unverified and mix marginal with average returns. Candidate for the Fable session.
- Developing-country and trade evidence: a real coverage gap, too broad for this run.
