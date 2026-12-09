---
line: 7.b inconclusive
backtest: 114-03.g2.b1_young-decline-bounce-more-coins_1d
idea tested: 114-03.g2.b1_young-decline-bounce-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2272 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the slope t of the drift-removed 10-day return on the forecast is +1.81 over 861 grid cases. Its size is small and unsure: unusual move +0.33 % per case (t 0.48 over 489 days), a strength of 0.013 of the coin's usual 14.50 % move.
- **F2:** The book behind this verdict ran on the brief's coin list (BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX), not on the idea's 16 coins. Its explore half holds only 6 coins and 145 falling-regime grid cases, 112 of them (77 %) on BTC (51) and LTC (61). ETH, XRP, LINK, UNI, AAVE, SOL and NEAR, all named by the idea and in the data, were never tested.
- **F3:** In the explore half the effect is not visible at all, so the +1.81 is carried by the check-half windows. The forecast's slope t is -0.05 (145 cases), and it flips sign across coins (LTC -1.10, BCH -0.37, ZEC +1.18) and across years (2018 -1.92, 2019 +0.67, 2020 -0.24, 2021 -0.23).
- **F4:** Of the forecast's two parts, the 10-day rise points the idea's way and the decline's age barely does. The rise's slope t is +1.09 at 10 days (134 cases) and +1.22 at 20 days (121 cases); the age's slope t is +0.36. Mean 10-day returns by age bucket show no youth gradient: +0.68 % at 0–40 days, +2.96 % at 40–80, -2.91 % at 80–150, -0.94 % at 150–250 and +1.93 % beyond 250.
- **F5:** The 10-day rise acts on both extremes rather than in a graded line. The top quintile of the rise (+20.7 %) is followed by +5.13 % over 10 days, but the bottom quintile (-18.2 %) is also followed by +3.49 %, while the middle three quintiles average -0.9 % to -3.1 %. On this little data, that convex shape drowns a linear slope.

## Ideas
- `114-03.g2.b1.b1_young-decline-bounce-full-coin-set` (from F1, F2, F3): In a falling market, the larger the coin's rise over the past 10 days and the fewer days since its falling state began, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
