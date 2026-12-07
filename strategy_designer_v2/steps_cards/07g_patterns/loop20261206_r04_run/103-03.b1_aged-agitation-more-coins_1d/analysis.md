---
line: 7.g patterns
backtest: 103-03.b1_aged-agitation-more-coins_1d
idea tested: 103-03.b1_aged-agitation-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3358 USD
---
## Findings
- **F1:** In the explore half's falling agitated grid cases (79 cases on 42 days, every 5th bar of each window), the 5-day return minus the coin's normal drift grows with the number of days in a row the coin has been falling agitated: the slope is +0.196 % per day (t 2.33, cases of one day together), and it holds on the 70 cases whose run did not start at a window's first bar (+0.199 % per day, t 2.18, 33 days).
- **F2:** The tested idea's own count, the days in a row the 90-day swing has stayed above its median, does not carry this: its slope has t 0.67 (the recorded agitation_age) and t 1.08 (the agitation run counted in the window). The age of the falling trend does carry it, at t 2.26, and it moves almost one for one with the falling agitated run (Spearman 0.98), while its Spearman with the agitation age is only 0.13.
- **F3:** By quartile of the falling agitated run's age, the mean unusual 5-day move is -1.41 % (mean age 4.9 days, 40 % positive), -0.07 % (14.8 days), +5.78 % (25.6 days, 68 % positive) and +5.23 % (41.7 days). The old half is positive on each coin with cases there: BTC +2.1 % and +4.9 %, LTC +7.2 % and +5.3 %, ZEC +11.4 % and +5.9 %. In the young quartiles LTC and ZEC are negative.
- **F4:** Depth does not grade the move. The fall from the window's high has a slope t of -0.39 alone, and with it the run age keeps t 2.31. The fall from the 20-day high (top minus bottom tercile t 0.66) and the days since the 20-day low (t -0.21) show nothing either.
- **F5:** Recent volatility leans the other way. The 20-day standard deviation of daily returns has Spearman -0.28 with the move (p 0.017); its top tercile averages -1.67 % against +6.56 % for the bottom (Welch t -2.60). Its clustered slope is only t -1.42, and it overlaps the run age (Spearman -0.59): together, neither stands out (run t 1.15, volatility t -0.66).
- **F6:** The size of the effect dwarfs the cost of a trade. The old half of the stretches (F3) moves about +5 % to +6 % beyond drift per 5 days, about 18 times the 0.29 % a trade cost. The tested idea's measured unusual move was +0.15 % (t 0.18), 0.5 times that cost, because the agitation age it grades on is not the clock that matters.

## Ideas
- `103-03.b1.g1_aged-decline-below-long-mean` (from F1, F2, F3, F4, F6): In a falling, agitated market, the more days in a row a coin's close has stayed below its 200-day mean, the larger its rise over the next 5 days, whatever the depth of its fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
