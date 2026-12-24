# Red team: "gains by neglect" against the older rule

**Verdict.** The first half survives in narrower form. "The older rule does not predict" is too strong. Scores are balanced accuracy (0.50 = chance), one vote per study, on studies no coder recognised.

## Headline numbers reproduce

| Sample | Neglect | Older rule (A) |
|---|---|---|
| Holdout, 81 studies | 0.69 | 0.51 |
| Third, 39 | 0.78 | **0.67** (p = 0.004) |
| Both, 120 | 0.72 (0.65 to 0.78) | 0.55 (0.48 to 0.62) |
| First set, unrecognised, 36 | **0.57 (p = 0.17)** | 0.52 |

The findings file omits the last row.

## Thirteen alternative explanations

Pooled holdout and third sample unless stated.

| # | Test | Result |
|---|---|---|
| 1 | "Not the paid outcome" as rule | 0.51, so neglect is no restatement of it |
| 2 | Not listed first | 0.53 (third sample 0.64) |
| 3 | Outcome type | **Matters, see below** |
| 4 | Good direction "down" | 0.57 as a rule; neglect holds for "up" (0.75) and "down" (0.69) |
| 5 | Coders' own guess | 0.70 against 0.72: no clear lead |
| 6 | Abstract / full text | Holdout 0.68 / 0.71. Third **0.88 / 0.63** (full text p = 0.06) |
| 7 | Drop sign-flipped "weakens" studies | Neglect 0.71; Rule A rises to 0.59 (p = 0.01) |
| 8 | Drop borderline studies | 0.66 |
| 9 | Drop single studies | At least 0.71; 0.65 without the 12 most helpful |
| 10 | Drop clusters | 0.73 without Chinese hospital payment, 0.71 without forest/carbon |
| 11 | Drop treatment types | 0.69 to 0.73. Private equity alone 0.55, not distinguishable from chance |
| 12 | Drop outcomes that are themselves signs of gaming (cartels, over-crediting) | Third sample falls to 0.66; Rule A rises to 0.76. All ten rows were harm. I chose them knowing results: a worst case |
| 13 | Wording hints at the result (`leak.csv`, a separate reader; third sample, half the holdout) | 43% of rows hint. Without them neglect 0.75, Rule A **0.65** (p = 0.005) |

## Most damaging: outcome type

In the holdout, the rule works best at showing that activity, staffing and money move the way payment pushes them.

- Activity and money: 0.77. Quality: **0.59 (p = 0.07)**, or 0.61 (p = 0.02) with a broader definition.
- Deaths, complications, readmissions, test scores: 0.59 (p = 0.16). Where providers gained by neglect: harm 28%, no clear effect 50%, benefit 23%.
- The file reports 0.65 (p = 0.002) for quality. I found no saved labels or code for that split and could not reproduce it. Mine are keyword-based and post hoc.
- The third sample's own quality labels give 0.72, but 0.61 without the gaming outcomes.
- The 19 to 3 within-study result reproduces, but counting only actual harm it is 12 to 1, with 13 ties. The third sample gives 3 to 1, 4 ties: too few to confirm.

## Fixed in advance?

- Holdout: Rule B was the main test. Neglect alone was in the code, not the plan; the file says so.
- Third sample: neglect alone was the one primary test, committed before screening, and passed.
- Rule A was secondary there, with no pass mark. Yet it clears the original plan's numerical bar (0.65, p < 0.05), and neglect's lead over it is uncertain (-0.07 to 0.29).
- In that sample 26 of 39 studies have borderline rows, and I found no sign audit.

## The findings file, claim by claim

- **"The rule does not predict": withdraw.** Say: no detectable signal in health care (0.53), a modest one elsewhere (0.60, p = 0.02), weaker than neglect overall. The sector gap is uncertain (-0.04 to 0.19).
- **"A simpler question does": keep**, adding "most clearly for activity and money".
- **Harm 44% against 12%: update** to about 52% against 14%.
- **"Holds for quality outcomes such as deaths": weaken**, and publish the labels.
- **Unpaid outcomes without conflict, 62% better and 11% worse: update** to 58% and 14%.
- **Measurement without consequences does not protect: stands** (harm 32% measured, 33% not). It compares settings, not causes.
- **"Replaced, not kept with a caveat": soften.** Lead with neglect; keep the older rule as a secondary flag outside health.
- **"A third sample would settle it": update.** It supports neglect and reopens the older rule.
