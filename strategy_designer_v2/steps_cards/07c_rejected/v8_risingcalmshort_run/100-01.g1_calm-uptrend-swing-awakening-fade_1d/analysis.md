---
line: 7.c no effect
backtest: 100-01.g1_calm-uptrend-swing-awakening-fade_1d
idea tested: 100-01.g1_calm-uptrend-swing-awakening-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4703 USD
---
## Findings
- **F1:** Inside rising calm, on the non-overlapping grid, the coin beat its normal drift at every horizon rather than lagging it. The mean short-side unusual move was -0.03 % at 1 day (848 cases, t -0.18), -1.15 % at 5 days (164, t -1.21), -1.90 % at 10 days (77, t -0.84) and -3.53 % at 20 days (34, t -0.62). This matches the verdict's -3.61 % (t -0.94, 110 cases).
- **F2:** The tested swing ratio does not grade the outcome at any horizon. The slope of the short-side move on the 10-to-60-day swing ratio had t -0.76, 0.16, -0.52, -0.15 and +1.11 at 1, 3, 5, 10 and 20 days. At 20 days the ratio band 1.0–1.3 showed the coin beating drift at +10.8 % (t 2.36, 8 cases), and the band above 1.3 showed -3.4 % (t -0.23, 6 cases).
- **F3:** What the market did instead was momentum. Coins at or near their 20-day high (distance from it under 0.2 usual 20-day moves) went on beating their drift: short-side move -3.98 % at 5 days (62 cases, t -2.39), -7.39 % at 10 days (31, t -1.87) and -15.2 % at 20 days (11, t -3.28).
- **F4:** Coins already well below their 20-day high lagged their drift, and the lag grew with the depth of the fall. The slope of the short-side move on drawdown in usual moves was -0.066 (t -2.50, 164 cases) at 5 days, -0.140 (t -2.57, 77) at 10 days and -0.282 (t -2.60, 34) at 20 days. The band -1.0 to -0.5 gave +3.19 % at 5 days (33 cases, t 2.64) and +6.47 % at 10 days (15, t 1.98).
- **F5:** The drawdown effect sits almost entirely in the later windows. For drawdown at or below -0.5 usual moves, w10–w18 gave +3.08 % at 5 days (38 cases, t 2.54) and +6.51 % at 10 days (18, t 2.25). w1–w9 held only 4 and 1 such cases.
- **F6:** A single large down day in the last 5 days is followed by a lag only at 20 days, and the grading is uneven. The slope on the worst 5-day one-day move was -0.093 at 20 days (t -1.70, 34 cases), against t -0.38 at 5 days and -0.85 at 10 days. Worst days at or below -2 usual moves gave +13.0 % (4 cases, t 3.58), and -2 to -1.5 gave +11.3 % (8, t 1.23). The band -1.5 to -1 went the other way at -37.0 % (4, t -2.46).
- **F7:** The one-day measures do not support the shock theme at short horizons. The 1-day z of the signal bar had a slope of +0.0075 (t 2.23) at 3 days, meaning rises were followed by lags rather than falls. Its negative slope at 5 and 10 days (t -3.96, -3.24) came from rises above 2 usual moves (5 to 7 cases, mean +21 to +22 %) rather than from falls: falls alone gave t -0.49 and -0.58.

## Ideas
- `100-01.g1.c1_calm-uptrend-slide-off-high` (from F3, F4, F5, F1): In a rising, calm market, the further a coin's close has fallen below its highest close of the last 20 days, measured against its usual daily move, the more the coin falls behind its normal drift over the next 10 days.
- `100-01.g1.c2_calm-uptrend-shock-slow-slide` (from F6, F2, F7): In a rising, calm market, the larger the coin's largest one-day fall of the last 5 days against its usual daily move, the more the coin falls behind its normal drift over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
