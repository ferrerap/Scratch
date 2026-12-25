# F4: second-model review of the 24 December run

Fable run, 2026-12-25. Standard: Model Capability & Routing Evaluation Protocol v1.0, section 4. Marks are Pass, Concern, Fail or Not assessed.

## Read this first
**This is not the independent review the protocol intends.** The reviewer is the same session that ran the 24 December work, with the model switched from Opus to Fable. It inherited that run's working notes. A second AI opinion is not ground truth in any case, and here the two are siblings sharing a memory.

What does not depend on the reviewer: the reruns of stored calculations, and the blind recoding by fresh Fable agents that never saw the first run's answers. Marks that rest only on the reviewer's reading are labelled as such.

## Marks

| Dimension | Mark | What it rests on |
|---|---|---|
| Correctness | **Pass for calculations only** | Deterministic reruns and a blind recoding. Whether the studies were recorded correctly is not assessed. See below |
| Completeness | **Pass**, with a minor concern | The memo answers the four required questions, links its evidence and gives a handoff. Eight checkpoints were committed 18 to 25 minutes apart (repository timestamps). Concern: one analysis script needs a second input file that its usage line does not mention |
| Reasoning | **Pass**, on the reviewer's reading | Weak results are stated next to strong ones. The run said openly that its second plan had not named the key question as a main test, then tested that question alone on a fresh sample with a pass mark set first. Results noticed after seeing data are labelled. One claim was withdrawn |
| Judgement | **Concern**, minor | The owner asked for the strongest two or three lines; the run pursued five. Two of the five grew out of the main line and are the ones today's work builds on. Effect sizes were never collected, so no finding says how much |
| Autonomy | **Pass**, with a concern | The run closed with a verified checkpoint and a memo, and by its own ledger ran at most three agents at once. That ledger was not independently checked. Concern: in a few cases its agents used another copy of a paper after a site refused access. The run logged this itself |
| Efficiency | **Not assessed** | 8.4 million agent tokens were observed. There is no baseline to compare with |
| Overall | **Pass with concerns, for what was checked** | |

## Correctness in detail
- **Calculations: pass.** All nine stored analysis outputs were rerun from the stored data and code and came out identical, line for line. This is a deterministic check.
- **Memo against outputs: nine of ten traced.** Nine figures or pairs of figures in the memo match those outputs: 46% and 14%, 54%, 0.78, 0.63 with p = 0.08, 0.57 with p = 0.15, 76% of 41 studies, 35% and 29% of 17 studies, 68% against 53% with p = 0.065, and 80%. A tenth, 32% against 33% for unpaid outcomes with and without measurement, was not found: the nearest lines in the rerun outputs read 33% and 29%. It may come from a calculation whose output was not stored. The figures on legal amounts and on cross-country growth were not rerun.
- **The key judgement: pass on the test available.** Fresh agents running a different model, reading the same blind files, agreed on 90% of outcomes, and the prediction passed pre-set marks with their answers (see F1 findings). The yardstick is what the studies found, not either model's opinion.
- **The growth gap reproduces.** The memo put the gap between average and bottom-half US income growth at 0.3 to 0.7 points a year, from two sources (0.29 and 0.74). A separate download of the same two sources today gives 0.29 and 0.75. This is a reproduction, not a confirmation from new evidence.
- **Not assessed: whether the studies were recorded correctly.** The run's own rechecks agreed on more than 90%. Nobody outside the same family of models has checked a sample against the papers.

## What a person still needs to check
1. The "who gains by neglect" judgement, with the kit in human_check_kit/.
2. A sample of recorded study results against the papers.

## Notes on routing: single cases
These are single observations from this run, not a benchmark.

| Task | Configuration | Result |
|---|---|---|
| Blind coding, 323 outcomes | Opus, 24 December | About 106,000 tokens per coder |
| Blind coding, 430 outcomes | Fable, High effort | 143,618 tokens, 8 minutes |
| Blind coding, 107 outcomes | Fable, High effort | 100,079 tokens, 5 minutes |
| Blind coding, 323 outcomes | Fable, maximum effort | One coder took 41 minutes. The other had written nothing after 32 minutes. Usage not reported |
| Blind coding, 255 outcomes | Fable, High effort | 146,124 and 136,886 tokens, 10 and 8 minutes |
| Collecting 34 to 40 studies | Opus | 168,000 to 285,000 tokens, 8 to 15 minutes |

- On this task the two models scored the same against the studies' results: 0.78 and 0.79 in the third sample, 0.67 and 0.70 in the holdout. The one coder at maximum effort scored 0.67 on the holdout, and the pair with a High-effort coder scored 0.67.
- This suggests that for bounded coding work the stronger model at maximum effort buys little and costs a great deal of time. It is one case. A proper comparison would freeze the inputs and repeat each configuration.
