---
line: 7.b inconclusive
backtest: 103-03.b1.e2_falling-agitated-stretch-age_1d
idea tested: 103-03.b1.e2_falling-agitated-stretch-age
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3774 USD
---
## Findings
- **F1:** In the explore half, the stretch's own age grades the next 10 days in the way the idea predicts. On the 39 non-overlapping in-regime grid cases, the slope of the 10-day excess return on age is +0.43 % per day of age (t 2.39, Spearman 0.45). The youngest quarter of stretches (ages 1 to 10 days) returned -5.0 % excess over the next 10 days. The second quarter (11 to 20 days) returned -3.3 %, the third (21 to 32) +13.0 % and the oldest (32 to 52) +10.3 %.
- **F2:** The test graded the forecast, not the age, and the forecast stops growing early. Its mean is already 17.1 in the youngest quarter of ages and is capped at 20.0 in every older quarter. So the slope on the forecast is only t 1.81 where the slope on age is t 2.39. Step 5's pooled slope on that forecast came out at t +0.41 over 178 cases: on the idea's side, but far short of the bar.
- **F3:** Neither depth nor time since the last low carries the effect, as the brief requires. On 10-day excess returns, the slope on the 60-day drawdown is t 0.68 and the slope on days since the 60-day low is t 0.65. In a joint regression, age keeps t 2.07 while depth falls to t -0.20 and time since the low to t 0.04. Within each depth tercile, older stretches still beat younger ones: in the mid tercile, -2.0 % for the youngest quarter against +35.2 % and +22.1 % for the two oldest.
- **F4:** The evidence is thin, which is why the verdict is inconclusive. The explore half holds only 41 in-regime grid cases on 4 coins (BTC 16, LTC 16, ZEC 5, XRP 2), concentrated in 4 windows. Step 5's size over all windows is -0.50 % unusual move with t -0.25 on 81 cases and 63 days. The regime covers only 10 % of the coins' days, so the 12-coin test cannot separate a graded effect from noise.
- **F5:** The same direction shows at the other horizons. The 20-day excess return also rises with age (t 1.90, Spearman 0.39). By age quarter it goes from -11.7 % for the youngest to +11.9 %, +20.4 % and +10.6 % for the older quarters, so the effect is not tied to the 10-day horizon alone.

## Ideas
- `103-03.b1.e2.b1_stretch-age-more-coins` (from F1, F2, F3, F4): In a falling, agitated market, the more days in a row the coin has spent in that falling, agitated state, the larger its rise over the next 10 days.
- `103-03.b1.e2.b2_stretch-age-twenty-day-rebound` (from F1, F3, F5): In a falling, agitated market, the more days in a row the coin has spent in that falling, agitated state, the larger its rise over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
