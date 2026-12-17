---
line: 7.g patterns
backtest: 133-03.b1.b2.b1_broken-low-after-rebound_1d
idea tested: 133-03.b1.b2.b1_broken-low-after-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6023 USD
---
## Findings
- **F1:** The tested book does not pay. Its Sharpe is -0.08 and its yearly return -1.8 % over 10.58 years. On its own recomputed grid, the cases (forecast < 0, 72 grid bars) average -3.2 % excess short-side return with t -1.65, against +0.2 % (t 0.27) on the 954 other grid bars. The total move per case (+0.23 %) is 0.7 times the 0.33 % cost of a trade, so the height-above-20-day-low grading cannot be rescued by holding, sizing or threshold.
- **F2:** The tested grading runs the wrong way. Step 5's upper-minus-lower |forecast| difference is -1.2 %. Inside the cases, the bars nearest their 20-day high (depth quintile 0) carry the largest further fall, -8.7 % excess (t -3.8, 7 cases), while depth quintile 4 carries -0.5 %.
- **F3:** The 10-day excess return falls steadily as the swing-low cluster above the close holds more tests (bl count): 0 tests +12.5 % (15 days), 1 test +7.6 % (24 days), 2 tests -0.2 % (14 days), 3 tests -1.1 % (9 days), more than 3 tests -6.5 % (t -2.13, 5 days). The correlation with the volatility-scaled excess is -0.12 on 156 cases.
- **F4:** In a choppy calm market, the coins' 10-day excess return is -3.9 % (t -2.81, 89 non-overlapping cases). It is negative in both halves of the explore windows: -3.8 % (t -1.82, 39 days) in w1–w12 and -3.9 % (t -1.39, 20 days) in w13–w18. Falling calm (-3.4 %, t -2.44) flips to +3.7 % in the later half, and choppy agitated is +1.3 % (t 0.47).
- **F5:** In choppy calm, the fall is graded by the 20-day return. The weakest tercile shows -7.3 % excess (9 days), the middle tercile -5.1 % (t -2.93, 20 days) and the strongest tercile -1.6 % (t -0.58).
- **F6:** Across all calm bars, the 10-day excess return falls with the 20-day return. By quintile, weakest first, it is -5.8 % (t -2.22), -8.4 % (t -4.52), -3.4 %, -2.2 %, +3.2 %. Agitated bars show no such order: +1.4 %, -2.9 %, +3.5 %, +4.1 %, +10.5 %, none with |t| above 1.5.
- **F7:** Calm weakness carries on coin by coin. Per coin, the calm-regime excess is LTC -4.3 % (t -3.10, 92 cases), XMR -3.7 % (t -2.24, 67) and DOGE -18.7 % (t -5.69, 13). ETH (-0.9 %) and XRP (+1.0 %) show none. Many angles were looked at (regimes, five quintile measures, weekdays, four cluster counts), so only the patterns with t near 3 or more and the same sign in both halves are taken as findings.

## Ideas
- `133-03.b1.b2.b1.g1_calm-chop-weakness-continues` (from F4, F5, F6, F7): In a choppy, calm market, a coin that has fallen over the past 20 days keeps falling over the next 10 days, and the deeper its 20-day fall, the larger the further fall.
- `133-03.b1.b2.b1.g2_test-count-drives-break` (from F2, F3, F1): When a coin closes below a low it bounced from in the past 90 days, it keeps falling over the next 10 days, and the more times that low was tested, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
