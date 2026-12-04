---
line: 7.a not observable
backtest: 106-01.b2.d1_unusual-fall-ten-day-rebound_1d
idea tested: 106-01.b2.d1_unusual-fall-ten-day-rebound
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4671 USD
---
## Findings
- **F1:** The test could not be read because it got 70 cases on 56 days against the plan's minimum of 100 cases on 40 days. The direction of what it did see agrees with the idea: slope 0.0114, day-clustered t 2.50, mean unusual 10-day move +2.07 %. The explore half alone gives 23 grid cases with a plain slope t of 2.04 (r 0.41).
- **F2:** The situation is rare by construction. Only 11.6 % of the record's coin-days are in choppy agitated, and only about half of those are down days (307 forecast-positive bars out of 664 regime bars in the explore half). On the 10-day grid this leaves 2.1 to 8.2 cases per 1,000 coin-days, from LTC at 2.1 to ZEC at 8.2, or 23 cases over 5,724 coin-days.
- **F3:** The regime's periods are short against the 10-day horizon, so each period puts only a few cells on the grid. Median length per coin is 14.5 to 32 days, with 4 to 8 periods per coin. Which grid offset is used changes the explore-half count from 19 to 36 cases, so the count is fragile.
- **F4:** The situation is concentrated in a few years and windows. 2016 and 2018 have no regime days, and 2019 has 15 down days but no grid cases. Twenty of the 23 explore cases fall in 2020 and 2021, and w3, w5 to w9 and w12 hold no regime bars.
- **F5:** Too few coins are behind the count. In the explore half only 5 coins ran (ETH, LTC, XMR, XRP, ZEC), with 4 to 7 grid cases each. Most of the plan's listed coins (ALGO, GRT, ATOM) are not in the data available, and other listed coins ran in few windows.
- **F6:** The outcome varies widely from case to case, which is why the plan needs a large count. The 10-day return over all forecast-positive bars has mean +7.9 % and standard deviation 21.5 %. Per-coin case standard deviations range from 4.6 % (XMR) to 50 % (XRP).
- **F7:** The forecast is well spread inside the situation, so the grading can be read once there are enough cases. Over the 307 forecast-positive bars the quartiles are 2.7, 6.5 and 12.0, and the forecast reaches the +20 cap.

## Ideas
- `106-01.b2.d1.a1_unusual-fall-rebound-all-coins` (from F1, F2, F3, F5): In a choppy, agitated market, on a down day, the larger the day's fall measured against the coin's usual daily move over the past 60 days, the larger the rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
