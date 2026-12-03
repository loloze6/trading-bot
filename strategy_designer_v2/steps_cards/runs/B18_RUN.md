# B18 (2026-11-28): do the short strategies confirm and pay on the calmer coins? (written before the run)

**The operator (2026-11-28):** "I give my go for both" (this test and the mirror, `B19_RUN.md`), each in its own
session. No model call; engine time only.

## Purpose
One question: **do the 13 short candidates of falling and choppy markets, unchanged, confirm and pay on the calmer half
of the coins, where B17 saw them earn (16.9 against 2.2 bps a day, from the saved records)?** This time judged by the
bot's backtest and by steps 5 and 6, the workflow's own judges.

On the 25 coins together: 6 of the 13 are confirmed, **0 pay** (their common records).

## Method (`topics/57_review/b18/shorts_by_swing.py`)
- The 13: the family "falling or choppy markets, short" of `topics/57_review/b17/families.json` (11 of night 9, 1 of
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
(2026-11-28, about 23:55 Paris; the 13 files of `topics/57_review/b18/halves/`; one session, about 2 hours, no crash)

**Outcome: S3, no difference that the judges see. No rule is proposed.**

| On | Coin-windows (a daily strategy) | Confirmed (of 13) | Pay (of 13) | Median t | Median Sharpe of the book |
|---|---|---|---|---|---|
| All 25 coins | 457 | 6 | 0 | 2.07 | 0.55 |
| The calmer half | 210 | 3 | **0** | 1.50 | 0.58 |
| The wilder half | 210 | 2 | 1 | 1.77 | 0.49 |

- **The effect is not stronger on the calmer coins:** the t is higher on the calmer half for 3 of the 13 strategies
  only; five strategies read "no effect" there (t 0.6 to 0.8) and are unclear on the wilder half (1.6 to 1.9).
- **The books do earn a little more on the calmer coins,** as B17 saw: the Sharpe is higher on the calmer half for 11
  of the 13 (median 0.58 against 0.49). But the difference is small and no book comes near paying there (step 6 asks
  about 0.8 and more, and more than holding the coins).
- So B17's "16.9 against 2.2 bps a day" was real money in the saved records, but it is not an effect the judges
  confirm, and it does not turn a short strategy into one that pays.
- The one book that pays on a half pays on the wilder one (070-01, relief fade; Sharpe 0.89), unconfirmed there.
- The rerun gives the stored verdicts again on the 25 coins (6 confirmed, 0 paying), but for the hourly strategy's
  windows the engine stops on, as in its stored record.

**Step back.** "A short strategy has its coins" is not supported: choosing the calmer coins does not make night 9's
finds pay. They stay what the common records said: real for about half of them, at a t of about 2, and not paying.
What they lack is not the right coins.
