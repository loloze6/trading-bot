---
line: 7.b inconclusive
backtest: 106-01.b2.g1_down-day-ten-day-range-floor_1d
idea tested: 106-01.b2.g1_down-day-ten-day-range-floor
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2371 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: slope +0.0013 with t 1.17 on 190 cases, mean excess 3-day return +0.87 %, size +0.69 % per case (t 1.19 over 270 days). The regime is thin, covering only 8 % of the coins' days, and the explore half records only 5 coins (ETH, LTC, XMR, XRP, ZEC); ALGO, GRT and ATOM are not among the coins with data.
- **F2:** On non-overlapping 3-day steps after down days in choppy agitated bars, the mean excess return falls steadily as the close rises in its 10-day range:
- **F3:** The slope is positive in every coin and year with enough cases:
- **F4:** Down days carry the effect more than up days. At 1 day, down days give slope t 1.66 and mean excess +1.06 % (t 2.46, 285 cases); up days give slope t 0.56 and mean excess −0.02 % (340 cases).
- **F5:** The longer horizons point the same way but have too few cases to add evidence. Down days in the lower half give +9.7 % mean excess at 10 days, but on only 16 cases (t 1.14).

## Ideas
- `106-01.b2.g1.b1_range-floor-all-coins` (from F1, F2, F3): In a choppy, agitated market, on a down day, the lower the close sits in the coin's 10-day high-to-low range, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
