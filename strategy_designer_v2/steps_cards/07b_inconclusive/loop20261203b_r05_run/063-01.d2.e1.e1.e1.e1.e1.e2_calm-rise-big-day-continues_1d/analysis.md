---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3593 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the slope of the 5-day excess return on the forecast is +0.00118 with t 1.84 (301 rising-calm grid cases with a positive forecast), and the top third minus the bottom third is +1.90 %. Only 5 of the 12 planned coins actually ran (BTC, ETH, XMR, XRP, ZEC), so the explore half holds just 157 rising-calm 5-day grid cases.
- **F2:** The effect is concentrated in the largest rises.
- **F3:** Much of the slope's strength comes from a few outliers.
- **F4:** The effect is mixed across coins. The slope's t by coin is 0.13 for BTC (61 cases), 1.57 for ETH (52), 1.48 for XMR (18), 2.50 for XRP (14) and 2.47 for ZEC (12). The four non-BTC coins carry it, each on few cases.
- **F5:** The effect lives in rising calm, at about 5 days.
- **F6:** The idea's size is small and unsure: an unusual move of +0.41 % per case (t 0.73 over 370 days, strength 0.014) against a trade cost of 0.29 %. More independent cases are needed to tell it from noise, not a different horizon or side.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.e2.b1_calm-rise-continues-more-coins` (from F1, F4, F5, F6): In a rising, calm market, the larger a coin's one-day rise measured in its usual daily swing of the past 20 days, the more the coin rises over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
