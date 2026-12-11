---
line: 7.c no effect
backtest: 122-01_falling-market-weakness-continues_1d
idea tested: 122-01_falling-market-weakness-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5117 USD
---
## Findings
- **F1:** Over the plan's 10-day horizon in the falling market, the 20-day return does not predict the coin's excess move: the slope is -0.014 with t -0.28 on 332 non-overlapping cases, and the deepest-drop quintile (mean 20-day return -28.3 %) ended 10 days later +1.33 % above holding, with 51 % of its cases up. The weakest coins did not keep falling at the plan's horizon.
- **F2:** Split by agitation, the falling market goes two opposite ways, and the plan's test mixed them. Over 20 days, in falling calm the slope of excess return on the 20-day return is +0.385 with t 2.99 (85 cases), a continuation. In falling agitated it is -0.364 with t -2.11 (37 cases), a reversal. At 10 days both sides are weaker: calm t +1.23 (167 cases), agitated t -1.36 (78 cases).
- **F3:** In falling calm over 20 days, the continuation is graded across the 20-day return quartiles. The excess move over holding is -15.9 % for the deepest quartile (mean drop -26.3 %), then -6.9 %, -6.7 %, and +1.3 % for the coins that had risen. Only 32 % of the deepest quartile's cases ended up.
- **F4:** The falling-calm 20-day continuation holds coin by coin. All 6 coins with enough cases have a positive slope: ETH t 3.29, XRP 1.10, LTC 1.09, ZEC 0.98, BCH 0.81, BTC 0.64.
- **F5:** The falling-calm 20-day continuation is not even across years and its evidence is narrow. The slope is +0.02 (t 0.10) in 2018, -0.21 (t -0.92) in 2019, and +0.29 / +0.45 (t about 1.0) in 2020 and 2021. On the cases with a 20-day drop, the short-side excess is +11.1 % with t 2.78, but these 55 cases fall on only 22 days.
- **F6:** In falling agitated over 20 days, the deepest-drop quartile (mean 20-day return -25.4 %) rebounded +35.3 % above holding, and all 10 cases ended up. This is a rebound, the brief's third failure case, but it lies on the long side, which this short-only brief cannot take.
- **F7:** The 20-day lookback is the one that carries the falling-calm continuation. Over 20 days, the 10-day return gives t 2.14 and the 40-day return t 0.75, against t 2.99 for the 20-day return. Over 30 days the calm slope turns negative (t -1.44), so the drift fades after about 20 days, as the brief's "until selling is exhausted" expects.

## Ideas
- `122-01.c1_calm-falling-weakness-continues` (from F2, F3, F4, F5, F7): In a falling, calm market, the more a coin has dropped over its past 20 days, the more it keeps falling over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
