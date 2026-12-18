---
line: 7.c no effect
backtest: 133-01.c1_agitated-market-yield-shift-40-days_1d
idea tested: 133-01.c1_agitated-market-yield-shift-40-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3930 USD
---
## Findings
- **F1:** The tested effect is missing almost everywhere. On non-overlapping grids, the yield's 20-day change scaled by its usual size predicts the coin's unusual return with t between -0.14 and +0.59 at horizons of 5, 10, 20 and 40 days (240 cases on 71 days at 20 days, 90 cases on 26 days at 40 days). The verdict's own measure gives t +0.93 on 52 dates, and the size is -1.74 % per case with t -0.36, which is about -5.4 times the 0.32 % cost of one trade.
- **F2:** The agitated regime, which the tested idea names, adds nothing. There the 40-day graded bet has t 0.98 on only 19 days, and at 20 days t 0.65 on 50 days, about the same as in calm markets (t 0.49 on 35 days).
- **F3:** The trend regime is where the effect shows. In a falling trend the graded bet over 20 days points the idea's way with mean 0.083 and t 1.95 on 75 cases over 32 days, and it is positive at every horizon (t 1.46, 1.44, 1.95 and 0.73 at 5, 10, 20 and 40 days). In a rising trend it fades to t -0.21 at 20 days and -1.11 at 40 days, and in a choppy trend it points the other way (t -1.62 at 10 days).
- **F4:** In a falling trend the effect is graded and sits on the yield-rise side. Over the next 20 days, the tercile with the largest 20-day yield rise (mean z +1.46) has an unusual return of -10.6 %. The middle tercile (z +0.19) and the falling-yield tercile (z -1.07) both have +1.1 %, so an unusual yield fall does not lift the coin more than a flat yield.
- **F5:** This falling-trend effect at 20 days repeats across years and coins. Its mean is positive in every explore year: 2018 +0.035, 2019 +0.105, 2020 +0.087, 2021 +0.132, with t from 0.57 to 1.39. It is positive on BTC (t 2.19, 20 days), LTC (t 1.93, 26 days) and ZEC (t 1.50, 22 days).
- **F6:** Neither the lookback nor the delay explains the null. With 5-, 10- or 60-day yield changes instead of 20, the graded t stays between -1.48 and +0.72. Coins do not react to the yield on the day it moves either: the same-day correlation is 0.003 and the next-day correlation -0.013 over 2,947 days with a yield change.

## Ideas
- `133-01.c1.c1_yield-rise-sinks-falling-coins` (from F3, F4, F5): When the US 2-year Treasury yield has risen over the past 20 days by more than its usual 20-day change over the past year, the coin falls over the next 20 days, only while the coin's market is falling. The larger the rise against its usual size, the larger the fall.
- `133-01.c1.c2_falling-market-yield-shift-20-days` (from F3, F5, F1, F2): In a falling market, the more the US 2-year Treasury yield has risen over the past 20 days, measured against its usual 20-day change over the past year, the more the coin falls over the next 20 days (and the more it has fallen unusually, the more the coin rises).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
