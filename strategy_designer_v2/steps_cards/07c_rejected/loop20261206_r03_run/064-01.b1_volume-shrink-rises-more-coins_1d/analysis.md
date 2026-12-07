---
line: 7.c no effect
backtest: 064-01.b1_volume-shrink-rises-more-coins_1d
idea tested: 064-01.b1_volume-shrink-rises-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4011 USD
---
## Findings
- **F1:** The tested relation is absent at the plan's 5-day horizon in rising agitated markets: the Spearman correlation of volume shrinkage with the 5-day excess return is -0.053 (p 0.32, 358 grid cases on 204 days), the shrink-sign excess is -0.47 % with t -0.46, and the quintiles show no grading (most shrunk +0.31 %, Q2 -0.57 %, Q3 -1.12 %, Q4 +0.59 %, most grown +0.93 % excess over 5 days).
- **F2:** At longer horizons the market leans the other way, with grown volume followed by the larger rise. Over 10 days the most-grown quintile is +3.89 % excess (raw +6.66 %) against -1.40 % for the most shrunk (35 cases each). Over 20 days it is +6.22 % against -4.53 % (17 each). The graded growth × excess is +1.66 % at 10 days (t 0.78, 75 cases, 46 days) and +6.67 % at 20 days (t 1.57, 35 cases, 23 days), with Spearman correlation 0.083 and 0.254.
- **F3:** Rising agitated markets do not differ from rising calm ones, so the brief's own second test fails. In rising calm markets the shrink-sign excess at 5 days is -1.50 % (t -1.28, 127 cases) and the graded growth × excess is +1.93 % (t 1.09). Both point the same way as in rising agitated markets.
- **F4:** Nothing holds coin by coin or year by year at the plan's horizon. The 5-day Spearman correlation of shrinkage with excess runs from -0.21 (DOGE) to +0.27 (BCH) across coins, and from -0.22 (2016) to +0.055 (2018) across years. The 20-day lean toward grown volume is positive in 4 of 6 coins and 5 of 7 years, but rests on 1 to 16 cases per group.
- **F5:** Shrinking volume after a weak 30-day run is the weakest case. In rising agitated markets, over 10 days, shrunk volume with a 30-day return below the median is followed by -2.23 % excess (raw +0.75 %, 30 cases), against +1.38 % for grown volume (8 cases). After a strong 30-day return both are positive: shrunk +3.75 %, grown +3.17 %.
- **F6:** A shorter volume comparison does not rescue the idea. The 10-day volume growth against the 10 days before gives graded t -0.57 at 5 days (297 cases) and -1.13 at 10 days (145 cases). This is no shrinkage effect either way.
- **F7:** The tested idea's move is smaller than one trade costs. Its unusual move is +0.16 % per case over 5 days (t 0.20, 331 days, strength 0.027), and its total move of +0.28 % is 0.8 times the 0.33 % cost. The 20-day spreads in F2 are several percent per case, far above that cost.

## Ideas
- `064-01.b1.c1_rising-agitated-volume-growth-continues` (from F2, F5, F1, F7): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the larger its rise over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
