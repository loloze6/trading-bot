# B18 (2026-11-28): do the short strategies confirm and pay on the calmer coins? (written before the run)

**The operator (2026-11-28):** "I give my go for both" (this test and the mirror, `B19_RUN.md`), each in its own
session. No model call; engine time only.

## Purpose
One question: **do the 13 short candidates of falling and choppy markets, unchanged, confirm and pay on the calmer half
of the coins, where B17 saw them earn (16.9 against 2.2 bps a day, from the saved records)?** This time judged by the
bot's backtest and by steps 5 and 6, the workflow's own judges.

On the 25 coins together: 6 of the 13 are confirmed, **0 pay** (their common records).

## Method (`topics/b18_review/shorts_by_swing.py`)
- The 13: the family "falling or choppy markets, short" of `topics/b17_review/families.json` (11 of night 9, 1 of
  night 8, 1 hourly weekend strategy).
- For each: step 4 rerun on the 25 portfolio coins (the common record's own code); then, **window by window**, the
  coins that ran it are ranked by their swing over the 365 days before the window's first day and split at the median:
  the calmer half, the wilder half. Steps 5 (the strategy's own `measure.py`, with the direction check) and 6 on all
  the coin-windows, on the calmer half's, on the wilder half's.
- A half holds half the data: its t is lower for that reason alone (about 0.7 of the whole's for the same effect). So
  the two halves are compared with each other, and the calmer half with the whole.

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| S1 | The shorts work on the calmer coins | on the calmer half: more confirmed than on the wilder half and at least as many as on all coins (6), **and at least 4 of the 13 pay** (0 pay on all coins) |
| S2 | Real there, but it does not pay | the calmer half confirms more than the wilder, fewer than 4 pay |
| S3 | No difference | the two halves confirm and pay alike |
S1 leads to a proposed rule for the operator ("a short strategy trades the coins that swing less than the median") and
its build; S2 and S3 to none.
**The limit said in B17 stands:** these strategies were found on the 6 old coins, which are among the calmest; a
success on the calmer half partly repeats that. What is new here is the judges (steps 5 and 6) and the coins beyond
those 6 that fall in the calmer half as years pass.

## Reading
(after the run)
