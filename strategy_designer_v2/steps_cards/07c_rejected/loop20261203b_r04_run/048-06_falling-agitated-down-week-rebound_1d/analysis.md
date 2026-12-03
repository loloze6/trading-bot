---
line: 7.c no effect
backtest: 048-06_falling-agitated-down-week-rebound_1d
idea tested: 048-06_falling-agitated-down-week-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3710 USD
---
## Findings
- **F1:** In falling agitated markets the size of a down week, in swing units, does not grade the next 3 days: on the non-overlapping 3-day grid, down-week cases have a mean excess return of +0.48% (t 0.32 with same-day cases taken together, 41 cases on 18 days; 46% end higher), the rank correlation of fall size with excess return is 0.14 (p 0.38), and step 5's top-minus-bottom difference is -0.08%.
- **F2:** The down-week rebound has no stable sign. Over 3 days it is +4.39% in 2020 (t 2.41, 12 cases) but -1.83% in 2021 (t -2.03, 27 cases), and by coin it is negative on BCH (-1.8%) and ZEC (-2.1%) but positive on LTC (+1.9%) and XRP (+2.1%).
- **F3:** What the market did instead in falling agitated markets was to continue after up weeks. Cases after a week in which the coin rose have a mean excess of +2.24% over 3 days (t 1.80, 71 cases on 31 days, 66% ending higher) and +3.89% over 5 days (t 1.78, 41 cases on 17 days), roughly 4 to 5 times the down-week excess at the same horizons (+0.48%, +1.08%).
- **F4:** Every grid bar of the regime, whatever its week, beat the coin's normal drift: the excess is +0.52% over 1 day (t 2.22, 339 cases) and +1.55% over 3 days (t 2.33, 113 cases), with ordinary t-statistics. The largest-rise quintile shows +2.86% over 3 days (t 2.13) against +1.05% (t 0.72) for the largest-fall quintile.
- **F5:** The tested gradient shows only at a longer horizon. Over 10 days the rank correlation of fall size with excess return is 0.49 (p 0.053, 16 cases on 6 days), and the largest-fall quintile has an excess of +17.0% (7 cases), against +0.85% for all down weeks at 3 days.
- **F6:** Within up weeks the rise is not graded either: the rank correlation of rise size with the 3-day excess is 0.00 (p 0.99, 71 cases), and the smaller half of the rises (+2.80%) does better than the larger half (+1.66%).

## Ideas
- `048-06.c1_down-week-rebound-over-ten-days` (from F5, F1, F2): In a falling, agitated market, after a week in which a coin fell, it rises over the next 10 days, more so the larger its 7-day fall in units of its 30-day standard deviation of daily returns.
- `048-06.c2_up-week-continuation-in-downtrends` (from F3, F4, F6): In a falling, agitated market, after a week in which a coin rose, it keeps rising over the next 5 days, more so the larger its 7-day rise in units of its 30-day standard deviation of daily returns.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
