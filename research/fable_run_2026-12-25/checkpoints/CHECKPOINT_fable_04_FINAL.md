# Checkpoint 4 (final), Fable run 2026-12-25

Written 05:50 UTC. The run is closed. Nothing is running. This file is self-contained and replaces checkpoints 2 and 3 as the place to resume from.

## What the run did
Launched 04:09 UTC on the owner's instruction to have Fable take the research further. Paused 05:00 UTC under its own usage rule, resumed 05:08 UTC on the owner's instruction "Continue now", closed 05:50 UTC. Ceiling was 07:40 UTC.

| Package | Status | Result |
|---|---|---|
| F1: second judge for the 24 December main finding | Done | **Holds.** 0.78 and 0.67 against pass marks of 0.65 and 0.60. Two models agree on 90% of outcomes |
| F1b: kit for the human check | Ready, not run | 60 items for each of two people, plus 9 optional items where the two models disagreed |
| F2: reversed conflict, payment-basis changes | Done | **Passed narrowly, fragile.** 0.61 against 0.60 (p = 0.033, 53 studies). Robust outside health care (0.69 to 0.77). No signal for harm in health care (0.53) or for hard results (0.52) |
| F3: link to shared prosperity | Part done | **About a third** of the bottom half's income gain since 1980 is Medicare and Medicaid (35.5%; 31% to 40%). Household-budget part blocked: two official sites refused automated access |
| F4: review of the 24 December run | Done, not independent | 9 of 9 stored outputs reproduce. 9 of 10 memo figures traced. Done in the same session with the model switched |
| Hostile review of all findings, by the other model | Done | No error in headline numbers. Six overstatements found and corrected |

## What is not done
- The human check. It is still the first priority.
- Household budgets (plan 13, question B). Needs two files downloaded by a person: the Congressional Budget Office workbook of supplemental data for "The Distribution of Household Income", and the Bureau of Labor Statistics Consumer Expenditure Survey table for 2019 by quintiles of income before taxes. Put them in the run folder.
- Effect sizes. Not started.
- A check of recorded study results against the papers by a person.

## How to resume
1. **Human check.** Give each rater one sheet and the instructions. When both are back, export the sheets as CSV and run:
   `python3 -I code/F1b_kit_score.py rater1.csv rater2.csv human_check_kit/human_check_KEY_do_not_open_until_done.csv`
   Pass mark, fixed in advance: each rater agrees with the AI coders on at least 80% of the 50 items where the AI coders agreed.
2. **Next test of the payment-change question** (priority 3 in the memo update). Write the plan before searching. Health care only; studies with a comparison group only; search for moves towards finer pay (salary or budget to pay per case or per item), where the prediction reverses. Reuse code/F2_blind_make.py, code/F2_coder_instruction.md and code/F2_test.py. Add every study in data/F2_rows.csv to the list of studies already used.
3. **Household budgets.** With the two files in place, compute plan 13 question B. The method is in 13_F3_SHARED_PROSPERITY_LINK_PLAN.md.
4. Coders: Fable at High effort or Opus. Fable at maximum effort was too slow for bounded coding.
5. Tell every agent to stop when a site refuses access, to read a site's instructions to automated programs before downloading data files, and never to fetch a refused document from another host.

## Slips and departures, for the record
- **Access.** (1) Other-sectors collector, batch 1: asked a refusing site again and tried other hosts for two papers; neither study was used. (2) Health collector, batch 2: two links led to publishers that had already refused; nothing obtained. (3) Second data agent: downloaded two files from a Bureau of Economic Analysis path before reading that site's instructions to automated programs, which do not allow it; deleted them, used nothing. (4) Found afterwards: the first data agent's spending table came from another path on that site which is not allowed either. The figures were withdrawn from the findings, the rows are flagged in data/F3_results.csv and the download was deleted.
- **Procedure.** Other-sectors collector, batch 2: exceeded the limit on rewording queries (nothing included came from those) and took 3 studies too many for one query.
- **Plans.** F2 sample enlarged by amendment after the first batch, before any coding. F3 extended by amendment to a second income source before that data was opened. F1: one coder's answers on one sample were scored at the pause, before the other code files existed; the planned test was not changed. One of the four F1 code files was made at maximum effort, three at High effort.
- **First drafts.** The hostile review found six overstatements in the first drafts of the findings. The Drive copies named "v2", and the files in the repository, are the corrected ones.

