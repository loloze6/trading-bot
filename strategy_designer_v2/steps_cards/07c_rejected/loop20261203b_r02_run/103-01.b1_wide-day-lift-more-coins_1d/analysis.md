---
line: 7.c no effect
backtest: 103-01.b1_wide-day-lift-more-coins_1d
idea tested: 103-01.b1_wide-day-lift-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3972 USD
---
## Findings
- **F1:** Most of the range effect comes from narrow days falling, not from wide days rising. On the in-regime 5-day grid, the two narrowest range quintiles were followed by excess returns of -3.68 % (t -1.78, 18 cases) and -4.56 % (t -1.94, 17 cases), while the two widest gave only +2.24 % (t 1.01) and +0.92 % (t 0.91). Overall, wide days averaged +1.65 % (t 1.58 by day, 46 cases on 32 days) and narrow days -3.94 % (t -2.08, 42 cases on 31 days).
- **F2:** The wide-day lift shows only on days that closed below their open. Over 5 days, wide down days gave +2.17 % excess (t 1.68 by day, 28 cases on 20 days, mean z +0.18), while wide up days gave +0.83 % (t 0.45, 18 cases).
- **F3:** Among down days the effect is graded by width. The Spearman correlation between the range ratio and the 5-day excess return is 0.37 (p 0.007) on down days but only 0.12 (p 0.48) on up days. The down-day range terciles step up monotonically: -4.57 % (t -1.93), -1.64 % (t -0.63), +1.79 % (t 1.36).
- **F4:** The effect lives at about 5 days and is gone at longer horizons. The range-weighted excess return of wide down days is +2.13 % at 3 days and +1.57 % at 5 days, but -2.77 % at 7 days and -5.48 % at 10 days. All wide days together gave -0.90 % at 10 days (t -0.37).
- **F5:** The wide-down-day lift has a positive mean on every coin: BCH +1.25 %, ETH +4.88 %, XMR +1.70 %, XRP +0.28 %, ZEC +4.48 %. It is uneven across years: 2019 +1.98 % (4 cases), 2020 +4.39 % (t 1.82, 12 cases), 2021 +0.02 % (12 cases). So it is small-sample evidence carried mostly by 2020.
- **F6:** The tested forecast diluted this. It bet on every wide day whatever its close, and its size per case was -0.28 % unusual move (t -0.48, 468 cases) against a 0.35 % trade cost. The narrow-day drift lower, the larger half of the spread (F1), is a short bet outside this research's long-only side.

## Ideas
- `103-01.b1.c1_wide-down-day-lifts` (from F2, F3, F4, F5): In a choppy, calm market, a day that closes below its open is followed by a rise over the next 5 days, the larger the wider that day's high-to-low range against the coin's average daily range of the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
