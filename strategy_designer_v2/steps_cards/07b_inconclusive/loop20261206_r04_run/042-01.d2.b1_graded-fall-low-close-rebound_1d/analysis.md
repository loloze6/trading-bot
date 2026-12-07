---
line: 7.b inconclusive
backtest: 042-01.d2.b1_graded-fall-low-close-rebound_1d
idea tested: 042-01.d2.b1_graded-fall-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4200 USD
---
## Findings
- **F1:** Over the plan's one-day horizon the scaled fall does not grade the rebound: on the explore half's 149 case bars (82 days), the next-day excess return is +0.81 %, +1.04 %, +1.58 % and +1.21 % from the shallowest to the deepest fall quartile, and the clustered slope is 0.0059 with t 0.54, in line with step 5's slope t of 1.03.
- **F2:** Two to three days after the signal the same situation is clearly graded. On a non-overlapping grid the fall-on-return slope is 0.031 (t 2.11, 68 cases, 38 days) at 2 days and 0.043 (t 2.59, 45 cases, 28 days) at 3 days. By fall quartile, the 2-day excess rises steadily: −0.38 %, +0.50 %, +1.59 %, +2.53 %. The 3-day excess does the same: −0.98 %, −0.54 %, +2.39 %, +3.22 %.
- **F3:** The longer-horizon grading belongs to the falling agitated regime. The same down-day, low-close situation outside it has a 3-day slope of 0.010 (t 1.22, 730 cases), against 0.043 inside. Its 5-day excess after the signal is −1.47 % (t −2.13, 492 cases).
- **F4:** The one-day effect is mixed across periods. Its yearly slopes are −0.0066 (t −0.75) in 2019, −0.0022 (t −0.13) in 2020 and +0.018 (t 1.07) in 2021. Across coins the slopes are small and positive: BTC t 0.62, LTC t 0.53, XRP t 0.44.
- **F5:** Where the close sits in the range also carries information only beyond one day. On the case bars, the slope of the next-day return on the close's lowness has t 0.04 (173 cases), while at 3 days it is 0.196 with t 2.56 (50 cases).
- **F6:** The one-day move is barely above the cost of a trade. The total move is +0.43 % per case and the unusual move +0.33 %, against a 0.29 % round trip. In the deepest fall quartile, the 3-day excess of +3.22 % is about 11 times that cost.

## Ideas
- `042-01.d2.b1.b1_graded-fall-three-day-rebound` (from F1, F2, F3, F5, F6): In a falling, agitated market, on a day the coin closes lower than the day before with its close in the lower part of that day's high-low range, the larger that day's fall, counted in the coin's usual daily moves, the larger its rise over the next three days.
- `042-01.d2.b1.b2_graded-fall-rebound-more-coins` (from F4): In a falling, agitated market, on a day the coin closes lower than the day before with its close in the lower part of that day's high-low range, the larger that day's fall, counted in the coin's usual daily moves, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