## Where everything is
Run folder on Drive: https://drive.google.com/drive/folders/1ipP0Zf4E0wyKW8bd074dLmEhSazcXNgM
Repository: research/fable_run_2026-12-25/ on branch claude/stoic-allen-mdiqx4.

| File | Drive ID |
|---|---|
| Memo update (RESEARCH_DECISION_MEMO_UPDATE.md) | see 00_INDEX_fable_run.md in the run folder |
| F1 findings, corrected (v2) | 1wKO7DQyulxPvp65gDlBXoxCKzwuMh0JR |
| F2 findings | 1R3dtu5vFFWvpdZFBFFYLqp-K6bumrT5d |
| F3 findings, corrected (v2) | 191dXQxQi-qI0wXwsy48cehdhGOhkxMSt |
| F4 review of the 24 December run | 1An1RAQQSK-04FY0ZBB6SFVi8uQigpMEC |
| Hostile review | 11H0or55WSJHfBsk105Me116JGjW0QlQG |
| F1 planned output | 1SMB2bgAChaZFVROiUOvh6yoJTkmibpCy |
| F2 planned output | 1h8QE446tsKsCUjLDmv-WTtNtLmMsrTXR |
| F2 unplanned checks | 1pLjVbePJ0dUKVJVEY36g1PtQ1HOpBKcN |
| Plans: F1, F2, F2 amendment, F3 | 1IwtQExO6WKWT-yhAko3dPxcIUW-77Otc, 1l6D6Ij370FGm126kO3z7fMUznSdr8STg, 1m7G_Zwo5hTAKvaGgMNR4r_zEHlbOtUTG, 1TMQ5ZNJmwPvBxq4OLjqtzDtPP9HrEZ6l |
| Launch record | 14BHwwi_YNBCtZztg6hEYJIJZn-zgyGZv |
| Human check: instructions, rater 1 sheet, rater 2 sheet, key | 1idwAt7TCdh3my6tAOecAnkblHp0QX-xs, 1wnPIl8qjm9BaG7yIZH2HA8QCbEgIONj8HlqZ0D0xIyU, 1YFOnwKefaCRtQRZ9zhMuSq9FSn7dSIpFMqN-U1mmo5M, 17FAizyHnKZcpZ3bQsJvBkQkKWO65IgOz |
| Superseded, kept: F1 findings v1, F3 findings v1, checkpoints 1 to 3 | 10bjzKyLQp8u1yC8LizmHFZRh_RQhg4Mv, 1KoaNzCnffX77Md-QdWsmtuS6kx77nAGV, 1D7B2Csq5fxKdyoZKPY_82PGkqzg-UJe_, 1Wx8ctSaJdR4Zjh588LhOo_v-x6HaTc0d, 1APFTCBgpd2u4bCmngLyG11bHL8vpXA2T |

The work ledger, the evidence bundle, the F3 amendment and the kit's extra items are in the run folder; their IDs are in 00_INDEX_fable_run.md.

The 24 December run: memo 1pIw524SHUSoD9bZrk9MWyeqgcMCq4WhV, final checkpoint 1rXkZvoDrxRSPN5k4HYnugJocvkUCoImk, folder 1A-y_yshfoLzeOYUyed1rBa_lF_755hAJ. Nothing there was changed.

## Usage observed
- Agents reported 1,958,307 tokens in total. Two coders stopped at the pause did not report. The coordinating session's own use is not visible per task.
- Session counter (list-price equivalent, an estimate and not a charge): 120.86 US dollars at launch, 194.85 at 05:49 UTC.
- Weekly limit: a warning since 04:43 UTC. Extra-usage billing was not in use at any check. The window resets on 28 December 2026 at 04:00 UTC.
- At most three agents ran at once. No paid service was used.
