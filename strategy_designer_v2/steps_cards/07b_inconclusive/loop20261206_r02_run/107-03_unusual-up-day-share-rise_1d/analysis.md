---
line: 7.b inconclusive
backtest: 107-03_unusual-up-day-share-rise_1d
idea tested: 107-03_unusual-up-day-share-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3778 USD
---
## Findings
- **F1:** On the explore half, the rising calm grid at a 10-day step gave a forecast slope on the 10-day unusual return of 0.0038 with t 1.69 on 139 cases (t 1.74 at 5 days on 141 cases, t 1.45 at 20 days on 127). The effect is on the idea's side at every horizon, but the plan's 10-day horizon is no weaker than the others, so the horizon does not explain the unclear result.
- **F2:** The effect is spread thinly rather than living in one part of the data. Per-coin slopes are all positive: BTC t 0.28 on 44 cases, ETH t 1.26 on 42, LTC t 0.46 on 15, XRP t 1.43 on 13. Per-year slopes are also all positive: 2016 t 0.80 on 28, 2019 t 0.53 on 25, 2020 t 0.21 on 43, 2021 t 1.47 on 31. No coin or year reaches t 2 alone, and most coins have fewer than 15 cases in rising calm.
- **F3:** The sample is the limit. The backtest ran only 8 coins, and only 4 of them have more than 13 rising calm grid cases. Rising calm is 11 % of the coins' days. The verdict counts 299 rising calm cases over all windows, and the idea's size has t 0.17 over 176 days. With an unusual move of +0.28 % per case against a usual 10-day move of 16.91 %, this data cannot tell the size from 0.
- **F4:** The forecast is mixed up with the size of the past rise. Its correlation with the 20-day past return is 0.64. With that return as a second regressor, the forecast's 10-day coefficient keeps its sign but weakens to t 1.28 on 114 cases, and the past return alone has t 2.38. At 5 days the forecast falls to t 0.72.
- **F5:** The gain comes mostly from forecast 0 against forecast above 0, not from grading within the positive forecasts. Cases with forecast 0 have a 10-day unusual return of −4.0 % on 40 cases, 42.5 % of them up. The low, mid and high forecast thirds give +5.4 %, −0.1 % and +3.1 % on 33 cases each.
- **F6:** The raw 20-minus-90-day up-close share, recomputed inside each window, has a 10-day slope t of 3.12 on 231 grid cases over all regimes. Inside rising calm it covers only 36 cases, because a 90-day share eats most of a window. So the steadiness signal is visible where cases are many and goes unmeasured where they are few.

## Ideas
- `107-03.b1_up-day-share-more-coins` (from F1, F2, F3, F6): In a rising, calm market, the further a coin's share of up closes over its last 20 days rises above its own share over the past 90 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
