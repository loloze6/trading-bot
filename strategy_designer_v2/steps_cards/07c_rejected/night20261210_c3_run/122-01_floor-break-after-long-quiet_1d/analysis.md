---
line: 7.c no effect
backtest: 122-01_floor-break-after-long-quiet_1d
idea tested: 122-01_floor-break-after-long-quiet
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4309 USD
---
## Findings
- **F1:** Over the plan's 5 days, a close below the 20-day low in rising calm moves with the coin's normal drift: 14 grid cases on 11 days end +0.25 % above the 5-day drift on the long side (t 0.10, 71 % up), and step 5 measured -0.93 % in the short direction (t -0.68, 58 cases, 44 days).
- **F2:** In the first two days the market bounces off the break: the 1-day return is +1.6 % above drift (t 1.31, 21 cases, 17 days, 76 % up) and the 2-day return +2.5 % (t 1.45, 19 cases, 15 days, 84 % up), which cancels any fall at 5 days.
- **F3:** The fall the brief predicts shows only on a longer horizon: against the drift of all windows, the break cases end -4.5 % at 10 days (t -1.30, 11 cases, 9 days), -14.2 % at 15 days (t -1.91, 11 cases, 9 days) and -14.7 % at 20 days (t -1.82, 9 cases, 8 days), with only 27-33 % ending up; on every break bar (overlapping) the 20-day figure is -11.4 % (t -2.19, 24 % up).
- **F4:** That later fall rests on few episodes: there are only 21 break bars in rising calm, on 6 coins and in 5 windows; XMR's 2 breaks in w13 (2020) lose -42 % over 20 days; ETH's 6 breaks gain +4.9 %; w18's 9 breaks gain +1.7 %.
- **F5:** In 81 % of the breaks (21 cases) the coin closes back above the broken floor within 20 days, yet its lowest close in those 20 days is on average -9.6 % below the break's close: the coin bounces, then slides.
- **F6:** The quiet stretch before the break does not grade the move: by tercile of bars since the last break (2, 20 and 69 days) the 5-day return is +3.9 %, +2.9 % and +5.1 %; the Spearman correlation of that age with the 20-day return is -0.07; step 5's slope on quiet_age is -8.7e-06.
- **F7:** The rising-calm regime carries a strong drift that a short has to beat: the 5-day grid mean is +2.1 % (+1.5 % over all bars) and the 20-day grid mean is +8.5 % (+6.1 % over all bars). Even so, the break cases end below the all-window drift at 15 to 20 days (F3).
- **F8:** Against the cost of a trade (0.29 %), the 5-day total move of -1.78 % is a small fraction of the coin's usual move (-0.084 of 11.88 %). The 15-to-20-day gap to drift of about -14 % (F3) would be about 50 times the cost, if it holds outside the XMR episodes.

## Ideas
- `122-01.c1_floor-break-slides-slowly` (from F1, F2, F3, F5, F8): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, after a bounce in the first two days, and the fall is larger the longer the coin had gone without such a break before it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
