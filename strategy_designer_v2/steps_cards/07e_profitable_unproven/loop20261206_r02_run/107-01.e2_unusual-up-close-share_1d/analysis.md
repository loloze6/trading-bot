---
line: 7.e profitable but not proven
backtest: 107-01.e2_unusual-up-close-share_1d
idea tested: 107-01.e2_unusual-up-close-share
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4297 USD
---
## Findings
- **F1:** The book does not earn from the idea it was built on. Date-pooled over 74 grid cases on 44 dates in rising calm, the excess up-close share alone predicts the next 10-day excess return with t 1.69. Once the 20-day return is added, the share's t falls to 0.30 while the return keeps t 1.70. Once the volatility-scaled 20-day rise (z20) is added, the share's t falls to -0.15 while z20 keeps t 1.98. This is the brief's own third way of being wrong: steadiness adds nothing beyond the size of the rise.
- **F2:** The size of the past rise, scaled by the coin's swing, carries the prediction. Alone, z20 has a date-pooled t of 2.67 and the raw 20-day return a t of 2.43. The 10-day excess return rises from -9.28 % in the lowest z20 quintile to -0.03 %, -0.19 %, +8.15 % and +11.80 % in the highest (about 15 cases each).
- **F3:** The book earns where its position follows the rise. Sorted by z20, the in-regime coin-days earn 7.8, 20.6, 29.5, 67.8 and 93.4 bps a day from the lowest quintile to the highest, with a mean position of 0.25, 0.66, 0.91, 0.92 and 1.03. The excess share is high when the 20-day return is high (top ret20 quintile: ex +0.115 against -0.105 in the lowest), so the book sizes up on large rises.
- **F4:** About half of the book's gain is the market's own rise. Over 842 regime days the book's mean is 48.9 bps a day: 24.6 bps from the coin's mean daily return times the position, and 24.3 bps from timing (t 2.11).
- **F5:** The gain rests on two coins and a few days. Summed per-coin-day gains are 2.55 for BTC and 2.21 for ETH out of 5.00; ALGO, BCH, DOGE and LTC are net negative. The top 20 coin-days carry 3.39 of the 5.00. Without BTC and ETH, ret20 has t 1.42 and ex t 1.19 on only 26 cases.
- **F6:** Within the same size of rise, a higher up-close share does not help consistently. In the middle ret20 tercile, high-share cases make -1.34 % excess over 10 days against +6.03 % for low-share cases (12 cases each). Only in the top tercile do high-share cases do better: +10.78 % (20 cases) against +6.78 % (5 cases).
- **F7:** The prediction from the 20-day return holds over several horizons, on overlapping-free grids in rising calm. Its t is 2.42 at 1 day (803 cases), 2.75 at 3 days (255), 2.27 at 5 days (149), 2.78 at 10 days (74) and 1.90 at 20 days (36). The share's t never exceeds 2.05 at any of these horizons.
- **F8:** Not every window or year earns. The losing ones are w18 (-0.39), w13 (-0.37) and 2021 (-0.24 summed, holding -7.6 bps a day). The gains come mostly from 2016, 2017 and 2020.

## Ideas
- `107-01.e2.e1_swing-scaled-calm-rise-continues` (from F1, F2, F3, F7): In a rising, calm market, the larger a coin's 20-day rise compared with its own daily swing over those 20 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
