---
line: 7.c no effect
backtest: 127-01.e1.e1_stretched-heavy-volume-next-day_1d
idea tested: 127-01.e1.e1_stretched-heavy-volume-next-day
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4198 USD
---
## Findings
- **F1:** Among rising-market heavy-volume days with the close above its 20-day mean, the stretch does not grade the next move: the Spearman correlation of stretch with excess return is -0.04 at 1 day, -0.003 at 3 days and -0.04 at 5 days, and by stretch bin the 1-day excess runs +0.37 %, +1.18 %, +1.65 %, -0.46 %, +1.16 % for 0-0.5, 0.5-1, 1-1.5, 1.5-2 and over 2 swings, which is not monotone.
- **F2:** What grades the move in a rising market is the volume ratio itself. On closes above the 20-day mean, the 1-day excess is +0.13 % (t 0.57, 1178 cases) at a volume ratio up to 1, +1.08 % (t 2.47, 435) at 1-1.5 and +1.43 % (t 2.77, 335) at 1.5-2.5. Over 3 days the same groups give -0.18 % (t -0.23), +4.50 % (t 3.06, 145) and +4.14 % (t 2.28, 102).
- **F3:** Across all rising days, the slope of excess return on log volume ratio is +0.54 % per log unit (t 2.00, 3555 cases) at 1 day and +2.04 % (t 1.69, 1156) at 3 days. It is positive on both up days (+0.66 %, t 1.68) and down days (+0.42 %, t 1.34).
- **F4:** Only the close above the 20-day mean lets heavy volume carry upward. Below the mean, a volume ratio of 1-1.5 is followed by -0.77 % at 1 day (t -1.48, 208) and 1.5-2.5 by +0.13 % (t 0.17). Over 3 days the same groups give +0.19 % and -1.17 %.
- **F5:** The brief's late fade is not there. Heavy-volume days stretched more than 2 swings still rise +1.16 % excess over 1 day (t 2.32, 611 cases) and +4.63 % over 3 days (t 2.00, 193). Light-volume days at the same stretch give only +0.21 % (t 0.54) and -0.14 %.
- **F6:** The heaviest bursts fade at 1 day. A volume ratio above 2.5 on a close above the mean gives -0.17 % (t -0.14, 131), and over 3 days +2.44 % (t 0.42, 51).
- **F7:** The volume effect is uneven in time and across coins. On heavy-volume days above the mean, the 1-day excess is +2.71 % in 2017 (t 3.37, 173 cases) against +0.33 % in 2020 (t 0.78, 277), with 2018-2019 negative. The volume slope is positive on 7 of 9 coins, ATOM's is negative (t -1.88) and BCH's is slightly negative (t -0.43).

## Ideas
- `127-01.e1.e1.c1_rising-heavy-volume-continuation` (from F1, F2, F3, F4, F5): In a rising market, on a day that closes above its 20-day mean, the heavier the day's volume against the coin's 30-day average volume, the larger the coin's rise over the next 3 days.
- `127-01.e1.e1.c2_volume-graded-next-day-continuation` (from F2, F3, F5, F6): In a rising market, on a day that closes above its 20-day mean, the heavier the day's volume against the coin's 30-day average volume, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
