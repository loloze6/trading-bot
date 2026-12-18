---
line: 7.c no effect
backtest: 135-02_laggards-rise-in-broad-rises_1d
idea tested: 135-02_laggards-rise-in-broad-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6120 USD
---
## Findings
- **F1:** At the plan's 5-day horizon the gap to the leaders predicts nothing in broad rises. On the non-overlapping 5-day grid with breadth ≥ 0.2, the Spearman correlation of the gap with the coin's excess return is 0.061 (p 0.23, 385 cases, 58 days), and with its return against the other coins it is -0.030 (p 0.56). Step 5's measured size is +0.20 % per case (t 0.32), below the 0.33 % a trade costs.
- **F2:** Over the next 10 days in broad rises, the market did the opposite of a catch-up. Coins in the bottom third of the 10-day ranking did 5.05 % worse than the other coins (t -1.97, 73 cases, 29 days) and 3.03 % worse than their normal drift. The top third did 2.21 % better than the other coins and the middle third 5.66 % better.
- **F3:** Over the next 20 days in broad rises, the laggards fell further behind. They did 6.50 % worse than the other coins (t -2.39, 35 cases, 13 days) and 12.78 % worse than their normal drift, with a raw return of -3.25 %. The gap to the top third had a correlation of -0.180 with the return against the other coins (p 0.084), and -0.119 over 10 days (p 0.095).
- **F4:** The momentum grows with breadth. The correlation of the coin's 10-day rank with its next return against the other coins rises from -0.099 in the lowest breadth quartile to +0.070 in the highest over 10 days, and from -0.164 to +0.190 over 20 days. In broad rises the 10-day rank's day-clustered t on that relative return is 1.85 at 10 days (on the excess return, 2.08) and 1.84 at 20 days.
- **F5:** The 10-day effect in broad rises points the same way in 4 of 5 years. The rank-to-relative-return correlation was 0.33 in 2017, 0.16 in 2019, 0.27 in 2020 and 0.06 in 2021, against -0.08 in 2018. At 5 days the same correlation is mixed: -0.20 in 2018, -0.03 in 2020 and 0.04 in 2021.

## Ideas
- `135-02.c1_laggards-keep-lagging-broad-rises` (from F2, F3, F5): When most of the run's coins rose together over the last 10 days, a coin that is far behind the third of the other coins that rose most over those 10 days falls short of its normal drift over the next 10 days: the larger its gap to the leaders, the larger its shortfall.
- `135-02.c2_broad-rise-relative-momentum-continues` (from F2, F4, F5): When most of the run's coins rose together over the last 10 days, a coin's 10-day move against the other coins carries on over the next 10 days: the further ahead of them it stands, the more it rises above its normal drift, and the further behind, the more it falls below it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
