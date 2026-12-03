---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4893 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. On all windows, the slope of the excess 5-day return on the forecast is +0.00147 with a day-clustered t of 1.33 (337 cases, 192 days). The top third of the forecast has a mean excess of +1.79 % (113 cases). The idea's size is small and unsure: its unusual move is +0.21 % per case (t 0.32, 262 days), 0.002 of a usual 10.58 % move.
- **F2:** On the explore half (w1 to w18), the same measure is clearly positive and graded. The 5-day slope is +0.0053 with t 2.92 (121 cases, 78 days). The forecast's terciles go from a mean excess of -1.69 % (low) to +0.98 % (mid) to +6.06 % (top). So the weaker t on all windows comes from the check half diluting it, not from an effect of the wrong sign.
- **F3:** The effect is not tied to the plan's horizon. The slope is positive at 1, 3, 5 and 10 days, with t of 2.20, 2.28, 2.92 and 2.28 (592, 199, 121 and 61 cases). At 20 days t is only 0.76, but on just 29 cases. The 10-day terciles run from -3.94 % to +3.24 % to +8.95 %.
- **F4:** Few cases carry the evidence, and they sit on few coins and years. At 5 days, BTC has 52 cases (t 0.82), ETH 38 (t 2.67), XMR 14 (t 1.90), and XRP and ZEC only 9 and 8. By year, 2020 holds 65 cases (t 2.13), 2019 has 18 (t 2.44) and 2016 has 17 (t 0.18). So rising calm (13 % of the coins' days) gives this test too few independent cases to separate a graded effect from noise.
- **F5:** Coins with data in rising calm periods were left out of the test. Four of the twelve coins it named (DOT, GRT, ATOM, ALGO) are not in the data. Available coins it never used (LTC, ADA, LINK, SOL, AVAX, UNI, INJ, NEAR, SUI, TAO, ONDO) would add cases to the same folds.

## Ideas
- `063-01.d2.e1.e1.e1.e2.b1_calm-two-week-rise-more-coins` (from F1, F2, F3, F4, F5): In a rising, calm market, the larger a coin's rise over the last 10 days measured in its usual 10-day swings, the larger its rise over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
