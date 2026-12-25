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
| Hostile review of the findings | Opus | REVIEW_ROW | REVIEW_TOKENS | REVIEW_TIME |
| **Total reported by agents** | | | **TOTAL_TOKENS** | |

- The coordinating session's own use is not included; it is not visible per task. The two coders stopped at the pause did not report their use.
- Session counter reported by the tool, as a list-price equivalent in US dollars (an estimate, not a charge): 120.86 at launch (04:09 UTC), 152.98 at 04:43, 165.03 at 05:00, 184.63 at 05:28, FINAL_COST.
- Weekly limit: status changed from "allowed" to a warning at 04:43 UTC. The run paused at 05:00 under its own rule and resumed at 05:08 on the owner's instruction. Extra-usage billing was never in use at any check. The share of the weekly allowance used is not visible.
- At most three agents ran at once. No paid service was used.

## Proposed evidence-register rows
For the owner to accept or reject. The register itself was not edited.

| Claim | Proposed status | Evidence |
|---|---|---|
| The 24 December analysis outputs reproduce from stored data and code | Verified by deterministic rerun, 9 of 9 | findings/F4_independent_review_of_24_December_run.md |
| The main finding of 24 December holds with a second model's blind judgement | Supported: 0.78 and 0.67 against marks of 0.65 and 0.60; agreement 90% | findings/F1_second_judge_findings.md, data/F1_output.txt |
| When the payment basis changes, harm follows where neglect now pays more | Supported narrowly: 0.61, p = 0.033, 53 studies. Not in health care | findings/F2_reversed_conflict_findings.md, data/F2_output.txt |
| The same question predicts deaths, complications and other hard results | Weakened: 0.52, 25 studies | data/F2_output.txt |
| Government-paid health care is a third to a half of the US bottom half's measured income gain since about 1980 | Supported on two sources | findings/F3_shared_prosperity_link_findings.md |
| People judge "who gains by neglect" as the AI coders did | Untested; kit ready | human_check_kit/ |
