---
line: 7.c no effect
backtest: 063-01.d2.e1_calm-rise-strong-week-continues_1d
idea tested: 063-01.d2.e1_calm-rise-strong-week-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4235 USD
---
## Findings
- **F1:** Over the plan's 10-day horizon the effect lives only in the strongest weeks. On the 10-day grid in rising calm (73 cases), the top quintile of the scaled 5-day move (mean 1.81 usual swings) is followed by +12.4 % excess return (t 1.75, 15 cases). The other four quintiles sit between -2.1 % and +2.1 % (t between -0.56 and 0.39). This is why the overall mean stays near zero (+1.9 %, t 0.78) despite a rank correlation of 0.26.
- **F2:** The short half of the forecast does not continue; the coin keeps rising after a weak week. After the strongest 5-day falls (bottom quintile, -0.85 swings), the next 10 days give -2.1 % excess (t -0.56) but +0.7 % total. At 5 days the bottom quintile gives +0.4 % excess and +1.9 % total. A short bet in a rising calm market earns nothing.
- **F3:** On the long side alone, the effect is graded and shows over 5 days. On rises only (85 grid cases), the 5-day excess by tercile of the scaled move is -1.2 %, -0.2 % and +6.9 % (top tercile t 1.99), with a rank correlation of 0.28. The move × z-score product has t 1.79. Without XRP the top tercile is still +3.3 % (t 1.55) and the product's t is 2.06.
- **F4:** The long-side continuation holds on every grid offset. With the strongest fifth defined as a scaled 5-day move of at least 1.14 swings:
- **F5:** The strongest fifth at 5 days is positive on every coin but concentrated in one year:
- **F6:** The brief's own one-day move gives the same long-side shape at 5 days, but weaker. The top quintile of the scaled one-day rise (1.74 swings) is followed by +6.5 % excess over 5 days (t 1.75, 30 cases), against -2.2 % to +1.2 % in the other quintiles.
- **F7:** The long-side move is far larger than a trade's cost. The top tercile's +6.9 % excess and +8.3 % total over 5 days are about 24 and 29 times the 0.29 % a trade cost. The tested long-and-short form instead showed -0.53 % total per case, -1.8 times the cost.

## Ideas
- `063-01.d2.e1.c1_calm-uptrend-strong-week-continues` (from F1, F2, F3, F4, F5, F7): In a rising, calm market, the larger a coin's rise over the last 5 days against its usual daily swing (the standard deviation of its daily returns over the past 30 days, scaled to 5 days), the larger its rise over the next 5 days.
- `063-01.d2.e1.c2_calm-uptrend-big-day-continues` (from F2, F6, F7): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
