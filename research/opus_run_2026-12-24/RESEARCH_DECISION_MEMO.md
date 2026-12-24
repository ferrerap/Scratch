# Research Decision Memo

**Question:** How can capitalism's incentive structures be designed so that the pursuit of individual prosperity more reliably produces collective prosperity?
**Run:** Opus, 24 December 2026. This memo records what one run learned. It is not a final conclusion, and the investigation is not complete.

## In short
Look first at **who gains if things get worse**. Where a provider earns more by neglecting an outcome, that outcome got worse in 46% of cases when profit incentives were strengthened, against 14% where there was no such conflict. Removing the conflict usually corrects the decision it distorted, but people do not reliably end up better off, partly because a new rule can create a new conflict.

**Recommendation for Fable:** test the design rule this points to, "check who gains from neglect under the new rule as well as the old one", starting with a human check of the key judgement.

## 1. What we learned that changes our understanding

**Profit does harm mainly where neglect pays.** On 156 studies the coders did not recognise, this one question separated harm from benefit far better than the earlier dossiers' rule. In a fresh sample outside health care, it passed the single test fixed in advance (score 0.78, where 0.50 is chance). Without a conflict, stronger profit incentives improved outcomes in 54% of cases. [Findings](https://drive.google.com/file/d/1l42HztiLxv4aDqTpJRd8V4X_QqZILNb0/view) · [Red-team report](https://drive.google.com/file/d/1p_z26EhLqdrBrRP2yBrYPX-R_LdxeoCo/view)

**Removing a conflict fixes the decision more reliably than the result.** The targeted decision improved in 76% of 41 studies. People's welfare improved in 35% of 17. In health care, three of the four studies with worse results had swapped volume pay for flat pay, which makes doing less profitable. [Findings](L5_LINK)

**Rules decay.** Only about 20% of dollar amounts in US federal law are protected from inflation, and the typical unprotected amount has lost about half its value. One general statute protects many fines, and it failed in 2026 because it depends on a single price index with no fallback. [Findings](https://drive.google.com/file/d/1OMGbIkHestIX5rPMQXM_fypbUV2ghKKX/view)

**US growth has reached the bottom half more slowly than the average.** The gap was 0.3 to 0.7 percentage points a year from 1980 to 2019, depending on the data source. The US had the largest fall in the bottom half's after-tax share among 24 rich countries. The size and timing are disputed. [Findings](https://drive.google.com/file/d/1n-_2a3CYyPOvbyUsk6YmVFRPGxKlYPN_/view)

## 2. Supported, uncertain and contradicted

| Status | Conclusion |
|---|---|
| **Supported** | Harm follows where the provider gains by neglect. Holds for quality outcomes and in a fresh sample outside health care |
| **Supported** | Removing a conflict usually improves the targeted decision |
| **Supported** | Most fixed amounts in US law lose value without anyone voting to weaken them |
| **Uncertain** | Whether safeguards with consequences beat information alone: 68% against 53% improved, p = 0.065. Audits with penalties look strongest (80%), but that comparison was not planned. [Findings](https://drive.google.com/file/d/1H3-JetQYiHchuKdmOS9IlOoPJFV6NRpl/view) |
| **Uncertain** | Whether removing conflicts leaves people better off. More promising in finance and pollution than in health care |
| **Uncertain** | Whether the "who gains" question predicts deaths and complications. In the mostly health-care sample it did not |
| **Uncertain** | How much of the US gap came after 1985. The data sources disagree |
| **Weakened** | The dossiers' rule that harm comes where someone else pays, nothing enforces the outcome and users cannot judge it. No detectable signal in mostly health-care studies, a modest one elsewhere |
| **Contradicted** | Measuring an outcome is enough to protect it. Without consequences, measured outcomes fared no better |
| **Contradicted** | Amounts whose erosion helps payers are left to erode more often. Fines were protected more often, because of one general statute |
| **Not supported** | Hidden carbon charges outlast visible ones |
| **Withdrawn** | "Growth explains over 90% of differences between countries". The calculation made that result almost automatic |

## 3. What remains unanswered
1. **Would people judge "who gains by neglect" the same way?** The coders in every sample were the same kind of AI model.
2. **How large are the effects?** Lines 2, 4 and 5 count studies that improved or worsened. They do not measure by how much.
3. **What pay design avoids both conflicts,** doing too much and doing too little? Mixed payment is the obvious candidate and was not tested here.
4. **Do local fixes add up?** Nothing here links better incentives in single markets to how widely an economy's gains are shared.
5. **Why does private equity not fit?** The question did not separate good from bad results there.
6. **Does any of this hold in poorer countries,** outside Chinese hospitals?

## 4. What Fable should evaluate or pursue next

| Priority | Task | Why it matters most | Would change our view if |
|---|---|---|---|
| 1 | Have two people code "who gains by neglect" for about 60 stored outcomes, without seeing results | Everything in Line 2 rests on this judgement, and it is cheap to check | People and the AI coders agree on fewer than 80%, or the pattern disappears |
| 2 | Test the **reversed conflict** idea: collect studies that moved between volume, flat and mixed pay, and predict both the over- and under-provision side before looking | It could turn the main finding into a design rule | Under-provision does not rise under flat pay |
| 3 | Collect effect sizes for the 41 conflict-removal studies and for audits with penalties | Shows whether the gains are large enough to matter | Effects are small, or large only in weak studies |
| 4 | Link the micro findings to shared prosperity: which sectors with strong conflicts take the largest share of the bottom half's spending? | This is the missing step to the project's question | Those sectors are a small share of household budgets |

**Evaluate before building on it:** the Line 5 results in health care (8 studies), and the audit comparison in Line 4. I noticed both after seeing the data.

## How far to trust this run
- **Checks:** independent AI readers rechecked samples of the recorded results for Lines 2, 4 and 5 and agreed on at least 91% each time. A hostile referee recomputed Line 2's main scores and forced three corrections, all made.
- **Main weakness:** one kind of AI model collected, coded and checked the evidence. Its checks can share the same blind spots.
- **Access:** many papers were read only as abstracts. In a few cases agents used another copy after a site refused access. These are logged, and leaving them out of Line 4 did not change its verdict.
- **Coverage:** health care and US, Chinese and European studies dominate. Published studies lean towards clear effects.

## Where everything is
- [Run folder](https://drive.google.com/drive/folders/1A-y_yshfoLzeOYUyed1rBa_lF_755hAJ): plans 00 to 10, findings, audits, checkpoints and evidence bundles
- [Final checkpoint and Fable handoff](FINAL_LINK)
- [Latest evidence bundle](BUNDLE_LINK): data, code and outputs
- Git: branch `claude/stoic-allen-mdiqx4`, folder `research/opus_run_2026-12-24`
- Earlier research and checkpoints are unchanged
