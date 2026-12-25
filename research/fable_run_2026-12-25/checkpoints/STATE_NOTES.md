# Working state, Fable run 2026-12-25 (kept current; safe to resume from)
- Launch 04:09 UTC. Ceiling 07:40 UTC. Closeout by 07:10 UTC.
- Drive folder fable_run_2026-12-25: 1ipP0Zf4E0wyKW8bd074dLmEhSazcXNgM
- Drive files: 00_LAUNCH_RECORD 14BHwwi_YNBCtZztg6hEYJIJZn-zgyGZv; 11 plan 1IwtQExO6WKWT-yhAko3dPxcIUW-77Otc; 12 plan 1l6D6Ij370FGm126kO3z7fMUznSdr8STg; 13 plan 1TMQ5ZNJmwPvBxq4OLjqtzDtPP9HrEZ6l
- Scratch: /tmp/claude-0/s/389534144679/scratchpad/{f1,f2,f3}
- F1: coder A started 04:19 (out_A), coder B not started. Rescore: code/F1_rescore.py OPUS_DATA out_A out_B OUT.csv. Self-test with Opus codes reproduces 0.775 (39 studies) and 0.689 (81 studies).
- F2: collectors H and N started 04:19 (Opus), files f2/H/lane_H.csv and f2/N/lane_N.csv. Then code/F2_blind_make.py, two blind Fable coders, code/F2_test.py, sign audit.
- F3: agent not started.
- Agent tokens observed so far: none reported yet.
- 04:24 F4 deterministic check: all stored analysis outputs of 24 December reproduce line for line from stored data and code (L2 holdout, confirm, pool; L4 analyse, robust; L5 analyse with L5_duplicates.txt, strict, final). 9 of 9. L5_analyse needs the second argument (rows to drop); the usage line in the script does not say so.
- Kit builder (code/F1b_kit_make.py) and scorer written and self-tested; main sample of 60 is fixed by seed and does not depend on the second model's codes.
- F2 scripts self-tested on synthetic data only.
- 04:28 F2 health collector done: 40 studies, 130 rows, 39 abstract-only; 284,679 tokens (Opus), 8.4 min. Coder B (F1) started 04:28.
- 04:30 Amendment 1 written (second batch per lane, full text where open). Batch 2 inputs: f2/H/batch1_done.txt, batch1_not_reached.txt; outputs to f2/H2/lane_H2.csv and f2/N2/lane_N2.csv.
- 04:35 F2 other-sectors collector done: 40 studies, 88 rows (31 abstract-only); 179,878 tokens (Opus), 15.4 min. It reported access-rule lapses: it requested a blocked page twice and a second host for the same study, and opened another landing page after a refusal. Neither study is in the file.
- 04:36 Health collector resumed for batch 2 (agent a2b34bae580bc3bf6, output f2/H2/lane_H2.csv). Other-sectors batch 2 (agent a93e55b8310e89fb9, output f2/N2/lane_N2.csv) to start when a slot frees. Then F3 (Opus).
- Batch 1 counts seen (marginals only): health 71 rows with a good direction, 11 harm; other sectors 62 rows, 23 harm.
- 04:44 Health batch 2 done: 40 studies, 146 rows, 7 checked against full text; 217,091 tokens (Opus). It reported two more access slips (DOI links reached two publishers again after refusals; nothing obtained).
- 04:44 STOP RULE TRIGGERED. Session metadata now reads rate-limit type "seven_day_overage_included", status "allowed_warning" (was "seven_day", "allowed" at 04:09). Overage still not in use. Per the launch record no new work is started: other-sectors batch 2, F2 blind coding, the sign audit, F3 and the red team are NOT run. The two F1 coders already running are allowed to finish, with a cut-off at 05:00 UTC.
- Session counters at 04:43: input 5,642,870; output 2,499,413; cache read 163,635,317; cache write 11,864,169; list-price equivalent 152.98 US dollars (was 120.86 at 04:09).
- F2 blind file built (deterministic): data/F2_blind.txt, data/F2_key.csv, data/F2_rows.csv. Coder instruction: code/F2_coder_instruction.md.
- 05:00 Both F1 coders stopped at the cut-off. Coder A's holdout file was complete; scored as a partial result (data/F1_partial_output.txt). Kit built (human_check_kit/). Final checkpoint: checkpoints/CHECKPOINT_fable_02_FINAL.md.
- 05:05 Published and checked. Drive IDs: final checkpoint 1Wx8ctSaJdR4Zjh588LhOo_v-x6HaTc0d; bundle 1BhQD26RnYbjBD7lDrDtdnFyCHC43esKu; kit instructions 1idwAt7TCdh3my6tAOecAnkblHp0QX-xs; rater sheets (Google Sheets) 1wnPIl8qjm9BaG7yIZH2HA8QCbEgIONj8HlqZ0D0xIyU and 1YFOnwKefaCRtQRZ9zhMuSq9FSn7dSIpFMqN-U1mmo5M; key 17FAizyHnKZcpZ3bQsJvBkQkKWO65IgOz; F1 partial output 1Z3-XmMm8_4HGfNx5k3f64g9SvsPtear6; checkpoint 1 1D7B2Csq5fxKdyoZKPY_82PGkqzg-UJe_; amendment 1m7G_Zwo5hTAKvaGgMNR4r_zEHlbOtUTG.
- Downloaded copies of the final checkpoint and the bundle match by SHA-256. Rater sheet 1 exported from Drive has 60 rows with the same item text.
- Nothing is running.

## Resumed 05:08 UTC on the owner's instruction "Continue now"
- The owner chose to continue under the weekly-limit warning, with coders at High effort. New stop rule: stop at once if overage is in use or the limit is reached. New ceiling for this second part: 07:40 UTC, closeout by 07:10 UTC. Usage at resume (05:06): status "allowed_warning", overage not in use, list-price equivalent 171.16 US dollars.
- 05:08 started: fresh coder B, both files, High effort (agent a5d494a23a938256e, output f1/out_B); fresh coder for coder A's third-sample file, High effort (agent ab3d2acb10fada654, output f1/out_A/confirm_codes_A.csv; coder A's holdout file from the first part is kept); other-sectors collector batch 2 (agent a93e55b8310e89fb9, output f2/N2/lane_N2.csv).
- Queue: F3 data agent (Opus, plan 13) when a slot frees; after N2: rebuild blind file with all four lane files, two F2 coders at High effort with code/F2_coder_instruction.md, then code/F2_test.py; sign audit of 40 rows; hostile review; findings; memo update; final checkpoint 3.
