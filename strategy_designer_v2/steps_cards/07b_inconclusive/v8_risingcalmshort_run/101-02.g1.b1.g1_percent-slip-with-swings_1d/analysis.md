---
line: 7.b inconclusive
backtest: 101-02.g1.b1.g1_percent-slip-with-swings_1d
idea tested: 101-02.g1.b1.g1_percent-slip-with-swings
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3808 USD
---
## Findings
- **F1:** Step 5's slope of the 10-day excess return on the forecast is on the predicted side but well short of the bar (day-clustered t -1.02 on 235 grid cases over 116 days; top-third mean excess -1.00 %). The idea's size is small at that horizon: an unusual move of -0.79 % per case with t -0.64 over 201 days, which is -0.038 of the coin's usual 10-day move.
- **F2:** On the explore half, the same product of slip and swing predicts the move much more clearly over 20 days than over 10. Its slope t is -1.59 at 10 days (63 cases), -3.77 at 20 days (58 cases) and +0.34 at 5 days. On a 20-day grid it is -0.76 at 10 days, -2.09 at 15 days, -3.32 at 20 days and -2.21 at 30 days (28 and 22 cases, 21 days). So the test read the effect before it shows.
- **F3:** The 20-day effect is graded across terciles of the product. The 20-day excess return is +11.6 % for the low third, +1.5 % for the middle third and -17.3 % for the high third (21, 19 and 18 cases). At 10 days the high and middle thirds sit together, at -2.9 % and -2.4 %.
- **F4:** The percent slip alone carries most of the effect, and the 30-day swing adds little at 10 days. Depth alone has slope t -2.43 at 10 days and -3.68 at 20 days, against the swing alone at -1.02 and -2.46.
- **F5:** The 20-day effect does not rest on one coin. Leaving each coin out keeps the product's slope t between -2.19 (XMR out) and -3.56 (ZEC out). BTC out gives -2.63 on 18 cases.
- **F6:** The 20-day effect leans on one year. Leaving 2020 out drops the product's t to -0.97 (18 cases), while leaving 2021 out keeps it at -2.96 and leaving 2019 out at -5.90. The sample is small, so the result is fragile.

## Ideas
- `101-02.g1.b1.g1.b1_slip-with-swings-20-days` (from F1, F2, F3, F5, F6): In a rising, calm market, the further a coin's close has fallen below its highest close of the past 20 days, measured as a percentage of price, and the larger its 30-day usual daily move, the larger its fall over the next 20 days.
- `101-02.g1.b1.g1.b2_percent-slip-20-days` (from F2, F4, F5): In a rising, calm market, the further a coin's close has fallen below its highest close of the past 20 days, measured as a percentage of price, the larger its fall over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
