# n1217_fast4h_run: results (fast ideas on 4-hour bars)

Run stopped 2026-12-18 06:17 UTC: **budget reached (38.65 of 38.00 USD)**. Same run name, same theme, same brief throughout (no new brief written).

## The brief (quoted, opening)
> When a 4-hour bar pushes beyond the highest high or lowest low of the coin's last day or so of bars and then closes back inside that range, the price tends to move the opposite way over the next few bars. [...] The effect should be strongest when the sweep's bar carries heavy volume against recent bars.

(`01_brief/briefs/133_intraday-stop-sweep-reversal.md`; the run's discoveries added briefs 136 to 140.) Data use 2, 12 research coins, 4-hour bars.

## Counts
| | |
|---|---|
| Ideas tested (rows in the table) | 26 (10 without parent) |
| Step 5 | 9 confirmed, 12 inconclusive, 5 no effect |
| Step 6 | 5 profitable enough, 21 not profitable enough |
| Real and paying (confirmed and profitable) | **4** (the run had 1 at the 18.37 USD count) |
| Judge / box | not judged: the run serves no need; no box assigned |
| Unseen-dates test | none ran; no register key for any idea |
| Step 7 lines | 7.g 21, 7.b 12, 7.c 5, 7.d 5, 7.e 1 |

## Real and paying
| Id | Idea | Box | Common record (04_backtest/n1217_fast4h_run/common/backtests/) | Register key | Step 5 / step 6 |
|---|---|---|---|---|---|
| 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation | long when a 4h bar closes above the 24h high, rise over 12h growing with volume heaviness and depth of close | none | `..._4h` folder of the same id | none | +3.58 / Sharpe 1.51, minus holding 0.43, Calmar 1.30 |
| 136-02_heavy-volume-breakout-continuation | long after a close above the 24h high on volume above the 5-day average, held 12h | none | `136-02_heavy-volume-breakout-continuation_4h` | none | +3.48 / 1.38, 0.30, 0.87 |
| 140-01.b1.d2_heavy-up-bar-after-5-day-rise | long a heavy-volume up bar for 24h, sized by the coin's 5-day rise | none | `140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h` | none | +2.73 / 1.37, 0.28, 1.24 |
| 140-01.b1.d3_rising-market-heavy-up-momentum | same, only in a rising market | none | `140-01.b1.d3_rising-market-heavy-up-momentum_4h` | none | +2.72 / 1.38, 0.27, 1.37 |

Also profitable at step 6 but only inconclusive at step 5 (not counted): 140-01.b1.d1_heavy-up-bar-rising-market (+2.10).
Reading note: the four share one mechanism (heavy-volume breakout or up bar, long, 12 to 24 h); they are likely close relatives. Not compared here (`ideas_similarities_check` is run by hand).

## Components built
1 wish answered (0.13 USD, loop turn 2026-12-17 08:56 UTC).

## USD by step (table, finished ideas: 32.57 USD; the loop's total 38.65 also counts discovery briefs and cut ideas)
step3 plan 5.21; step5 verdict 5.24; step6 0.00; 7.g 10.84; 7.b 5.31; 7.d 3.05; 7.c 2.27; 7.e 0.66; step 4 backtest 0.00 (390.4 min); common record 0.00 (90.1 min). 586.4 minutes in all.

## Failures and cuts
- The usage limit and the 2-hour task limit stopped the run 6 times; ideas cut and run again: 133-01.c1.g1.b1, 133-01.c1.g2.b1.b2, 137-01.b1 (twice), 140-01, 140-01.b1.d3. All finished on rerun; none lost.
- No step failed repeatedly; no refused model call was recorded in the journals.
- The run stopped past its budget (38.65 > 38.00) because the last idea was mid-run.
- Ideas still queued, not run: see `orchestration/loop/n1217_fast4h_run/queue.md`.

## Reading (five lines)
1. One mechanism pays on this subject: a heavy-volume close above the day's high, or a heavy-volume up bar, bought long and held 12 to 24 h. 4 ideas pass both steps.
2. The brief's own reversal (a sweep that closes back) is absent: all 4 first ideas had no effect; the money is in continuation.
3. The 4 winners are close variants: treat them as one candidate until the similarity check says otherwise.
4. Step 6 margins are thin (Sharpe about 1.4, minus holding 0.27 to 0.43); 21 of 26 failed on Calmar or Sharpe minus holding.
5. Next: unseen-dates test and the similarity check of the 4 against the existing book before any weight.
