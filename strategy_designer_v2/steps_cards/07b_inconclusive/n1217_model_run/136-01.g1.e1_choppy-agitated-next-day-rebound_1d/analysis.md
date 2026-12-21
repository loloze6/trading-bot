---
line: 7.b inconclusive
backtest: 136-01.g1.e1_choppy-agitated-next-day-rebound_1d
idea tested: 136-01.g1.e1_choppy-agitated-next-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2357 USD
---
## Findings
- **F1:** The step 5 result is on the side the idea predicts but short of the bar, with main-measure t 1.61 on 936 cases over 625 days and upper-minus-lower half +0.67 %; my own recomputation on the explore half gives the same picture, with choppy agitated falls followed by +0.96 % excess next-day return (t by day 1.76, 271 non-overlapping cases) and a z-weighted t of 1.98 on 211 days.
- **F2:** The rebound sits in the largest falls, so the effect is graded but noisy below the top. In choppy agitated, the top quartile of falls scaled by the usual swing (mean z 1.56) gives +2.51 % next day (t 1.85, 68 cases), while the second quartile gives −0.30 %. In all choppy bars the top quartile gives +1.88 % (t 2.62, 189 cases) next day and +2.82 % (t 2.29, 88 cases) over two days.
- **F3:** The effect is not confined to choppy agitated, which undercuts the brief's reason. Falling agitated falls give a similar +0.91 % next day (t 1.87, 213 cases). Choppy calm gives only +0.19 % (t 0.61, 342 cases), and falling calm turns negative over longer horizons (−2.15 % over 5 days, t −2.16).
- **F4:** Within choppy agitated the sign is positive in every year at one day (2017 +0.87 %, 2018 +2.35 %, 2019 +1.21 %, 2020 +0.45 %, 2021 +1.03 %), but it varies by coin. BTC is +1.60 % (45 cases), ZEC +1.34 % (73) and LTC +0.86 % (93), against XRP −0.78 % (31) and ATOM −0.11 % (10), so a few coins drown a consistent effect.
- **F5:** The test used only 7 % of the coins' days, and only 8 of the brief's 12 coins ran (ATOM, LDO and GRT are not among the coins with data). Eleven more coins with daily data in the folds were left out: ETH, XMR, LINK, UNI, AVAX, SOL, INJ, NEAR in full, SUI, TAO and ONDO. More cases on the same idea are therefore available.
- **F6:** The idea's size is small against cost: an unusual move of +0.19 % per case (t 0.67, 437 days, strength 0.042) and a total of +0.34 %, against a 0.28 % trade cost. The idea can be judged real or not on more data, but as written it will barely pay even if confirmed.

## Ideas
- `136-01.g1.e1.b1_choppy-agitated-rebound-more-coins` (from F1, F4, F5): In a choppy, agitated market, the larger a coin's one-day fall in percent, the larger its rise over the next day, wherever the day closed in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
