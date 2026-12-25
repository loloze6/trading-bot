# Work 19, part D group 2 (6 records) and part A group 2 (3 hourly): result (checker C, 2026-12-25)
9 records of 9 made again in full, all complete. Lines: `D4.csv`; days: `days/D4/`. Expected turns, committed first: `EXPECTED_D4.md`.

| | Expected | Came |
|---|---|---|
| Step 5: loses "confirmed" | about 1 of 9 | **0** |
| Step 6: loses "profitable enough" | about 5 of 9 | **0** |

**All nine keep both answers. I was wrong on step 6, and by a lot.** But all nine books are smaller than they looked:

| Record | Windows then / now | t | Sharpe | Minus holding | Calmar |
|---|---|---|---|---|---|
| 018-05, 1h, monthly rise | 243 / 391 | 2.74 -> 3.35 | 1.50 -> 1.30 | 0.52 -> 0.46 | 1.37 -> 1.07 |
| 016-03...d3, 1h, weekly rise | 288 / 464 | 3.42 -> 3.60 | 1.52 -> 1.35 | 0.42 -> 0.36 | 1.55 -> 1.07 |
| 019-03...b2, 4h, pullback in rising week | 279 / 465 | 5.14 -> 6.80 | 1.46 -> 1.33 | 0.17 -> 0.24 | 1.53 -> 1.11 |
| 019-03...b1, 4h, thirty-day trend | 279 / 465 | 7.90 -> 8.76 | 1.89 -> 1.68 | 0.60 -> 0.59 | 2.20 -> 1.66 |
| 034-01.b1, 1d, nearness to high 10 days | 398 / 441 | 5.16 -> 5.16 | 1.51 -> 1.47 | 0.53 -> 0.45 | 1.01 -> 0.93 |
| 034-01, 1d, rising nearness to high | 398 / 441 | 2.57 -> 2.20 | 1.68 -> 1.61 | 0.70 -> 0.58 | 1.30 -> 1.19 |
| 002-01...b1, 1h, golden cross | 269 / 436 | 7.36 -> 8.07 | 1.66 -> 1.45 | 0.60 -> 0.51 | 1.64 -> 1.18 |
| 018-02, 1h, hourly breakout | 288 / 464 | 5.26 -> 6.30 | 1.75 -> 1.72 | 0.65 -> 0.73 | 2.62 -> 2.12 |
| 018-06, 1h, monthly rise weekly | 288 / 464 | 5.90 -> 7.42 | 1.64 -> 1.48 | 0.54 -> 0.49 | 1.62 -> 1.18 |

- **Sharpe and Calmar fall in 9 of 9** (Sharpe by 0.03 to 0.21, middle 0.16; Calmar by 0.08 to 0.53, middle 0.44); minus holding falls in 7. The line that bites is Calmar, above 0.75: the nearest is now 034-01.b1 (0.93). t rises in 7, stays in 1, falls in 1 (034-01, now 2.20, the nearest to 2).
- The windows back are mostly recent: on the 7 records at 1h and 4h, 140 of 148 to 170 of 186 start in 2021 or later. Nine coins had never been in those seven (ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE).
- Why I was wrong: I took G's one hourly record, near the line before, as the rule for books well above it.
- These t are the plans' own; part of them do not pool the days (finding 80), and more coins on the same days make such a t larger by itself. A rising t here is not more proof.

## Old days
Close, position and value: the same on every old bar, 9 of 9. The forecast differs in one record: 018-05, BTC, 1 to 14 May 2016, 320 bars of 705,740, no position held. Same picture as LTC in group G (today's warm-up starts earlier); the cause is likely, not shown: the old manifest was not kept.

Coins read: `common_record_coins()`, the 25. The shared records folder was not written. Killed processes: none new.
