---
line: 7.g patterns
backtest: 110-01.e1.e2_wide-range-day-rebound_1d
idea tested: 110-01.e1.e2_wide-range-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3880 USD
---
## Findings
- **F1:** Inside falling agitated markets the brief's own situation, the lower shadow in units of the 20-day swing, does not predict the move: day-clustered slope t is -0.12 at 1 day (451 cases, 211 days), +0.51 at 2 days (225 cases, 105 days), +0.42 at 3 days (150 cases, 70 days), -0.69 at 5 days (90 cases, 42 days) and +0.97 at 10 days (45 cases, 21 days). Restricted to days closing in the upper half of their range, it is +0.45 at 2 days (130 cases, 70 days) and -1.33 at 5 days (35 cases, 22 days).
- **F2:** The tested width measure (range over swing) is just as weak at every horizon: t +0.28 at 1 day, +1.71 at 2 days, +1.23 at 3 days, +0.28 at 5 days and +1.55 at 10 days. This matches step 5's 10-day slope t of 0.75 and its unusual move of +0.08 % (t 0.07).
- **F3:** I tested about 50 feature-by-horizon slopes (lower and upper shadow, range, close location, 1-, 3-, 5- and 20-day returns, distance to the 20-day high and low, volume ratio, volatility ratio). Only two reached |t| ≥ 2: volume over its 20-day mean at 2 days (t +2.44, 105 days) and distance to the 20-day high at 10 days (t -2.11, only 21 days). The same features show no sign at other horizons (volume ratio t +0.94 at 3 days, -0.60 at 5 days), which is what chance gives across 50 tries.
- **F4:** The book's gain comes mostly from simply being long while the regime drifts up, not from timing. All falling agitated grid cases average +1.59 % above each coin's 5-day drift, with all four coins positive (BTC +2.01 %, LTC +1.92 %, ZEC +2.02 %, XRP +0.36 %). Across all 295 book days, the 10 best days carry 133 % of the total gain and the 10 worst days take back 113 %.
- **F5:** Weekday means of the 5-day excess range from -4.2 % to +7.9 %, but each weekday has only 11 to 18 cases, so these cannot be told from noise.

## Ideas
- No ideas: Across about 50 angles in falling agitated markets (shadow, range, close location, recent returns, distance to the 20-day extremes, volume, volatility, weekday, coin), no pattern stands out from chance beyond the regime's own upward drift, and that drift is already held by the four falling agitated long strategies on the map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
