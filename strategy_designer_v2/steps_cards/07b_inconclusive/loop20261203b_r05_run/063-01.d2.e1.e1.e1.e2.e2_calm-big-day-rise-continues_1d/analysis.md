---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2266 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the slope of the excess 10-day return on the forecast is +0.0032 with a day-clustered t of 1.84, and the mean unusual move is +0.49 % with t 0.47 (326 cases on 220 days, about 0.007 of the coin's usual 14.09 % ten-day move).
- **F2:** The gradient holds at other horizons in the explore half, so this is a real but weak relation rather than a horizon mismatch: the slope t is 2.73 over 5 days (166 cases on 116 days), 2.54 over 10 days (91 cases, 65 days) and 2.14 over 20 days (49 cases, 33 days), while the mean excess move stays unsure at every horizon (t 1.19, 0.35 and -0.06).
- **F3:** The effect sits at the extremes of the day's size: over 10 days the largest quarter of rises (scaled rise above 1.21) shows +8.1 % excess (t 1.45, 19 days), against -4.5 % (t -2.78, 20 days) for the smallest quarter. Over 5 days the largest quarter shows +5.7 % (t 1.99, 31 days). The middle quarters are near 0 (+0.06 % and -0.9 % over 10 days).
- **F4:** The effect is mixed across coins, which drowns it in a small sample: XRP has a slope t of 3.69 (11 cases) and ZEC a mean excess of +12.9 % (t 1.95, 8 cases), but BTC shows -0.1 % (34 cases), ETH -3.4 % (t -1.10, 28 cases) and XMR a slope t of -1.29 (10 cases).
- **F5:** The effect is mixed across periods too: the 10-day slope t is 2.09 in 2020 (49 cases) and 2.04 in 2021 (23 cases), but -1.03 in 2016, and 2019 shows a mean excess of -7.0 % (t -2.10, 9 cases).
- **F6:** The test is short of cases rather than of effect. Only 5 of the 12 listed coins ran (BTC, ETH, XMR, XRP, ZEC); DOT, GRT, ATOM and ALGO have no data. The regime covers only 13 % of the coins' days, leaving 91 non-overlapping 10-day cases in the explore half. Meanwhile LTC, ADA, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO are available and were not used.

## Ideas
- `063-01.d2.e1.e1.e1.e2.e2.b1_calm-big-rise-more-coins` (from F1, F2, F4, F6): In a rising, calm market, the larger a coin's one-day rise measured in its usual daily swing, the larger its rise over the next 10 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
