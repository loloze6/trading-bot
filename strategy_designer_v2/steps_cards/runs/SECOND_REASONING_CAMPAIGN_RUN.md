# The reasoning layer's second campaign: the three fixes of the first (2026-12-10)

(Written before it runs, the designer, ~02:45 Paris.)

## Purpose
Read the three fixes made after the first campaign (`REASONING_FIRST_CAMPAIGN_RUN.md`, "Defects"), on a fresh campaign
on the live portfolio: the choose rule (a never-tested hypothesis before a retest), the challenge given the earlier
tests, read_test following a supported cause with a candidate fix (a `change`).

## Settings
Campaign `second_20261210`, `--turns 15`, `--budget 12` USD, model `claude-opus-5-5`; a new diagnosis.

## Expected outcomes (fixed before)
1. **The fixes work:** retests take at most 3 of the 15 turns; no hypothesis is tested more than twice; the judge is
   called at least once (a `change` tested); no step stops the campaign.
2. **Partly:** one or two of those hold.
3. **Not:** none holds; the reading names which fix did not act and why.
Also read: whether a judged change helps (by its band) and what it is; the five findings F1 to F5 of the first card.

## Reading
(below, after the campaign)
