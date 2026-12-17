---
line: 7.b inconclusive
backtest: 133-03.b1.b2.g1_calm-broken-low-continuation_1d
idea tested: 133-03.b1.b2.g1_calm-broken-low-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2361 USD
---
## Findings
- **F1:** In the explore half (w1 to w18), the short-direction excess return grows with the horizon up to the plan's own 10 days (3 days +0.45 %, t 0.71; 5 days +1.54 %, t 1.81; 10 days +2.74 %, t 2.35, 198 cases on 157 days; 20 days +3.85 %, t 1.77). The effect is on the side the idea predicts, at the horizon it names. Over all windows, step 5's measure is +0.94 %, t 1.38 over 527 days: short of the bar, so the problem is too little evidence, not the wrong sign.
- **F2:** The total move is close to zero (10 days +0.15 %, t 0.13; whole test +0.26 % against a cost of 0.33 %). So what the cases capture is mostly a coin failing to rise its normal +0.68 % after a broken calm low. That is a relative effect, too small to pay a trade.
- **F3:** The effect is uneven across coins and periods. By coin: ETH +4.87 % (t 2.24, 43 cases) and LTC +4.47 % (t 2.40, 59 cases) carry it, while XRP is -0.41 % (38 cases) and DOGE +0.27 % (11 cases). By window: w8, w9 and w12 are +9.1 %, +10.8 % and +7.8 % (t 3.4, 2.2, 4.4), while w13 to w15 are negative (w14 -14.5 %, t -3.1). By year: 2020 is -8.6 % (t -2.7). Seven coins with few cases each leave the overall t short of 2.
- **F4:** The dose-response is not monotonic. By raw touch-times-depth value, quartiles r2 and r3 are +6.15 % (t 3.35) and +5.57 % (t 2.59), while the shallowest r1 is -1.38 % and the largest r4 is +0.18 %. The |forecast| quartiles show the same shape (q2 +4.06 %, q4 +2.32 %). The graded claim is only partly supported, and the mixed extremes dilute the mean.
- **F5:** By trend inside the calm regime, choppy calm breaks are strongest: +5.37 % over 10 days (t 2.56, 46 cases) and +6.91 % over 20 days (t 2.38). Falling calm gives +2.48 % (t 1.50, 107 cases) and rising calm +0.69 % (t 0.31, 45 cases). This is a lead, but on few cases.

## Ideas
- `133-03.b1.b2.g1.b1_calm-broken-lows-more-coins` (from F1, F3): In a calm market, when a coin closes below a swing low it bounced from in the past 90 days, it keeps falling over the next 10 days, and the more times that low had held, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
