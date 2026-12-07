---
line: 7.c no effect
backtest: 110-01.e1.e2_wide-range-day-rebound_1d
idea tested: 110-01.e1.e2_wide-range-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4098 USD
---
## Findings
- **F1:** Inside falling agitated, the wider day was not followed by a larger rise at any horizon: on non-overlapping grids the slope of excess return on the day's range in units of the 20-day swing had t +0.18 at 1 day (471 cases, 249 days), +1.15 at 3 days (158, 83 days), +0.40 at 5 days (94, 49 days) and +1.55 at 10 days (45, 25 days). This agrees with step 5's t of +0.75 over 89 days and its unusual move of +0.08 % (t 0.07).
- **F2:** The brief's own situation, the lower shadow in swing units, does not grade the rise either: slope t -0.28 at 1 day, +0.39 at 3 days, -0.50 at 5 days and +0.96 at 10 days. At 5 days its quintiles run +2.47 %, +2.10 %, +2.96 %, +0.90 %, +1.61 %, so the longest shadows did worst, not best.
- **F3:** Where the shadow shows any slope, it points the other way: at 5 days the slope is -0.104 with t -2.32 in BTC (30 cases) and t -1.04 in LTC (29 cases), against +0.70 in XRP (22 cases); by year it is t -0.24 in 2020 and +0.18 in 2021.
- **F4:** What the market did instead was rise in the regime whatever the day's shape. The mean excess over each coin's normal drift on falling agitated grid bars was +0.25 % at 1 day (522 cases), +0.78 % at 3 days (174), +1.59 % at 5 days (103) and +2.67 % at 10 days (52). Elsewhere it was -0.02 %, -0.06 %, -0.11 % and -0.20 %. This flat regime-wide rise is what the book earned: Sharpe 0.61 against holding's 0.55, with no timing.
- **F5:** The only graded tilt in the theme's situation is short and runs opposite to the brief's absorption story. Over the next day, the lower a day closed in its range, the larger the rise (close-location slope -0.015, t -1.59, 522 cases, 249 days). The more the day fell in units of its 20-day swing, the larger the rise (slope -0.005, t -1.74). Both fade by 3 days, with t -0.83 and -0.77.

## Ideas
- `110-01.e1.e2.c1_close-at-low-next-day-rebound` (from F5, F2, F3): In a falling, agitated market, the larger a day's fall measured against the coin's usual daily swing over the past 20 days, and the nearer its close to the day's low, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
