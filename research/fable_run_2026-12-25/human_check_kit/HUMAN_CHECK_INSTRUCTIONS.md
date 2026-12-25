# Human check: instructions for the two raters

**Time needed:** about an hour each. **Please work alone.** Do not discuss the items with the other rater, do not look anything up, and do not open the key file.

## What you are doing
You will read 60 short descriptions and answer the same question about each. We want your own judgement. There is no trick, and you are not expected to know the studies behind the descriptions.

Each item has three parts:
- **Setting.** Who provides a service, who pays for it, and a change that gives the provider a stronger reason to earn money. Examples of such changes: being paid per case, a bonus, a new for-profit owner, more competition.
  The provider can be a firm, a professional or a worker. The change is whatever the setting says differs between the groups compared.
- **Outcome.** One thing that was measured.
- **Better direction.** Whether it is better for users or society when the outcome goes up or down.

## The question
> After the change, would the provider earn or keep more money by doing **less** on this outcome, or by shifting effort away from it?

Answer **yes**, **no** or **unsure** in the answer column.

## How to decide
- **Yes** if letting this outcome slip saves the provider money, or frees effort for things that pay better, and nothing in the setting makes the provider pay for the slip.
- **No** if the change pays the provider for this outcome, if the provider loses money or customers when it slips, or if the outcome does not depend on what the provider does.
- Judge only from the description. Do not guess what the study found.
- Use "unsure" sparingly. It counts as a disagreement.
- A few items carry a note saying "Answer as if the change went the other way round". For those, imagine the opposite change, the one that makes the money incentive stronger, and answer for that.

## Two examples (invented)
1. *Setting:* A city used to pay a firm for each rubbish collection round. It now pays a fixed sum per household per year. *Outcome:* missed collections. *Better direction:* down. **Answer: yes.** Each round the firm skips saves it money, and its pay stays the same.
2. *Same setting. Outcome:* the firm's cost per household. *Better direction:* down. **Answer: no.** The firm keeps whatever it saves, so it gains by doing better on this outcome.

## When you have finished
Return your sheet to the organiser. The organiser scores both sheets with `code/F1b_kit_score.py` and the key.

## For the organiser
- Give each rater their own sheet (rater 1, rater 2). The items are the same.
- Keep the key away from the raters until both have finished.
- Pass mark, fixed on 25 December 2026 before anyone rated: each rater agrees with the AI coders on at least 80% of the 50 items where the two AI coders agreed with each other. The other 10 items are ones where the AI coders split.
- Optional extra items, added 25 December after the second model's coding: `human_check_extra_items_optional.csv` holds 9 more items on which the two AI models disagreed. On all 9 the first model said yes and the second said no. They are not part of the pass mark. If the raters have time, their answers show which model people side with.
