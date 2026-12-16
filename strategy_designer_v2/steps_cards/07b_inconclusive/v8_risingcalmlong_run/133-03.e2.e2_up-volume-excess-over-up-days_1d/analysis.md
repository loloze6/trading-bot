---
line: 7.b inconclusive
backtest: 133-03.e2.e2_up-volume-excess-over-up-days_1d
idea tested: 133-03.e2.e2_up-volume-excess-over-up-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2257 USD
---
## Findings
- **F1:** The tested slope is on the side the idea predicts but short of the bar: slope +0.0025 per forecast point, day-clustered t 1.38 on 301 in-regime grid cases over 132 days. Its size is clearer: an unusual move of +3.73 % over 10 days (t 2.61 over 204 days), or 0.23 of the coin's usual 17.1 % move.
- **F2:** The test is short of independent evidence, not drowned by the market. In the explore half there are only 121 in-regime cases over 75 days at the 10-day horizon, and 58 % of them sit at a forecast of exactly 0. Only 51 cases over 41 days carry a positive forecast; on those alone the slope is +0.0083 with t 2.05.
- **F3:** The effect is graded at the top but noisy at the bottom. Mean 10-day excess return by forecast band:
- **F4:** The sign holds at every horizon tested, so the 10-day horizon is not misplaced. The slope is positive with t of 1.99, 2.19, 1.81 and 2.00 over 3, 5, 10 and 20 days, on 110 to 123 cases each.
- **F5:** The lean is not just price's own recent path. The forecast correlates 0.36 with the past 10-day return, the past return alone has no slope (t 0.84), and the forecast's residual after removing it keeps its slope (+0.0048, t 1.79, 108 cases).
- **F6:** The effect is positive in most coins and recent years but rests on few cases in each:

## Ideas
- `133-03.e2.e2.b1_up-volume-excess-more-coins` (from F1, F2, F4, F5, F6): In a rising calm market, the more a coin's share of its last 10 days of volume on up days exceeds its share of up days in those 10 days, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
