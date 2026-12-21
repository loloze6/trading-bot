---
line: 7.g patterns
backtest: 134-01.d1_rising-market-shock-next-day-premium_1d
idea tested: 134-01.d1_rising-market-shock-next-day-premium
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4382 USD
---
## Findings
- **F1:** The next-day premium grows with the shock's size only on one side per trend, which is why the tested two-sided forecast had no slope (t 0.44): in rising markets the excess next-day return rises with the size of up shocks (slope +187 bps per unit of z, t 3.72, 582 cases) but not with down shocks (t 0.68, 415 cases); in choppy markets it rises with the size of down shocks (+273 bps per unit of |z|, t 4.20, 246 cases) but not with up shocks (−75 bps, t −1.38, 303 cases); in falling markets it does neither (up t −0.27, down t −0.82).
- **F2:** In rising markets the premium sits in the largest up days: days with z above 2 are followed by +2.12 % excess next day (t 2.15, 132 days), against +0.12 % after z between 1 and 2 (t 0.35, 315 days); the up-shock slope is positive in 5 of 6 years (2018 is −11 bps, t −0.12), but the mean is positive in only 8 of 15 rising windows.
- **F3:** In choppy markets, down shocks are followed by a rebound and up shocks are not: z between −2 and −1 gives +1.22 % excess next day (t 2.01, 133 days), z below −2 gives +2.83 % (t 1.31, 32 days), and choppy agitated down shocks give +2.75 % (t 2.23, 59 days); choppy up shocks give between −0.26 % and +0.29 % (every t under 0.7).
- **F4:** Falling markets carry no premium after a shock of either sign, which dilutes the brief's pooled effect: shocks with |z| ≥ 1 in falling calm give −0.35 % (t −0.97, 205 days), and falling calm up shocks give −0.93 % (t −2.18, 108 days); this lone short-side cell does not stand out among the roughly 60 cells examined and sits in a falling calm short cell that already holds 8 books.
- **F5:** The book's held days earned more after down shocks (+1.49 % excess next day, t 1.31, 215 days) than after up shocks (+0.66 %, t 1.66, 381 days), yet its Sharpe stayed 0.31 below holding; the effect is far above the cost of a trade per case (0.88 % total move against 0.28 %), so the problem is dilution, not size.
- **F6:** Weekday (every t under 1.5 in all regimes and in rising), a three-day horizon (no shock bin with t above 1.9) and a two-day horizon (every bin t under 1.1) show no pattern beyond F1 to F3.

## Ideas
- `134-01.d1.g1_rising-market-up-shock-continuation` (from F1, F2): In a rising market, the larger the last day's rise measured against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.
- `134-01.d1.g2_choppy-market-down-shock-rebound` (from F1, F3, F5): In a choppy market, the larger the last day's fall measured against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
