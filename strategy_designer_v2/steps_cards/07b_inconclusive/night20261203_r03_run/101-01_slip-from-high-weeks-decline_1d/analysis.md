---
line: 7.b inconclusive
backtest: 101-01_slip-from-high-weeks-decline_1d
idea tested: 101-01_slip-from-high-weeks-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4038 USD
---
## Findings
- **F1:** Measured as the idea says, as the raw slip below the 20-day high in 30-day usual daily moves, the effect is on the predicted side and clear in rising calm. On the 20-day grid the slope of the drift-adjusted return on the slip's depth is -0.060 per usual move (day-clustered t -2.87, 33 cases on 20 days, correlation -0.42). The plan's standardised forecast, which rescales the depth against its own past 60 values, gives -0.007 with t -1.07 on the same cases, although the two correlate at 0.87.
- **F2:** The effect shows more clearly over 10 days. On the 10-day grid in rising calm, the depth slope is -0.026 per usual move (clustered t -3.46, 72 cases, 42 days), against t -2.08 for the plan's forecast. The 5-day slope (t -1.64, 146 cases) and the 30-day slope (t -4.19, 23 cases) point the same way.
- **F3:** The effect is graded and carried by the deep slips, while shallow slips are followed by the market's rise. Over 10 days, slips deeper than 3 usual moves give -7.4 % drift-adjusted (t -2.75, 12 cases on 10 days, 83 % negative). Slips of 2 to 3 give -1.4 % (13 cases). Slips up to 2 give +3.4 % (t +2.14, 47 cases). Over 20 days the same groups give -19.0 % (t -2.66, 7 cases), +5.3 % and +7.1 %.
- **F4:** The plan's forecast buckets mix depths, which is why the test's slope was weak. Cases with |forecast| 10 to 15 have a mean depth of only 1.8 usual moves and return +13.3 % drift-adjusted over 20 days. Cases with |forecast| above 15 have a mean depth of 3.9 and return -6.2 %.
- **F5:** The market's own rise drowns a book that is short on every slip. Rising calm grid cases return +5.8 % on average over 20 days before drift. The book shorts on 98 % of its regime days, makes 193 trades and has a Sharpe of -1.28. Most of its losses come from BTC (69 trades, -19.6 % each) and ETH (72 trades, -17.2 % each).
- **F6:** The test saw few rising calm cases on few coins. Only 5 of the 12 brief coins appear in the record (BTC, ETH, XMR, ZEC, ADA), with 33 rising calm cases at 20 days and 72 at 10 days. Step 5's slope (-0.011, t -1.33, 124 cases) is negative, on the idea's side but short of -2. The data holds 19 coins over folds A to D, including LTC, XRP, LINK, SOL, AVAX, NEAR, UNI, SUI, TAO and ONDO, which this test did not run.

## Ideas
- `101-01.b1_slip-from-high-more-coins` (from F1, F6): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 20 days.
- `101-01.b2_deep-slip-ten-day-decline` (from F2, F3, F4): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
