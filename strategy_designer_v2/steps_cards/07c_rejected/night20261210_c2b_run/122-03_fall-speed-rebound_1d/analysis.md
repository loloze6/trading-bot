---
line: 7.c no effect
backtest: 122-03_fall-speed-rebound_1d
idea tested: 122-03_fall-speed-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4222 USD
---
## Findings
- **F1:** Inside falling agitated bars, the tested speed measure (drop since the 90-day closing high, per day, in 30-day swings) does not predict the next move: its slope on the 5-day excess return has t -0.45 (68 cases, 36 days), t -0.50 at 3 days and t -0.17 at 10 days. Its terciles show no order at 5 days: mean excess +2.0 %, +2.7 % and +2.8 %, with t under 1.7 each. This matches step 5's slope t of 0.96 and its unusual move of -0.18 % (t -0.22).
- **F2:** The depth of the leg does carry the expected sign in the regime: depth is the fall from the 90-day closing high in 30-day swings, and dividing it by the leg's age to get speed loses it. Its slope on the excess return is positive at every horizon: t 1.38 at 3 days (60 days), 1.25 at 5 days (36 days) and 1.33 at 10 days (18 days). Its 5-day terciles rise in order: +1.0 %, +2.1 % and +3.8 % excess, with the deepest tercile at t 1.37.
- **F3:** The depth effect is clearly stronger while the leg is young. Young legs (closing high a mean of 27 days back, at or below the median age) give a depth slope of 0.0193 per swing on the 5-day excess, t 4.55 (35 cases, 19 days). Old legs (mean age 71 days) give 0.0090, t 2.17 (34 cases, 18 days). At 3 days the slopes are t 2.96 for young legs and 2.06 for old ones.
- **F4:** Outside falling agitated bars the same depth reading points the other way, so the rebound is specific to the regime. The depth slope there is t -2.72 at 5 days (960 cases, 348 days) and t -2.98 at 10 days (474 cases). The 10- and 20-day falls in swings also continue, with t -2.03 and -2.26 at 5 days.
- **F5:** The depth rebound in the regime is uneven across coins and years and rests on few independent days. Depth slope t at 5 days: XMR 2.01, ATOM 1.03, ETH 0.97, LTC 0.29. By year: 2019 t 2.98, 2020 t 1.37, 2021 t 1.50. Only 4 coins reach the regime in the explore half.
- **F6:** The size is too small to pay as tested: the total move per case is +0.26 % over 5 days, 0.8 times the 0.34 % cost of a trade. In the explore sample, deep young legs earn several percent over 5 days (F3), which is the size a book would need.

## Ideas
- `122-03.c1_young-deep-leg-rebound` (from F1, F2, F3, F4, F6): In a falling, agitated market, the deeper a coin has fallen below its highest close of the last 90 days, measured in units of its 30-day daily swing, the more it rises over the next 5 days, and the more so the more recent that closing high is (the younger the leg down).
- `122-03.c2_recent-high-depth-rebound` (from F2, F3, F5): In a falling, agitated market, the deeper a coin has fallen below its highest close of the last 30 days, measured in units of its 30-day daily swing, the more it rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
