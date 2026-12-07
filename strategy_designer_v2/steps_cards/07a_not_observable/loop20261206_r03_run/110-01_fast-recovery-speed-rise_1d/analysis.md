---
line: 7.a not observable
backtest: 110-01_fast-recovery-speed-rise_1d
idea tested: 110-01_fast-recovery-speed-rise
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5077 USD
---
## Findings
- **F1:** The test found 28 cases on 27 distinct days, short of the plan's minimum of 30 distinct case days. The explore half (w1 to w18) holds only 15 cases, each on its own day, so the idea was not seen often enough to be judged either way.
- **F2:** Cases come at a steady rate of about 9 per 1,000 rising-agitated coin-days: BTC 9.3 (7 of 753), ETH 8.6 (4 of 466), ATOM 9.0 (2 of 222), BCH 7.2 (1 of 139), ZEC 5.6 (1 of 178), DOGE 0 of 76. The number of cases therefore grows with rising-agitated coin-days, that is with coins times years, and not with the setting.
- **F3:** The data held little of the regime: only 6 of the brief's 12 coins ran in the explore half, and DOGE had only 2 windows (245 bars) and ATOM only 4 (487 bars). Rising agitated was 1,834 of 7,186 bars (25.5 %), packed into 2017 (526 bars, 8 cases) and 2021 (765 bars, 5 cases), with 60 bars and 100 bars and no case in 2018 and 2019, and none at all in w8 to w10.
- **F4:** The situation itself is rare inside the regime: 34 sharp falls fell in rising-agitated bars out of 172 sharp falls in all, and only 64 bars held a regained fall in the regime.
- **F5:** The forecast is saturated: all 54 bars with a positive forecast read exactly 20 (std 0). The supporting check, the slope of the move on the forecast, therefore had no spread to read and returned None, whatever the number of cases.
- **F6:** The outcome varies widely from case to case. In the explore half the unusual 5-day move is +2.9 % on average with a standard deviation of 14.6 %, positive in 53 % of cases (strength 0.25, day t 0.76). At that mean and spread, about 103 cases would be needed for t 2. On the full record (+1.82 %, t 0.78 on 27 days), roughly 175 case days would be needed.
- **F7:** Cost is not the obstacle. The total move per case is +2.66 %, 8.2 times the 0.33 % cost of a trade, and the unusual move is 5.6 times that cost. What is missing is cases, not size.

## Ideas
- `110-01.a1_fast-recovery-all-coins` (from F1, F2, F3, F4, F6): In a rising, agitated market, when a coin's close regains its level from before a sharp fall of the last few days, it rises over the next 5 days, and the rise is larger the fewer days the recovery took.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
