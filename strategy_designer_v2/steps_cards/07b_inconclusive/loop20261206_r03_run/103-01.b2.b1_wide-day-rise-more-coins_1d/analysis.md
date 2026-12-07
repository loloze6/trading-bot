---
line: 7.b inconclusive
backtest: 103-01.b2.b1_wide-day-rise-more-coins_1d
idea tested: 103-01.b2.b1_wide-day-rise-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4070 USD
---
## Findings
- **F1:** The test's own result points the way the idea predicts but is too weak to read: the slope t is 1.04 on 1,373 in-regime grid cases over 591 days, and the per-case unusual move is +0.56 % (t 1.02, 445 days, strength 0.066). All 19 coins in all four folds were already used, so no more data is available to firm it up.
- **F2:** There is no graded rise. On the explore windows at 3 days, the excess return by quintile of the range ratio is +0.58 %, +0.26 %, −0.34 %, −0.37 % and +2.78 %. By decile it swings without order: decile 5 is −2.28 % (t −1.85), decile 8 is +4.64 % (t 3.29) and decile 9, the widest days, is only +0.91 % (t 0.37). The plain correlation is 0.047, and with the squared positive range it is −0.002.
- **F3:** All of the effect sits in the widest fifth of days, and even there it cannot be told from zero. At 3 days, ratio at least 0.33: +2.78 % on 100 cases (t 1.83) against +0.03 % on the rest (t 0.06). At 4 days: +4.11 % on 75 cases (t 1.82) against −0.34 %. At 2 days: +1.22 % (t 1.19).
- **F4:** The effect does not hold at nearby horizons. Wide days give +1.30 % at 3 days (t 1.26) but −0.38 % at 5 days (t −0.22) and +1.87 % at 10 days (t 0.60). Narrow days at 5 days give +1.17 %, more than the wide days.
- **F5:** The book's forecast does not grade the move either. Its lowest tercile of positive forecasts averages −1.36 % (t −0.95), the middle +3.47 % (t 3.18) and the top +1.79 % (t 0.84).
- **F6:** Where the wide-day move shows, it rests on a few coins and one year. BTC gives +2.91 % on 42 cases (t 2.42) and ATOM −3.54 % on 11. The year 2017 gives +3.78 % (t 2.35) and 2020 +0.01 % on 17 cases.
- **F7:** The wide-day move is not about the day's direction: among the widest fifth, down-close days give +2.63 % (t 1.29) and up-close days +2.90 % (t 1.65). However, the test's own down-close check came out at −0.06 %.

## Ideas
- No ideas: The theme's effect is not clearly in the data. All the data was used (F1); the rise does not grow with the day's width (F2, F5); it shows only as a step on the widest days, still short of t 2 (F3); it fades at nearby horizons (F4) and rests on BTC and 2017 (F6). No amendment that stays graded and on the theme would give a clearer answer.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
