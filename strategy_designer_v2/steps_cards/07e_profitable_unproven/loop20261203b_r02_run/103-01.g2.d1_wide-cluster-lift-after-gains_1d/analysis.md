---
line: 7.e profitable but not proven
backtest: 103-01.g2.d1_wide-cluster-lift-after-gains_1d
idea tested: 103-01.g2.d1_wide-cluster-lift-after-gains
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4306 USD
---
## Findings
- **F1:** The book's gain is mostly the market's own rise, not the idea's timing: on its 372 regime days the book earns 5.1 bps a day (t 0.55), and the market's own rise accounts for 5.4 bps of that, which leaves the timing part at about zero or below.
- **F2:** The profit sits on one coin and one year. XRP contributes +56.0 % of summed daily book returns, against +7.2 % for ZEC, +1.6 % for ETH, -9.1 % for XMR and -13.5 % for BCH. 2020 contributes +85.9 %, against -1.6 % for 2018, -28.4 % for 2019 and -13.8 % for 2021. Without XRP the book's Sharpe on regime days is -0.34 (324 days); without 2020 it is -1.78 (245 days).
- **F3:** A few trades carry the book: the top 5 of 117 trades sum to +201 % of the +272 % total net, the top 10 to +296 %. Only 54 % of trades win, and the median trade is +0.51 %.
- **F4:** The tested 3-day horizon is not where the widening predicts best. On all choppy calm grid bars, the 3-day/20-day range ratio has these slope t values:
- **F5:** The 20-day-gain condition the plan added does not carry the effect. At 1 day the slope t is 2.02 with a positive 20-day return (248 cases) and 1.35 without (195). Ranking the 20-day return alone shows no grading: across its quintiles the 3-day excess goes -2.96 %, +1.54 %, -3.14 %, +1.78 %, +0.32 %.
- **F6:** The widening works through days that closed down, as the brief said. For the 3-day/20-day range ratio:
- **F7:** Narrow days are followed by lower prices, as the brief said. In the narrowest tercile of the day's range against its 20-day mean, the next move in excess of the coin's drift is:

## Ideas
- `103-01.g2.d1.e1_calm-chop-widening-two-day-lift` (from F4, F5, F7, F1): In a choppy, calm market, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next 2 days.
- `103-01.g2.d1.e2_widened-down-day-lift` (from F6, F4, F2): In a choppy, calm market, after a day that closed below its open, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
