---
line: 7.b inconclusive
backtest: 058-03.b1.d2_calm-rise-longer-hold_1d
idea tested: 058-03.b1.d2_calm-rise-longer-hold
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3627 USD
---
## Findings
- **F1:** The test's own result is on the idea's side but short of the bar: the slope t, clustered by date, is +1.89 against a bar of 2, with 122 positive-forecast cases on 69 dates, and the top-minus-bottom-third check passes at +5.7 %. The folds A to D and all 19 coins are already used, so more data is not available.
- **F2:** The effect is clearest at short horizons and fades as the horizon lengthens. On the explore windows, the date-clustered slope t on the forecast is 2.61 at 3 days (314 cases, 180 days), 2.41 at 5 days (188 cases, 107 days), 2.03 at 7 days, 1.83 at 10 days and 1.70 at 15 days (62 cases, 38 days). Without clustering it is 0.41 at 20 days and 0.02 at 30 days.
- **F3:** The 15-day horizon leaves too few independent cases for a graded slope: 62 in-regime grid cases on 38 days on the explore windows, against 314 on 180 days at 3 days. Per coin at 15 days, BTC's slope is -0.27 t on 23 cases, and XMR, XRP and ZEC have 3 to 8 cases each.
- **F4:** The rise comes from the cases furthest above the average. At 5 days, forecast 10 to 20 earns a mean excess return of +5.1 % (strength 0.43, 59 cases), against -1.0 %, -0.02 % and -1.1 % in the 0, 0–5 and 5–10 bins. At 15 days the same top bin earns +13.4 % against -8.0 % to +1.0 % below it.
- **F5:** The size is real but weakly measured at every horizon, and the shorter horizon is not too small to trade. The positive-forecast unusual move is +0.83 % at 3 days (strength 0.095, t 1.08) and +2.2 % at 5 days (strength 0.17, t 1.45). The total move is +1.6 % at 3 days and +3.6 % at 5 days, against a trade cost of 0.29 %. The step 5 size at 15 days is +0.15 % unusual with t 0.09.

## Ideas
- `058-03.b1.d2.b1_calm-rise-stretch-three-days` (from F1, F2, F3, F5): In a rising, calm market, the further a coin's close stands above its 20-day average price, the more the coin rises over the next 3 days.
- `058-03.b1.d2.b2_furthest-stretched-calm-rise-continuation` (from F2, F4, F5): In a rising, calm market, the further a coin's close stands above its 20-day average price, the more the coin rises over the next 5 days, the rise growing fastest for the closes furthest above the average.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
