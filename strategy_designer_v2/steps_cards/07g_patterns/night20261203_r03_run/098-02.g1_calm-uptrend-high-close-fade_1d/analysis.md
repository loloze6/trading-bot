---
line: 7.g patterns
backtest: 098-02.g1_calm-uptrend-high-close-fade_1d
idea tested: 098-02.g1_calm-uptrend-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3982 USD
---
## Findings
- **F1:** In rising calm bars of the explore half, the raw close location in the day's own range predicts the 2-day excess return: slope t -3.41 over 426 non-overlapping cases. The quintiles step down with no break, from +1.43 % (t 1.85, 86 cases) for closes nearest the low to -1.19 % (t -2.45, 85 cases) for closes nearest the high.
- **F2:** The effect peaks at the idea's two-day horizon and is gone within a week. The slope t is -1.37 at 1 day (860 cases), -3.41 at 2 days (426), -2.11 at 3 days (278) and +0.48 at 5 days (181).
- **F3:** The 2-day slope points the same way on every coin and every year with cases, though not all reach significance. By coin, BTC is -2.13 (166 cases), ZEC -3.32 (28), ETH -1.37 (149), ADA -0.25 (34) and XMR -0.21 (49). By year, 2016 is -1.39, 2019 -0.57, 2020 -2.62 and 2021 -2.27.
- **F4:** The tested forecast compares today's close location with its own last 60 values, and over all windows that version found nothing. It gave slope t -0.94 (1457 cases) and an unusual move of +0.02 % (t 0.08), with a total move of -0.26 %, under the 0.30 % cost. The raw top-quintile give-back of -1.19 % in F1 is about four times that cost.
- **F5:** Among the top-third high closes, the give-back is on narrow days. A day whose range is under its 20-day usual range gave -1.11 % (t -2.12, 71 cases), and a wide day gave -0.25 % (t -0.44, 71). Across all rising calm cases, a wider range relative to usual is followed by a higher 2-day return (slope t +2.29).
- **F6:** Relative volume points the same way as range but only marginally, given about 30 angles examined. Volume against its 20-day mean has a 2-day slope t of +2.36, and +2.30 next to close location (-2.65). The lowest volume quintile gives -0.69 % and the highest +1.79 %. The close location divided by relative volume reaches t -3.53, against -3.41 for location alone.
- **F7:** The rising calm regime itself drifts up, with a mean 2-day excess return of +0.21 % over 467 cases. Weekday shows no pattern: means run from -1.7 % to +1.4 % with about 65 cases each.

## Ideas
- `098-02.g1.g1_narrow-day-high-close-fade` (from F1, F2, F3, F5, F7): In a rising, calm market, a day that closes near the top of a narrow high-low range is followed by a fall over the next two days. The fall is larger the nearer the close sits to the day's high and the narrower that day's range is against the coin's usual daily range over the past 20 days.
- `098-02.g1.g2_thin-volume-high-close-fade` (from F1, F2, F6): In a rising, calm market, a day that closes near its high on light trading is followed by a fall over the next two days. The fall is larger the nearer the close sits to the day's high and the lower that day's volume is against its average over the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
