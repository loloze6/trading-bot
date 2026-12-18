---
line: 7.b inconclusive
backtest: 133-06.b2.b1.b1_underrun-bounce-more-coins_1d
idea tested: 133-06.b2.b1.b1_underrun-bounce-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4086 USD
---
## Findings
- **F1:** The tested effect shows only in agitated markets: on the explore windows, cases in an agitated regime have an unusual next-day move of +1.06 % (t 2.80, 357 days, 580 cases), while calm-regime cases have −0.07 % (t −0.24, 389 days, 565 cases), and every calm market-fall quintile sits between −0.34 % and +0.18 % with |t| < 0.5.
- **F2:** Inside the agitated regime the move is graded by the depth of the other coins' fall: from the deepest to the mildest fall quintile, +2.94 % (t 2.43, 61 days), +1.47 % (t 1.91), +0.74 %, +0.28 %, +0.26 %. Across all cases the deepest two quintiles give +2.81 % (t 2.14) and +1.17 % (t 2.05), and the mildest three are about zero or negative (−0.03 %, −0.19 %, −0.42 %).
- **F3:** The result points the way the idea predicts but is too small and too mixed to clear the bar. Over all cases the unusual move is +0.63 % (t 1.95, 888 days, 2,126 cases; step 5: +0.24 %, t 1.68). The gain sits in the top two forecast quintiles (+1.21 % t 2.61, +2.91 % t 2.37), while the lower three are negative (−0.38 %, −0.17 %, −0.46 %). It is also spread unevenly over the windows: 6 of 18 have a negative mean.
- **F4:** The effect is a one-day effect. On non-overlapping grids the unusual move is +0.63 % at 1 day (t 1.95), +1.10 % at 2 days (t 1.51), +0.16 % at 3 days (t 0.18) and −1.18 % at 5 days (t −0.94). A longer horizon would not help.
- **F5:** Against the cost, the overall size barely pays: the total move is 1.1 times the 0.34 % cost of a trade and the unusual move 0.8 times. In the agitated regime, the explore half gives a total move of +1.49 % and an unusual move of +1.06 % per case, about 3 to 4 times the cost.
- **F6:** The gap under the group matters less than the market's fall. The furthest-behind gap quintile gives +1.27 % (t 2.10) against −0.10 % for the nearest, with weak t in between. The Spearman correlation with the next-day excess return is −0.14 for the market move and −0.07 for the gap.

## Ideas
- `133-06.b2.b1.b1.b1_agitated-underrun-one-day-bounce` (from F1, F2, F3, F4, F5, F6): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell, rises over the next day. The larger the other coins' own one-day fall and the larger that drop under the group, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
