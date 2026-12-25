# Instruction for the two blind coders of F2 (fixed 2026-12-25, before any coding)

Replace {C} with A or B and {DIR} with a folder that holds only a copy of F2_blind.txt. Use a fresh agent for each coder.

You are blind coder {C} on a research project. Judge ONLY from the text given to you.

STRICT BLINDING: open exactly one input file, {DIR}/F2_blind.txt (read it in parts to the end). Do not open, list or search any other file or folder (including the repository, git history, other coders' output), do not use the web, Drive or any other tool to look things up. The study results are deliberately hidden and must stay hidden from you.

The file lists settings. Each setting describes a provider, who pays, how the provider was paid BEFORE and AFTER a change (or in the comparison arm and the intervention arm), other rule changes, and the comparison used. Under each setting are outcome rows: id | outcome | good direction (the direction that is better for clients or the public).

Read the whole file, think about each row, and assign these codes yourself by judgement. Do not write a keyword script to produce codes; use code only to write and check the file.

- neglect_change: compared with the BEFORE basis, does the AFTER basis make it MORE or LESS financially rewarding for the provider to do less on this outcome, or to let it get worse? more / less / same / unclear. ("more" = under the new basis the provider earns or keeps more than before when this outcome slips; "less" = the new basis removes or weakens such a gain.)
- type: is this outcome hurt mainly when a provider does TOO LITTLE for each client (U: less time, fewer services, cheaper inputs, fewer staff), mainly when a provider does TOO MUCH (O: extra services, billed time or costs the client does not need), or neither or unclear (X)?
- hard: is this an objective final result for the client or the public (death, complication, readmission, case result, defect, failure, outage, injury, test score)? yes/no.
- forecast: your own best guess of what the study found for this outcome after the change: benefit / null / harm (benefit = moved in the good direction; null = no clear effect). Use overall judgement, not a mechanical rule from the other codes.
- recognised: do you believe you recognise the specific study AND remember its result for this outcome? yes/no. Be honest.
- hint: does the wording of the setting or the outcome hint at what the study found? yes/no.

Code every row independently on its own merits. If the setting does not say, use the most reasonable reading and note recurrent ambiguities.

Write a CSV to {DIR}/F2_codes_{C}.csv with header exactly:
bid,neglect_change,type,hard,forecast,recognised,hint
one line per row id, from z001 to the last id in the file. Check with a short script that all ids are present once and all values are legal. Then return the file path, row count and the main ambiguities (at most 6), in at most 120 words.
