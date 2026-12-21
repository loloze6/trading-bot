---
line: 7.b inconclusive
backtest: 133-03.g1.b1.d1_agitated-choppy-fall-rebound_1d
idea tested: 133-03.g1.b1.d1_agitated-choppy-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3720 USD
---
## Findings
- **F1:** The test graded the idea through a forecast that saturates. Its forecast was standardised against its own past 60 values and capped at 20, so in choppy agitated down days it reads 19.1 and 20.0 (spread 0.0) on the two largest-fall quintiles. Those quintiles have mean falls of 0.78 and 1.64 usual moves, and next-day excess returns of +1.2 % and +3.0 %. The forecast correlates only 0.67 with the fall in usual moves the idea names.
- **F2:** Measured as the idea states it (excess return on the fall in usual moves), the slope is on the predicted side and clearer than step 5's. On the explore windows it is 0.0205 per usual move with day-clustered t 2.30 (274 cases, 214 days). The same cases on the plan's forecast give t 1.14, and step 5 reports t 1.26 over 936 cases.
- **F3:** The rebound sits in the largest falls. Choppy agitated down days in the top fall quintile (mean 1.64 usual moves) gain +3.03 % next day over the drift (t 2.53, 55 cases), against +1.0 % to −1.2 % in the other quintiles.
- **F4:** The effect points the same way across coins and years, but each slice is small. The next-day excess return is positive for 5 of 7 coins (BTC +1.57 %, t 2.07; ZEC +1.37 %, t 1.56; LTC +0.86 %, t 1.43) and in all five years 2017–2021 (+0.48 % to +2.35 %).
- **F5:** The effect is weaker and noisier in the early windows. The slope on the fall is 0.0049 (t 0.36, 63 cases) in w1–w9, against 0.0236 (t 2.39, 211 cases) in w10–w18.
- **F6:** The regime is rare, so the test is short of cases. Choppy agitated covers only 7 % of the coins' days and 657 explore bars, with 274 down days.
- **F7:** The effect is a one-day move. On the non-overlapping grid, choppy agitated down days give +0.96 % at 1 day (t 2.30, 274 cases), +0.64 % a day at 2 days (t 1.68), and about 0 at 3 and 5 days (t 0.00, 0.25).
- **F8:** The effect needs agitation, not choppiness alone. The same graded slope is 0.0072 (t 1.95) in choppy calm and 0.0029 (t 0.72) in rising agitated.

## Ideas
- `133-03.g1.b1.d1.b1_agitated-choppy-fall-rebound` (from F2, F4, F6): In a choppy, agitated market, a down day is followed by a rise over the next day, and the rise is larger the larger the day's fall measured in the coin's usual daily move over the past 60 days.
- `133-03.g1.b1.d1.b2_deepest-choppy-falls-rebound` (from F1, F2, F3, F7, F8): In a choppy, agitated market, a down day is followed by a rise over the next day, and the rise is larger the larger the day's fall measured in the coin's usual daily move over the past 60 days, growing without limit through the deepest falls of several usual moves.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
