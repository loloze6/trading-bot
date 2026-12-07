---
line: 7.b inconclusive
backtest: 103-03.b1_aged-agitation-more-coins_1d
idea tested: 103-03.b1_aged-agitation-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3597 USD
---
## Findings
- **F1:** The test measured the age of the agitation, and that age barely grades the rise. Step 5's slope of the 5-day excess return on it was positive but short of the bar (t 1.58, 328 cases, 156 days). On the explore half the same slope is weaker still: t 0.67 at 5 days (79 cases, 42 days), 0.77 at 10 days and 1.01 at 20 days. The idea's size is +0.15 % per case (t 0.18, 85 days), 0.007 of a usual 5-day move of 11.46 %.
- **F2:** How long the coin has spent in its current falling, agitated stretch does grade the rise, and that is the brief's own variable. The days in a row in falling agitated give a slope t of 2.33 at 5 days, 3.46 at 10 days (76 cases, 40 days) and 3.17 at 20 days. The days in a row in the falling trend give t 2.26, 3.35 and 3.04.
- **F3:** The rise splits cleanly between young and old falling stretches, as the brief says. By quartile of the falling run, the 10-day excess return is -1.7 % (1 to 11 days) and -1.2 % (12 to 22 days) in the young half. It is +11.2 % (22 to 35 days) and +9.6 % (36 to 57 days) in the old half. The 5-day excess is -0.2 % and -1.0 % against +4.5 % and +6.3 %.
- **F4:** The stretch's age carries the effect, not the agitation's age, depth or time since the last low. With the agitation's age in the same regression, the falling run keeps t 3.16 at 10 days (agitation age t 0.64). With the days since the 30-day low added, it keeps t 3.45 (that variable t -0.79). Depth alone gives t -0.35 at 10 days and the 20-day return t -0.19.
- **F5:** The falling-run effect is on the same side in every part of the data the explore half holds. Its 10-day t is 1.51 in 2019, 1.10 in 2020 and 3.29 in 2021, and 2.26 on LTC and 1.56 on BTC. It survives dropping the runs cut by a window's start, which are 32 % of the cases: t 2.72 at 10 days, 50 cases, 22 days.

## Ideas
- `103-03.b1.b1_aged-falling-agitated-stretch-rebounds` (from F2, F3, F4, F5): In a falling, agitated market, the more days in a row a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days.
- `103-03.b1.b2_long-below-mean-decline-rebounds` (from F2, F3, F4): In a falling, agitated market, the more days in a row a coin's close has stayed below its 200-day mean, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
