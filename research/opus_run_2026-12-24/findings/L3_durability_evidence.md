# L3 - Durability of "aligning" rules: full-population evidence

Status: IN PROGRESS (first written 2026-12-24 06:55 UTC, before any survival comparison was run)

## Coding rule for `household_visible` (fixed before survival was compared by group)

Coded from the legal design of the instrument as first implemented, never from its political fate.

**yes** only if ALL hold:
1. it is a tax or charge with a legislated rate (not an allowance or credit obligation);
2. the charge attaches to fuel at delivery for consumption, in excise or retail fashion (per litre, m3, kg), whoever remits it;
3. the base includes motor fuel OR fuel households burn for heating.

**no** if the obligation is an allowance/credit system (including upstream fuel-supplier ETSs such as California, Quebec, Ontario, Nova Scotia, Germany, Austria, Washington), or falls on facilities, power plants, F-gases, or on import/extraction of crude (Japan).

`covers_road_fuel` is coded separately, so an ETS that covers road fuel upstream is `no / yes`. That gives a second, broader test: "does the cost reach the pump at all".

Pre-stated borderline cases (kept at the value the rule gives, flagged in confidence): Germany nEHS and Austria nEHS (fixed price, widely known, but legally allowances on suppliers = no); Japan (upstream = no); Colombia, Argentina, Mexico (collected at first sale of the refined product = yes); South Africa (facility tax plus a carbon levy inside the petrol/diesel fuel levy = yes); Australia 2012 (facility obligation, private road fuel excluded, but shown on electricity bills = no).

Unit of analysis: a distinct legal instrument. Successor instruments in the same jurisdiction are separate rows, with end_mode "replaced" when the obligation continued under a system at least as strict or a linked/higher-level one. An instrument struck down or cancelled before any compliance obligation began is not in the at-risk set; it is recorded with status "never operated".
