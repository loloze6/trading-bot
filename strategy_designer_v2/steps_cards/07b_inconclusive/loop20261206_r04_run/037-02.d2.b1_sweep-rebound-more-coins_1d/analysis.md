---
line: 7.b inconclusive
backtest: 037-02.d2.b1_sweep-rebound-more-coins_1d
idea tested: 037-02.d2.b1_sweep-rebound-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 3.6545 USD
---
## Findings
- **F1:** The tested forecast's edge grows over three days rather than one. On the explore half, the forecast-weighted excess return is +1.27 % at one day (t 2.60, 225 cases, 128 days) and +2.62 % at three days (t 2.97, 224 cases, 127 days). On the non-overlapping three-day grid it is +3.39 % (t 1.89, 70 cases, 45 days).
- **F2:** The effect is graded but sits only in the upper half of the forecast, and it shows most clearly over three days. By forecast quartile, the three-day excess return is −1.72 % (t −1.93), −1.66 % (t −1.90), +2.11 % (t 2.01) and +3.61 % (t 3.09, 55 cases, 38 days). The share of next days above the coin's drift rises from 44 % to 51 %, 60 % and 68 %.
- **F3:** The top forecast quartile holds on every coin with enough cases. Its one-day excess return is +1.42 % on BTC (t 2.20), +1.82 % on LTC (t 2.03) and +1.66 % on XRP (t 2.17).
- **F4:** The range beyond the closing loss adds nothing measurable on top of the fall's size, so the product's edge comes from its deepest falls. In a regression of the next-day excess on fall and excess range, the fall's coefficient has t 1.15 and the excess range's has t 0.50. The excess-range terciles are flat (+0.85 %, +0.63 %, +0.71 %). The fall terciles give +0.46 %, +0.41 % and +1.33 % (t 1.91) over one day, and −1.11 %, −0.08 % and +2.91 % (t 2.48) over three days.
- **F5:** Step 5's one-day result is positive but short of the bar: +0.46 % forecast-weighted, t 1.48 on 1316 cases over 555 days. It already used all 19 coins and folds A to D, so no more data is available. The explore half reads stronger (t 2.60) than the full test, and one year is near zero (2019: +0.19 %, t 0.28), so the one-day effect is mixed across periods.

## Ideas
- `037-02.d2.b1.b1_sweep-rebound-over-three-days` (from F1, F2, F3, F4, F5): In a falling, agitated market, the larger a coin's one-day fall and the further that day's high-to-low range stretches beyond the size of the closing loss itself, taken together, the larger the rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
