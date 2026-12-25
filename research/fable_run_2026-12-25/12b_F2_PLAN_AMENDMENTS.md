# F2 plan amendments

## Amendment 1, 2026-12-25 04:30 UTC, before any blind coding or test
**What was seen.** The health collector reached its cap of 40 studies in 9 minutes. Its log lists 24 eligible studies it did not reach. Only the counts by category were looked at: 130 rows, of which 71 have a good direction and 11 are recorded as harm. No coding exists yet and no test has been run.

**Change.** Each lane gets a second batch of up to 40 further studies, continuing the same query lists from where the first batch stopped. The reason is statistical power: about 11 harm rows are too few to test a prediction of harm.

**Also changed for the second batch.** Where an open copy of the paper exists, the collector checks the recorded directions against the results section and marks the study as read in full. The first batch was read almost entirely from abstracts (39 of 40), and on 24 December abstracts gave a stronger result than full texts.

**Unchanged.** Inclusion rules, row format, blind coding, tests and pass marks.
