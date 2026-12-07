---
line: 7.b inconclusive
backtest: 110-02_retested-peak-breakout-rise_1d
idea tested: 110-02_retested-peak-breakout-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3968 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: a mean unusual 20-day move of +5.13 % with t 1.30 over 160 cases on 134 days, a strength of 0.140 of a usual move, and a positive slope on the forecast (0.008). On the explore half, the mean is +5.55 % with t 1.10 over 77 cases on 67 days.
- **F2:** A few large cases carry the effect, so this data cannot pin it down. The median unusual move is -2.98 % and only 46.8 % of cases are positive. The skew is 2.12. Dropping the top 5 of 77 cases turns the mean to -1.87 %.
- **F3:** Years and coins pull in opposite directions. 2017 shows +64.8 % (t 2.94, 7 cases) and ETH +21.8 % (t 1.94, 21 cases). 2021 shows -10.0 % (t -1.92, 18 cases), BCH -12.7 % and LTC -11.7 %. Each subset has 25 cases or fewer, too few to separate the effect from the market's own swings.
- **F4:** The grading the idea names points the right way on the bars, but the tested forecast does not carry it. Measured directly, the count of approaches within 2 % of the peak ranks with the 20-day unusual move at Spearman 0.22 (p 0.08, 63 cases), and the clearance margin at 0.27 (p 0.03). Clearances with 3 or more approaches show +9.8 % (t 2.13, 18 cases) against +2.0 % (t 0.26, 27 cases) with none. The standardised forecast itself ranks at -0.03 (p 0.78), and its terciles show no order (+8.8 %, +2.2 %, +5.6 %).
- **F5:** Other horizons are no clearer. The total move is +2.8 % at 5 days (t 1.70), +4.7 % at 10 days (t 1.70) and +12.0 % at 20 days (t 2.69, before drift). At 40 days the unusual move is +11.9 % with t 1.18 over 61 cases, so moving the horizon does not settle the result.
- **F6:** 89 % of clearances close back below the old peak within 20 days. The 11 % that do not (7 cases) gain +33.8 % unusual. So the brief's third failure condition, falling back more often than extending, holds in this sample, and the average rests on the few clean breakouts.
- **F7:** The test ran on 8 coins with data in the explore half (BTC and LTC all 18 windows, ALGO and DOGE 1 to 2). Several more coins have daily data in folds A to D and are untested on this idea: XMR, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO.

## Ideas
- `110-02.b1_retested-peak-breakout-more-coins` (from F1, F2, F3, F7): In a rising, calm market, when a coin closes above its earlier peak, it rises over the next 20 days. The more times its closes had climbed back toward that peak and turned down below it while the peak stood, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
