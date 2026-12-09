---
line: 7.g patterns
backtest: 114-03.g2.b1_young-decline-bounce-more-coins_1d
idea tested: 114-03.g2.b1_young-decline-bounce-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4181 USD
---
## Findings
- **F1:** In the choppy trend state, the coin's 10-day return, minus its normal drift and read on the non-overlapping 10-day grid, is -3.64 % per case (t -2.35, cases of one day taken together: 137 cases on 67 days). It is negative on every coin with cases (BCH -7.1 % t -2.85, XMR -3.9 %, BTC -3.3 %, LTC -3.2 %, ZEC -1.5 %), in 8 of the 10 windows with more than one case, and in every year (2018 -3.9 %, 2019 -3.8 %, 2020 -2.0 %, 2021 -5.1 % t -2.04).
- **F2:** The choppy fall is graded by the coin's past 30-day return. The slope of the 10-day move on the 30-day return is +0.066 (t 1.98, 99 cases). By tercile of the 30-day return, the move is -6.9 % after the largest falls (t -2.25, 33 cases), -4.8 % in the middle (t -1.82) and -1.4 % after the largest rises (t -0.76).
- **F3:** The choppy fall is mostly in choppy stretches that follow a rising state: -4.9 % per 10 days (t -2.39, 64 cases, 39 days), against -1.6 % after a falling state (t -0.80, 50 cases). It does not depend on agitation: -3.7 % agitated against -3.4 % calm.
- **F4:** The tested idea's two parts do not show in the falling bars. By age of the falling state, the move is not monotone: +1.5 % for 0-20 days, +2.5 % for 20-40, -3.2 % for 40-80, -0.1 % for 80-160, with no |t| above 1.4. By quintile of the 10-day rise, it is U-shaped: +3.5 % (t 0.58) after the largest falls and +5.1 % (t 1.80) after the largest rises, with negative middle quintiles.
- **F5:** Falling-state 10-day moves flip sign by year: 2018 -6.2 % (t -2.95, 46 cases), 2020 +8.0 % (t 3.18, 29 cases). The book's result is a matter of which years it covers, not of a stable graded effect.
- **F6:** Holding has no weekday effect. With cases of one day taken together, the next-day move minus drift has a |t| of 1.37 or less on every weekday (Friday +0.38 %, t 1.37).
- **F7:** The tested idea's size cannot be told from zero. Its unusual move is +0.33 % per case (t 0.48, 489 days), against a trade cost of 0.30 %, so no change of holding or sizing can make that book pay.

## Ideas
- `114-03.g2.b1.g1_choppy-slide-keeps-falling` (from F1, F2, F3): In a choppy market, the larger the coin's fall over the past 30 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
