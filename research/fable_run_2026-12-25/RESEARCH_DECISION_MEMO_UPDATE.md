# Research Decision Memo: update of 25 December 2026

**Question:** How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?

**Run:** Fable, 25 December 2026. This adds to the [memo of 24 December](https://drive.google.com/file/d/1pIw524SHUSoD9bZrk9MWyeqgcMCq4WhV/view) and does not replace it. The investigation is not complete, and nothing here is a final conclusion.

## In short
- **Yesterday's main finding survived a different judge.** A second AI model, judging blind, agreed with the first on 90% of outcomes. With its answers the prediction passed both marks set in advance.
- **The same question works when pay is redesigned, but only outside health care.** When the unit a provider is paid for changes, results tend to get worse where the change makes neglect pay more, and better where it makes neglect pay less. The planned test passed narrowly. In health care it did not predict harm.
- **Health care paid by government is a third to a half of the bottom half's measured income gain since 1980.** This is the first link between the project's evidence on single sectors and how widely prosperity is shared.

**Recommendation:** the human check is still the next step. Everything so far rests on the judgement of AI models from one family. The kit is ready: 60 short items for each of two people.

## 1. What we learned that changes our understanding

**The main finding does not depend on which model judges.** Two blind Fable coders redid the judgement "does the provider gain by neglecting this outcome?". On a scale where 0.50 is chance and 1.00 is perfect, the prediction scored 0.78 on the sample outside health care and 0.67 on the mostly health-care sample. The pass marks were 0.65 and 0.60. The first model's answers had scored 0.79 and 0.70 on the same studies. LINK_F1

**Redesigning pay moves harm and benefit as predicted, outside health care.** In 53 studies of a change in payment basis, such as from fees per item to a fixed sum per case, outcomes got worse in 40% of cases where the coders judged that neglect now paid more, against 19% elsewhere. They improved in 65% of cases where neglect now paid less, against 26%. The main test scored 0.61 against a pass mark of 0.60 (p = 0.033), so it passed by a hair. LINK_F2
- **Outside health care** the score was 0.75 (21 studies): harm in 44% of predicted cases against 3%.
- **In health care** the score for harm was 0.53, no better than chance (32 studies). The question did predict which outcomes improved (0.63). An unplanned look suggests weak study designs are part of the reason: a third of the health-care studies had no comparison group, and they reported harm for almost half of all outcomes whatever the prediction.
- **Flatter pay cut activity but did not reliably harm the outcomes at risk.** After a move to a coarser basis, outcomes that suffer when a provider does too little got worse in 28% of cases and improved in 31%.
- **Deaths, complications and similar hard results showed no signal** (0.52, 25 studies).

**A third to a half of the bottom half's gain is health care.** On two rival sets of estimates, Medicare and Medicaid make up 35% and 31% to 46% of the growth in the US bottom half's income after taxes and transfers since about 1980, against about 15% for everyone. The two sources disagree on how fast that income grew (27% and 76%) but not on this share. Before looking, we expected health care to be most of the gain. It is not. LINK_F3

**Yesterday's calculations reproduce.** All nine stored analysis outputs came out identical when rerun, and eleven figures in yesterday's memo match them. LINK_F4

## 2. Supported, uncertain and contradicted

| Status | Conclusion | What changed today |
|---|---|---|
| **Supported, stronger** | Harm is more likely where the provider gains by neglect | Holds with a second model's judgement |
| **Supported, narrowly** | When the payment basis changes, results worsen where neglect now pays more and improve where it now pays less | New. Clear outside health care only |
| **Supported** | Government-paid health care is a third to a half of the bottom half's measured income gain | New. Two sources |
| **Supported** | The US bottom half's income grew more slowly than the average | Cross-checked: 0.35 and 0.75 points a year on the two sources |
| **Uncertain** | People would make the key judgement as the AI coders did | Still untested |
| **Uncertain** | A payment change does less harm when other changes come with it: 25% against 52% | New, and the test was unplanned. The other changes are a mixed bag, not safeguards |
| **Weakened** | The question predicts deaths, complications and other hard results | A second sample shows no signal |
| **Not supported** | Bad results after removing a conflict in health care come from a new reward for doing too little | New. In health care the outcomes at risk got worse about as often as they got better |
| **Contradicted** | Health care is most of the bottom half's gain | Our own advance expectation |

## 3. What remains unanswered
1. **Would people judge "who gains by neglect" the same way?** Two related AI models agreeing is not that.
2. **Why does health care not fit?** Harm after payment changes was as common there as elsewhere, but the question did not tell which outcomes would suffer.
3. **How large are the effects?** We still count better and worse, not how much.
4. **What is government-paid care worth to the people who receive it?** The income figures value it at cost.
5. **What share of lower-income budgets goes to the sectors where conflicts are common?** Two official sites refused automated access, so this is still open.
6. **Are the studies recorded correctly?** Most were read only as abstracts, and only AI readers have checked them.

## 4. What to do next

| Priority | Task | Why | What would change our view |
|---|---|---|---|
| 1 | Two people complete the human check | Cheap, and both days' main results rest on it | They agree with the AI coders on fewer than 80% of items |
| 2 | A person re-reads about 40 recorded study results in the papers themselves | Most of the evidence was read as abstracts by AI | Fewer than 90% match |
| 3 | Repeat the payment-change test in health care on a fresh set of studies, using only studies with a comparison group. Fix in advance which safeguards count, and compare changes with and without them | Decides whether the design rule can be used in the sector that matters most for the bottom half | The question still fails to predict harm in well-designed studies |
| 4 | Collect effect sizes for the main results | Shows whether the gains are large enough to matter | Effects are small, or large only in weak studies |
| 5 | Download two public files by hand so the household-budget question can be answered | Ten minutes of a person's time unblocks it | High-conflict sectors are a small share of lower-income budgets |

## How far to trust this run
- **Checks.** Plans, pass marks and test code were fixed before any blind coding. One plan was extended after its first batch of studies proved too small; the change was recorded at the time. An independent reader re-read 40 recorded results; 37 of the 38 it could settle matched. REVIEW_SENTENCE
- **Main weakness.** Claude models collected, coded and checked the evidence. Fable and Opus are related, so their agreement is weaker evidence than a person's would be.
- **Narrow pass.** The reversed-conflict test passed at 0.61 against 0.60. Two reasonable changes to the rules push it below the mark.
- **Reading depth.** Most studies were read only as abstracts.
- **Access.** Agents were told to stop when a site refused. The slips are logged in the checkpoint, and nothing obtained that way is used.

## Where everything is
LINKS_BLOCK
