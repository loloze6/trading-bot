---
line: 7.g patterns
backtest: 133-06.b2.b1.b1_underrun-bounce-more-coins_1d
idea tested: 133-06.b2.b1.b1_underrun-bounce-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4379 USD
---
## Findings
- **F1:** The next-day rebound comes almost entirely from the deepest market-wide falls. In the bottom decile of the other coins' one-day average move, the coin's next-day return beat its mean by +193 bps (t 2.49, 878 cases on 225 days). The next decile gave only +39 bps (t 0.96), and deciles 2 to 9 ranged from -86 to +6 bps with no sign of a rebound.
- **F2:** The same shape holds when the market's fall is scaled by its own 20-day swing. The bottom decile gave +158 bps (t 2.00, 196 days) and every other decile lay between -93 and +24 bps. Among all market-down days, the Spearman correlation between the depth of the fall and the next-day excess return is 0.11.
- **F3:** On the bottom 20 % of market days, the coin's lag behind the others is graded only at its extreme. The most-lagging tercile rebounded +236 bps (t 2.53, 278 days), against +30 bps (t 0.83) for the middle tercile and +83 bps (t 1.94) for the least-lagging. Across all days the gap alone is not graded: its lowest quintile gave +38 bps (t 1.54) and its fourth quintile gave -50 bps (t -2.65).
- **F4:** Over the whole sample, the tested situation's move per case (+0.38 % total) barely covers the 0.34 % cost of a trade. The deepest-fall decile's +193 bps excess is about 5.7 times that cost, so the move is only large enough on extreme days.
- **F5:** The rebound lasts one day only. On the bottom 20 % of market days, the two-day excess return on a 2-day grid was +99 bps (t 0.99, 226 days), against +117 to +193 bps for the next day alone.
- **F6:** The bottom-20 % rebound held in all three groups of the explore windows: w1–w6 gave +241 bps (t 2.32), w7–w12 gave +41 bps (t 0.94) and w13–w18 gave +139 bps (t 1.99). By agitation, calm days gave +27 bps (t 0.66), agitated days +118 bps (t 2.07) and unsettled days +166 bps (t 2.44). That agitation split is not sharp enough to name a regime, given the many angles looked at (weekday, trend, dispersion, 2-day and 5-day leads, large up days all gave nothing beyond chance).

## Ideas
- `133-06.b2.b1.b1.g1_deep-market-sell-off-rebound` (from F1, F2, F4, F5, F6): A coin rises over the next day after a day on which the coins of its market fell together, and the rise grows steeply with the depth of that market-wide one-day fall measured against the market's own swing of the past 20 days.
- `133-06.b2.b1.b1.g2_deepest-laggard-sharp-sell-off` (from F1, F3, F4, F5): On a day when the coins of its market fell sharply together, a coin whose one-day return fell furthest below their average rises over the next day. The larger the market's fall and the coin's shortfall under it, the larger the rise, with the shortfall adding most when the market's fall is deepest.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
