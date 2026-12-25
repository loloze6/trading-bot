# Work 19, part E (group 3 of part A): expected, before any of its new answers is opened (2026-12-25, morning)
18 records, each failed one step then: 1 on 4-hour bars (189 of 465 windows missing), 17 on daily bars (4 to 89 missing).

| | Step 5 will turn | Step 6 will turn |
|---|---|---|
| 4 hours (t 4.69, Sharpe 1.01 but 0.23 below holding) | 0 | 0 |
| Daily, 43 to 89 windows missing (4 records; t 0.69 to 1.77) | 1 gains "confirmed" (t 1.77 or 1.59) | 0 |
| Daily, 4 to 11 missing (13 records) | 0 to 1 (nearest: `031-01...thursday-close`, t 1.98, may gain; `037-01`, t 2.15, may lose) | 1 (nearest: `031-02...width-graded`, 0.06 above holding, may lose; `049-01`, 0.01 below, may gain) |
| **All 18** | **1 to 2** | **1** |

- Most "inconclusive" here had t above 2 and failed the plan's second check: a few windows more seldom change that.
- By direction: as many gained as lost, for they were not chosen on a good answer.
- Old days: the same, gap 0, on the daily records; windows "gone" possible (an XRP window 20).
- A surprise would be: 4 turns or more in step 5, or old days that differ.

## What came (2026-12-25, 14:35 Paris; `E.csv`, `days/E/`, 7.6 MB)
| | Expected | Came |
|---|---|---|
| Complete | 18 | **18 of 18** |
| Old days that differ | 0 | **0** |
| Step 5 turns, all kinds | 1 to 2 | **3** |
| of which "confirmed" gained / lost | 1 to 2 in all | **1 / 0** |
| Step 6 turns | 1 | **0** |

- **Gained "confirmed":** `031-01.g1.g1.g2.g1_thursday-close-trend-into-weekend_1d`, t 1.98 to 2.07, 8 windows added. It was the nearest to the bar, and stays barely above it; step 6 still says it does not pay (Sharpe 0.55).
- **The two other turns are between two answers that both say no:** `070-01` "no effect" to "inconclusive" (t 0.69 to 1.16); `031-02.b1_sharp-daily-fall-rebounds` "inconclusive" to "no effect" (t 1.02 to 0.95).
- **Nearest to losing:** `037-01`, t 2.15 to 2.05.
- **Largest move:** `058-02..._convex-range-edge`, Sharpe 1.53 to 2.18 with 89 windows added; still "inconclusive" in step 5 (t 1.18 to 1.55).
- **Old days gone, 843 in 3 records.** XRP window 20 in all three (a hole of 2 days in its prices), as said before. **Not expected:** `031-02.b1.d1_sharp-fall-rebounds-in-turbulence` also loses ADA w10, SUI w24, XMR w5 and XRP w6: it ran on them then, and today's rule refuses them because the coin's history is shorter than the plan's warm-up (122 days asked). Cause, read in its own `run.md`: it was made on 2026-11-27, when the only rule was the coin's first 90 days; the rules on warm-up and holes came after (a sister record of 2026-11-29 has them). A record can also hold windows TOO MANY, which a count of missing windows does not see. 76 of the 215 records of `jobs.csv` have a `run.md` of that older kind.
- **Time:** the daily records took 11 to 16 minutes each, 4 calls at a time.
- **Coins read:** the 25 of `common_record_coins()`, named. ICP, CVX, QNT, MANA were not read.
