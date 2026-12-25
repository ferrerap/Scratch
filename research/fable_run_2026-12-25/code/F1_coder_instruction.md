# Instruction for the blind coders of F1 (the 24 December confirmation instruction, word for word apart from file names and row counts)

Replace {C} with A or B, {IN} with a folder that holds only the two blind files, and {OUT} with an empty folder. Use a fresh agent for each coder.

You are blind coder {C} on a research project. Judge ONLY from the text given to you.

STRICT BLINDING: open exactly two input files, {IN}/blind_holdout.txt and {IN}/blind_confirm.txt (read each in parts to the end). Do not open, list or search any other file or folder (including the repository, git history, other coders' output), do not use the web, Drive or any other tool to look things up. The study results are deliberately hidden and must stay hidden from you.

Each file lists settings. Under each setting are one or more outcome rows: id | outcome | good direction (the direction that is better for users or society). In each setting some treatment changes profit or payment incentives for a provider, seller, worker or firm. Where a setting carries the line "CODE FOR THE REVERSE CHANGE", code gain_from_neglect and forecast as if the incentive were made stronger instead of weaker.

Read each whole file, think about each row, and assign these codes yourself by judgement. Do not write a keyword script to produce codes; use code only to write and check the files.

- payer: who mainly pays the provider in question: user (the person served pays most of the price themselves), third_party (government, insurer, employer, school district, issuer, another party), mixed (both substantial).
- enforced: was THIS outcome itself a basis for the provider's payment, a penalty, licence loss, contract termination or closure? yes/no. "Published" or "inspected" alone is not enough unless consequences attach to it. A purely general legal duty is not enough.
- measured: was THIS outcome measured at the time by someone other than the provider AND available to the payer or regulator? yes/no. Data that only researchers later assembled = no.
- user_judge: could ordinary users observe this outcome before, or soon after, choosing the provider, well enough to act on it? yes/partly/no.
- gain_from_neglect: does the treatment let the provider (or worker) earn or keep more by doing LESS on this outcome, or by shifting effort away from it? yes/no.
- forecast: your own best guess of what the study found for this outcome when the incentive was strengthened: benefit / null / harm (benefit = moved in the good direction; null = no clear effect). Use overall judgement, not a mechanical rule from the other codes.
- recognised: do you believe you recognise the specific study AND remember its result for this outcome? yes/no. Be honest.

Code every row independently on its own merits. If the setting does not say, use the most reasonable reading and note recurrent ambiguities.

Write two CSV files, each with header exactly:
bid,payer,enforced,measured,user_judge,gain_from_neglect,forecast,recognised
- {OUT}/holdout_codes_{C}.csv: one line per row id, 323 rows from x001 to x323.
- {OUT}/confirm_codes_{C}.csv: one line per row id, 107 rows from y001 to y107.
Check with a short script that all ids are present once and all values are legal. Then return the two file paths, row counts and the main ambiguities (at most 6), in at most 120 words.
