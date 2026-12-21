---
line: 7.b inconclusive
backtest: 133-05.g3.d3_outsized-rise-in-uptrend_1d
idea tested: 133-05.g3.d3_outsized-rise-in-uptrend
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.4122 USD
---
## Findings
- **F1:** Step 5's measure falls just short of the bar on the side the idea predicts: the slope is +0.00137 with a day-clustered t of 1.95 on 2,726 grid cases in the regime (1,516 with a positive forecast, 597 days), against a confirm bar of 2.
- **F2:** The idea is small against the coin's own noise: the unusual move is +0.48 % per case over 5 days, a strength of 0.034 of the coin's usual 12.14 % move, with a t of 1.22 over 1,331 days. A real but modest effect would need more cases to clear t = 2.
- **F3:** On the explore half the slope stays positive at every nearby horizon but never clears the bar: +0.0014 at 3 days (t 1.72), +0.0026 at 5 days (t 1.73), +0.0034 at 10 days (t 1.46). It fades at 1 day (t 0.18) and 20 days (t 0.57), so the plan's 5-day horizon is already where it shows best.
- **F4:** No subset holds the effect alone. By coin, 6 of the 8 coins with enough cases have a positive slope, but none has a t above 1.53, and LTC (−0.0016, t −1.29, 228 cases), ADA and ATOM are slightly negative. By window, 11 of 14 measurable windows are positive and only w11 and w17 pass t 2, each on 41 to 96 cases.
- **F5:** The effect is not graded cleanly. The 5-day excess return is +0.94 % for forecasts 0–5 (138 cases), −0.32 % for 5–10 (134), +1.25 % for 10–15 (100) and +5.84 % for 15–20 (138), so most of the slope comes from the largest forecasts, and the middle of the scale is noise.
- **F6:** The regime condition does separate something: up-forecast cases inside it beat zero-forecast cases by +2.06 % over 5 days (Welch t 1.64, 510 vs 475 cases), and grid cases outside the regime average −1.14 % (871 cases). The book also pays: Sharpe 1.02, Sharpe minus holding's +0.16, lowest Sharpe with one window left out 0.88.
- **F7:** The move covers the cost, so the problem is evidence, not economics: the total move of +1.30 % per case is 4.1 times the 0.32 % cost of a trade, and the unusual move is 1.5 times it.
- **F8:** More data is available than the test used. The record ran on 9 coins only (ADA, ALGO, ATOM, DOGE, FIL, LTC, TRX, XMR, ZEC), while BTC, ETH, XRP, LINK, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO have daily bars in folds A to D. A result on the predicted side at t 1.95 calls for those added cases rather than a narrower test.

## Ideas
- `133-05.g3.d3.b1_outsized-rise-uptrend-more-coins` (from F1, F2, F3, F4, F8): The larger a coin's last daily rise compared with its daily moves over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
