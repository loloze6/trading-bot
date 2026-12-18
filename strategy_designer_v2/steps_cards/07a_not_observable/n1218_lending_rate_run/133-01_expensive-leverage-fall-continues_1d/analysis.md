---
line: 7.a not observable
backtest: 133-01_expensive-leverage-fall-continues_1d
idea tested: 133-01_expensive-leverage-fall-continues
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6584 USD
---
## Findings
- **F1:** The idea's situation does occur often in this data, but the strategy never reached it: all 11,327 recorded bars sit in the regime detector's "chop" slot and none in "unknown" (the only slot with components), and the forecast is non-zero on 0 of 11,327 bars. So the 0 cases and 0 case-days came from a config that never reaches its situation, not from a rare situation.
- **F2:** The Bitfinex rate is present on every bar (11,327 of 11,327 non-null, 11,318 non-zero, about 85 % distinct values per coin). The rate at or above its 90-day mean occurs on 2,771 of 9,481 valid bars (29 %). The two conditions together occur on 1,239 bars, from 31 (GRT) to 189 (XMR) per coin. The data therefore holds the situation and was not the limit.
- **F3:** Rebuilt on the plan's own definition (non-overlapping 5-day grid per window, drift = the coin's mean 5-day return over all its windows), the explore half alone gives 256 cases on 64 independent case-days. That is over twice the plan's minimum of 30.
- **F4:** On those cases the mean unusual 5-day move (a fall counted positive) is +1.37 %, with t 1.28 by day over 64 days. Its strength is 0.069, against a case-to-case standard deviation of 10.5 %. The total move is -0.52 % (a slight rise), which does not cover the 0.33 % cost of a trade.
- **F5:** The cases spread over years and coins, but the sign is unstable. By year: 2017 had 23 cases with -1.13 %, 2019 had 69 with +3.66 %, 2020 had 57 with -1.77 %, and 2021 had 91 with +2.28 %. The long-history coins give 32 to 40 cases each (BTC +0.75 %, ETH +0.90 %, XMR +2.12 %, ZEC +1.08 %), while the short-history coins give 5 to 12 cases each.
- **F6:** The graded part is not visible yet. The half with the stronger combined rate excess and fall moves +1.06 %, against +1.67 % for the weaker half (difference -0.60 %, Welch t -0.46). A sample of about 250 cases, with a 10.5 % spread per case, cannot separate a gradient this small. More coins with long history over all four folds would give more case-days to read it.

## Ideas
- `133-01.a1_leverage-cost-continuation-more-coins` (from F1, F2, F3, F5, F6): When the 30-day dollar margin lending rate on Bitfinex stands high against its own past 90 days and the coin has fallen over the last 3 days, the coin keeps falling over the next 5 days. The higher the rate against its past and the deeper the 3-day fall, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
