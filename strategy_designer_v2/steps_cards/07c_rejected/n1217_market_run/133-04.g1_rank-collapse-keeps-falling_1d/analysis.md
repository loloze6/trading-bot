---
line: 7.c no effect
backtest: 133-04.g1_rank-collapse-keeps-falling_1d
idea tested: 133-04.g1_rank-collapse-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4406 USD
---
## Findings
- **F1:** The tested idea showed nothing on its own test: per case over 3 days the unusual fall was +0.14 % (t 0.41, 1245 cases on 1114 days), only 0.021 of a usual 9.00 % move, and the cases with more places lost fell 0.90 % less than the others, so the grading points the wrong way.
- **F2:** The day's rank does not sort what follows over 1 to 5 days. On the 3-day grid the five fifths of today's rank show unusual moves of -0.65 % (t -1.33), +0.36 %, -0.02 %, -0.16 % and +0.45 % (t 0.61). The slope of the 3-day move on places lost has a t of -1.73 (2986 cases) and on the 1-day grid -0.55 (9223 cases), although the rank tracks the day's return (correlation 0.42).
- **F3:** On my own 3-day grid, a collapse from the top fifth to the bottom fifth was followed by a -1.52 % unusual move (t -2.25, 248 cases on 221 days), and a loss of half the ranks or more by -1.26 % (t -2.35, 527 cases). Measured from the next day's close instead, step 5 found nothing (F1). The same collapse shows -0.33 % (t -1.20) at 1 day, -0.37 % (t -0.75) at 2 days and -0.72 % (t -0.55) at 5 days, so the 3-day continuation depends on which bar is read and is not a stable effect.
- **F4:** That 3-day continuation sits in a few places. For losses of half the ranks or more it is 2018 (-5.25 %, t -3.22, 67 cases), LTC (-2.37 %, t -3.25, 118 cases) and DOGE (-3.86 %, t -3.26, 40 cases). It is absent in 2019 (+0.15 %, 100 cases) and 2021 (-0.42 %, 164 cases), and on ATOM (-0.04 %), FIL (+1.41 %) and TRX (+1.92 %).
- **F5:** What the market did instead was the brief's reversal, over a longer horizon, after a jump up the ranks. After a coin rose by half the ranks or more in a day, it fell beyond its drift by -2.17 % over the next 5 days (t -2.45, 279 cases on 212 days) and by -5.01 % over the next 10 days (t -2.40, 135 cases on 104 days). A full jump from the bottom fifth to the top fifth was followed by -4.20 % over 10 days (t -1.30, 59 cases).
- **F6:** On the drop side the 10-day sign also turns to a give-back: +3.04 % after a loss of half the ranks or more (t 1.35, 161 cases) and +2.51 % after a full collapse (t 0.82, 76 cases). Across all bars, the 10-day unusual move, in units of the usual move, rises with the places lost the day before (slope 0.140, t 1.95, 830 non-overlapping cases), so it is graded in the reversal direction.
- **F7:** Holding the tested signal lost money. The book's Sharpe was -0.47 and it lost 5.2 % a year over 10.6 years. The total move per case was -0.9 times the 0.34 % cost of a trade, and the unusual move only 0.4 times that cost, so no holding, sizing or threshold change on the 3-day continuation can pay.

## Ideas
- `133-04.g1.c1_rank-jump-gives-back` (from F5, F6, F2): When a coin's place among the market's large coins by the day's move jumps up from one day to the next, the coin falls back against its normal drift over the next ten days, and the more places it gained, the larger the fall.
- `133-04.g1.c2_rank-change-reverses-ten-days` (from F6, F5, F1): A coin's one-day change of place among the market's large coins by the day's move is followed by a move the other way over the next ten days: after a jump up the ranks it falls, and after a drop down the ranks it rises. The larger the change of place, the larger the move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
