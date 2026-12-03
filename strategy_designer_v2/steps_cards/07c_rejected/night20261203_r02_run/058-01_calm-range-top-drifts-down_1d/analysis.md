---
line: 7.c no effect
backtest: 058-01_calm-range-top-drifts-down_1d
idea tested: 058-01_calm-range-top-drifts-down
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3682 USD
---
## Findings
- **F1:** In choppy calm bars, closes in the lower half of the 20-day high-low range were followed by a fall, not the rebound the brief expects. The mean 5-day excess return was -4.47 % (Welch-free day t -2.21, 35 cases on 26 days, total move -3.46 %, strength -0.44). That total move is about 10 times the 0.34 % cost of a trade.
- **F2:** The fall after lower-half closes in choppy calm grows with the horizon. It was -2.38 % over 3 days (t -1.97, 57 cases), -4.47 % over 5 days (t -2.21, 35), -6.03 % over 7 days (t -2.53, 29) and -8.67 % over 10 days (t -2.82, 19 cases on 14 days).
- **F3:** The tested side is wrong in choppy calm. Closes near the range top (position above 0.6) were followed by a +2.07 % 5-day excess rise (t 1.93, 17 cases), and the forecast-weighted measure was -0.0016 (t -0.22, 255 cases). Across the range the 5-day excess rises from bottom to top (Spearman 0.21; 0.32 at 10 days).
- **F4:** The fall below the middle is graded from the middle down, but not within the lower half. The 5-day excess was -1.65 % for closes near the middle (16 cases), -5.14 % for the lower-middle band (t -2.01, 15 cases) and -4.37 % for the bottom band (t -1.39, 14 cases). A short weighted by distance below the middle earned +2.33 % per case over 5 days (t 2.19) and +4.50 % over 10 days (t 2.49). The Spearman inside the lower half was about 0 (-0.08).
- **F5:** The downward follow-through after lower-half closes is specific to calm choppy markets. In choppy agitated bars the same closes gave +0.35 % over 5 days (t 0.14, 41 cases). In falling calm bars, closes in the bottom quarter of the range gave only -1.97 % (t -1.09, 58 cases).
- **F6:** The fall after lower-half closes in choppy calm points the same way on every coin and every window. By coin it was ADA -8.17 %, BTC -4.64 %, LTC -3.40 % and XMR -4.06 %. By window it was w3 -0.84 %, w8 -7.66 %, w12 -9.17 %, w13 -8.60 % and w18 -2.51 %. However, w18 holds 20 of the 35 cases, so the sample is thin.

## Ideas
- `058-01.c1_calm-range-lower-half-follow-through` (from F1, F3, F4, F5, F6): In a choppy, calm market, the further a coin's close sits below the middle of its 20-day high-low range, the larger its fall over the next 5 days.
- `058-01.c2_calm-range-lower-half-slow-fall` (from F2, F4, F5): In a choppy, calm market, the further a coin's close sits below the middle of its 20-day high-low range, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
