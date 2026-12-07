---
line: 7.e profitable but not proven
backtest: 110-01.e1_aged-falling-agitated-rebound_1d
idea tested: 110-01.e1_aged-falling-agitated-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4142 USD
---
## Findings
- **F1:** The book does not earn from the market's own rise or from one coin. In the explore half its 406 regime coin-days gave a mean of 42.0 bps a day (t 3.23). Only 12.6 bps of that is the coins' normal drift, so 29.4 bps is timing. All four coins added to it (BTC +0.76, LTC +0.55, ZEC +0.23, XRP +0.15, summed position × next-day return), and so did every one of the six windows with regime days.
- **F2:** The timing follows how long the falling agitated stretch has lasted. Counted in raw days inside the window, the next-day return above the coin's drift was -43.8 bps in days 1 to 10 (105 coin-days), -6.9 bps in days 11 to 20 (99), +63.4 bps in days 21 to 40 (153) and +190.8 bps in days 41 to 80 (51). Raw age predicts the excess return on non-overlapping grids: slope t 3.22 at 1 day (406 cases), 2.65 at 3 days (135), 2.64 at 5 days (79) and 2.42 at 10 days (39).
- **F3:** The test missed this because of its forecast transform, not because the effect is absent. On the same 5-day grid the book's forecast (the raw age standardised over 500 values, then capped) has a slope t of only 0.74 (79 cases), against 2.64 for the raw day count. Step 5's slope on that forecast was t 0.13 (328 cases).
- **F4:** The gain leans on a few days and on one window, though it survives without them. The top 20 coin-days carry 1.47 of the 1.70 summed contribution. Window w17 alone gives 0.91 of it. Without w17 the book still makes 35.7 bps a day against 11.5 bps of drift (t 2.01, 222 coin-days).
- **F5:** The brief's lower shadow does not grade the rebound in these bars. The shadow measured against the 20-day swing has a slope t of -0.55 at 5 days (76 cases) and 0.06 at 1 day (385). Its 5-day quintiles run 3.11 %, 1.81 %, 0.35 %, 2.97 % and 2.49 %, with no order, and close location within the range has t 1.26 at 5 days.
- **F6:** In this regime the day's full range does grade the rise. The day's high-to-low range over the coin's 20-day swing has a slope t of 2.47 at 3 days (127 cases) and 3.20 at 10 days (37 cases), but only 1.09 at 5 days and 0.94 at 1 day.

## Ideas
- `110-01.e1.e1_raw-stretch-age-rebound` (from F1, F2, F3, F4): In a falling, agitated market, the more days in a row the coin has stayed falling and agitated, the larger its rise over the next 5 days. Each further day of the stretch, counted in plain days, adds to the rise, so the first ten days are the weakest and stretches past a month the strongest.
- `110-01.e1.e2_wide-range-day-rebound` (from F6, F5): In a falling, agitated market, the wider a day's high-to-low range relative to the coin's usual daily swing over the past 20 days, the larger the coin's rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
