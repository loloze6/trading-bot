---
line: 7.b inconclusive
backtest: 103-01.g1.b2.d2_wide-day-five-day-lift_1d
idea tested: 103-01.g1.b2.d2_wide-day-five-day-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3689 USD
---
## Findings
- **F1:** Step 5's slope of the 5-day excess return on the range multiple is positive, the side the idea predicts, at 0.0143 with t 1.54 on 257 pooled days. The wide-minus-narrow check is also on that side, at +1.80 % with Welch t 2.12. So the result is short of the bar, not against it.
- **F2:** On the explore half the same day-pooled slope at 5 days reaches t 2.15, but on only 57 independent days drawn from 556 choppy-calm bars on 5 coins. Every horizon is positive: 1 day t 2.20, 3 days t 1.29, 10 days t 0.99, 15 days t 1.07. The effect points one way but rests on few cases, because the regime is only 13 % of the coins' days.
- **F3:** The gradient comes mostly from narrow days falling, not from wide days rising. The two narrowest quintiles end 5 days at -3.7 % (t -1.78) and -4.6 % (t -1.94) against the coin's drift. The widest two end at only +2.2 % (t 1.01) and +0.9 % (t 0.91). For a long-only book, the step-5 size is therefore an unusual move of -0.28 % (t -0.48, 335 days) and a total move of +0.26 %, which is 0.7 times the 0.35 % cost of a trade.
- **F4:** The slope is positive for every coin with enough cases: BCH t 0.77, ETH t 1.81, XMR t 0.94, XRP t 0.57. It is positive in every year with enough cases: 2019 t 2.23, 2020 t 0.56, 2021 t 0.82. Its sign is consistent, but no coin or year holds a clear effect of its own.
- **F5:** The slope is positive after both day directions: down days t 2.38 (52 cases), up days t 0.53 (36 cases). By close location it runs from low closes t 2.14 to high closes t 0.49. This fits the brief's claim that the day's direction does not decide the effect, and there is no clean sub-part to narrow to without losing cases.

## Ideas
- `103-01.g1.b2.d2.b1_wide-day-lift-more-coins` (from F1, F2, F4, F5): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
