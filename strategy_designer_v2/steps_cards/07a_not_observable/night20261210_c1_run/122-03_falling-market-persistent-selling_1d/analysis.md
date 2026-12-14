---
line: 7.a not observable
backtest: 122-03_falling-market-persistent-selling_1d
idea tested: 122-03_falling-market-persistent-selling
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4923 USD
---
## Findings
- **F1:** The idea's situation was never traded because of the forecast pipeline, not because it was rare. On all 4,079 falling-regime bars the strategy was active: every one was routed to the `unknown` slot, which carries the component, and 0 went to `chop`. Yet `post_pipeline_value` was exactly 0 on every one of those bars (mean 0, standard deviation 0), and the forecast was nonzero on 0 bars of any regime.
- **F2:** The component's recorded value cannot produce a short. On the 4,079 falling bars `last_history_value` never goes below 0 (minimum 0, median 0, 75th percentile 0.50, maximum 0.85, mean 0.21). The plan's "share of up closes minus 0.5", negative when down days dominate, is not what the engine computed. After the clip at 0 from above, the pipeline leaves nothing.
- **F3:** The data holds the situation often enough to observe it. I recomputed the 20-day share of up closes from the prices on the non-overlapping 10-day grid of falling-regime bars in the explore half and found 332 cases. In 55.1 % of them (about 183) down closes outnumbered up closes. That alone is well above the plan's minimum of 30 days with a nonzero forecast; step 5 also counted 252 distinct in-regime grid days against the 60 required.
- **F4:** The falling regime is common in these windows, not scarce. It covers 42 % of the coins' days in 230 separate periods. Per coin, falling bars run from 28 (TRX) and 92 (DOGE) up to 718 (LTC), 652 (BCH), 648 (XRP), 629 (ZEC) and 532 (BTC).
- **F5:** A first rough read shows no sign of the effect yet. On the 332 recomputed falling grid cases, the correlation between the up-close share (minus one half) and the 10-day forward return is -0.02. That is near zero, and its sign leans toward a larger down-day share being followed by a slightly higher return, not a further fall. So the test still needs to be run properly.

## Ideas
- `122-03.a1_persistent-selling-forecast-rebuilt` (from F1, F2, F3, F4): In a falling market, the larger the share of down days in a coin's past 20 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
