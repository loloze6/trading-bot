---
line: 7.b inconclusive
backtest: 032-01.b1_monthly-low-exhaustion-rebound_1d
idea tested: 032-01.b1_monthly-low-exhaustion-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3655 USD
---
## Findings
- **F1:** The main measure is on the side the idea predicts but too weak to tell from zero: the unusual move is +2.08 % per case over 7 days, a strength of 0.142 of the coin's usual 13.11 % move, with t 1.05 on 62 cases over 46 days. So the result is inconclusive for lack of evidence, not because the coin kept falling.
- **F2:** The situation itself is rare here. In the explore half the coins spend only 341 coin-days in the falling, agitated regime. Only 15 of those days close below the prior 30-day closing low, and only 1 falls on the 7-day grid (2 on the 3-day grid). Most of step 5's 62 cases therefore come from forecast rises on closes near the monthly low, not below it: the forecast standardises the distance from the low against its own past 60 values.
- **F3:** The falling, agitated regime rebounds broadly, whether or not the close is a fresh low. On regime days that did not break the low, the mean excess return over the coin's drift is:
- **F4:** The grading runs against the idea:
- **F5:** The idea was tested on 6 coins only, while 13 more coins have daily data in folds A and D (and partly B and C). This leaves room for many more falling, agitated monthly lows than the 62 cases tested.
- **F6:** Cost is not the limit: the total move of +2.45 % per case is 7.5 times the 0.33 % cost of a trade. The idea's problem is how sure the move is, not its size against cost.

## Ideas
- `032-01.b1.b1_monthly-low-rebound-all-coins` (from F1, F2, F5, F6): In a falling, agitated market, when a coin closes below the lowest close of its previous 30 days, it rebounds over the next 7 days, and the further the close sits below that prior 30-day low, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
