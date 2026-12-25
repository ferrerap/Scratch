# Work ledger, Fable run, 2026-12-25

Observed figures only. Nothing here is an estimate unless it says so.

| Package | Model and effort | Result | Tokens observed | Time |
|---|---|---|---|---|
| F2 health collector, batch 1 | Opus | 40 studies | 284,679 | 8 min |
| F2 health collector, batch 2 | Opus | 40 studies | 217,091 | 9 min |
| F2 other-sectors collector, batch 1 | Opus | 40 studies | 179,878 | 15 min |
| F2 other-sectors collector, batch 2 | Opus | 34 studies | 168,277 | 15 min |
| F1 coder A, first attempt | Fable, maximum | Stopped at the pause; larger sample complete and used | not reported | 41 min |
| F1 coder B, first attempt | Fable, maximum | Stopped at the pause; nothing written | not reported | 32 min |
| F1 coder A, third sample | Fable, High | 107 outcomes | 100,079 | 5 min |
| F1 coder B, both samples | Fable, High | 430 outcomes | 143,618 | 8 min |
| F3 data agent | Opus | Two sources refused; one source used | 120,117 | 2 min |
| F3 second data agent | Opus | Second income source; no spending categories | 164,157 | 3 min |
| F2 coder A | Fable, High | 255 outcomes | 146,124 | 10 min |
| F2 coder B | Fable, High | 255 outcomes | 136,886 | 8 min |
| F2 recheck of 40 recorded results | Opus | 38 settled, 37 match | 120,660 | 2 min |
| Hostile review of the findings | Opus | 6 must-fix points on interpretation, none on the numbers; all corrected | 176,741 | 4 min |
| **Total reported by agents** | | | **1,958,307** | |

- The coordinating session's own use is not included; it is not visible per task. The two coders stopped at the pause did not report their use.
- Session counter reported by the tool, as a list-price equivalent in US dollars (an estimate, not a charge): 120.86 at launch (04:09 UTC), 152.98 at 04:43, 165.03 at 05:00, 184.63 at 05:28, 194.85 at 05:49.
- Weekly limit: status changed from "allowed" to a warning at 04:43 UTC. The run paused at 05:00 under its own rule and resumed at 05:08 on the owner's instruction. Extra-usage billing was never in use at any check. The share of the weekly allowance used is not visible.
- At most three agents ran at once. No paid service was used.

## Proposed evidence-register rows
For the owner to accept or reject. The register itself was not edited.

| Claim | Proposed status | Evidence |
|---|---|---|
| The 24 December analysis outputs reproduce from stored data and code | Verified by deterministic rerun, 9 of 9 | findings/F4_second_model_review_of_24_December_run.md |
| The main finding of 24 December holds with a second model's blind judgement | Supported: 0.78 and 0.67 against marks of 0.65 and 0.60; agreement 90% | findings/F1_second_judge_findings.md, data/F1_output.txt |
| When the basis of pay changes, harm is more common where neglect now pays more | Passed the pre-set test narrowly (0.61, p = 0.033, 53 studies); fragile overall; robust outside health care (0.69 to 0.77); not found in health care (0.53) | findings/F2_reversed_conflict_findings.md, data/F2_output.txt, data/F2_output_unplanned.txt |
| The same question predicts deaths, complications and other hard results | Weakened: 0.52, 25 studies | data/F2_output.txt |
| Bad results after removing a conflict in health care come from a new reward for doing too little | Not supported by this test | findings/F2_reversed_conflict_findings.md |
| Government-paid health care is about a third of the US bottom half's measured income gain since about 1980 | Supported on two sources: 35.5%, and 31% to 40% | findings/F3_shared_prosperity_link_findings.md |
| The US bottom half's income grew 0.3 to 0.7 points a year more slowly than the average | Reproduced from the same two sources; no new source | findings/F3_shared_prosperity_link_findings.md |
| People judge "who gains by neglect" as the AI coders did | Untested; kit ready | human_check_kit/ |
