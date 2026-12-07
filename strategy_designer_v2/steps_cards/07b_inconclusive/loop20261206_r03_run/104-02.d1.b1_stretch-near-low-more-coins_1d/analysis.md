---
line: 7.b inconclusive
backtest: 104-02.d1.b1_stretch-near-low-more-coins_1d
idea tested: 104-02.d1.b1_stretch-near-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4279 USD
---
## Findings
- **F1:** Inside the tested cases (124 non-overlapping 5-day cases in the explore half), only the widest stretches rise. Forecast quintiles 0 to 3 have mean excess 5-day returns of -2.6 %, -2.0 %, -2.4 % and -3.6 %, and only the top quintile is positive, at +4.0 % (t 1.40). On the raw stretch, the top quintile gives +5.8 % (t 1.82), while the middle quintiles give -5.0 % (t -2.26) and -5.7 % (t -2.52). So the positive slope (t 1.85 here, 2.08 on all windows) comes from one extreme fifth, set against a negative mean of -1.3 %.
- **F2:** Over all rising-agitated grid cases, the 5-day excess return depends on where the close sits in the 3-day range, and the effect is not monotone. Closes in the bottom fifth of the range give +3.5 % (t 1.54, 34 cases, mean forecast 11.4). Closes in the 0.2 to 0.4 band give -2.6 % (t -1.60, 57 cases) and in the 0.4 to 0.6 band -1.8 % (t -1.23, 69 cases). So the plan's "below the middle" condition mixes the bottom of the range, which rises, with the lower-middle, which loses.
- **F3:** Over all 297 rising-agitated grid cases, the 3-day stretch alone does not predict the next 5 days. Its slope t is 0.12, and 0.15 alongside the close's position (push). In the upper half of the range the stretch slope is negative (t -1.47, 173 cases). A wide multi-day range by itself, whichever way it closed, is not followed by a larger rise.
- **F4:** In the tested cases the effect builds after the first day. The slope t is -1.54 at 1 day, 0.93 at 3 days, 1.85 at 5 days and 1.66 at 10 days. The 1-day excess return is negative in every forecast quintile (-0.2 % to -2.3 %), so the selling continues for a day before the rebound.
- **F5:** The tested cases are mixed across coins and windows. By coin: DOGE -8.5 % (t -5.11, 7 cases), ATOM -3.5 % (21 cases), BTC -0.2 % (48 cases), ETH +1.4 % (29 cases). By window: w7 -14.7 % (5 cases), w18 -6.3 % (8 cases), w5 +4.1 % (17 cases).
- **F6:** The tested idea's size cannot pay its cost. The unusual move is -1.14 % per case (t -1.56, 418 days) and the total move -0.48 %, against a cost of 0.33 % per trade. Only the bottom-of-range cases (+3.5 %, F2) and the widest stretches (+4.0 % to +5.8 %, F1) move more than the cost.

## Ideas
- `104-02.d1.b1.b1_stretch-closing-at-its-floor` (from F1, F2, F3, F6): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against the volatility of its daily returns over the past 20 days, while its close sits at the very bottom of that 3-day range, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
