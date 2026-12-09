---
line: 7.g patterns
backtest: 114-03.g1_aged-downtrend-keeps-sliding_1d
idea tested: 114-03.g1_aged-downtrend-keeps-sliding
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4527 USD
---
## Findings
- **F1:** In the choppy trend state, coins underperformed their own holding over the next 10 days (non-overlapping 10-day grid, day-clustered t). Agitated choppy: -3.7 % (t -2.19, 58 cases, 33 days). Calm choppy: -3.4 % (t -1.40, 56 cases). Choppy against holding was negative in every year: 2018 -3.9 %, 2019 -3.8 %, 2020 -2.0 %, 2021 -5.1 % (t -2.04). It was negative on every coin, BCH -7.1 % (t -2.85, 18 cases). Falling (-0.9 % calm, +3.8 % agitated) and rising (+2.2 % agitated) showed no such drag.
- **F2:** Inside the choppy state, a fall over the past 20 days was followed by a further fall. At grid offset 0, cases with a negative 20-day return averaged -5.2 % excess and those with a positive one -0.1 %. The negative-past half was negative on all 10 grid offsets (-0.2 % to -6.4 %), while the positive half was positive on 7 of 10. The second quartile of 20-day return (-21 % to -2 %) was negative on all 10 offsets (-1.8 % to -10.3 %; offset 0: -7.8 %, t -3.66, 29 cases, 21 days). The Spearman correlation of the 20-day return with the next-10-day excess was +0.15 on 137 cases.
- **F3:** The choppy drag came mostly from coins that had last been in a rising state. When the last trend was rising: -4.9 % (t -2.39, 64 cases, 39 days). Rising last and a negative 20-day return: -5.7 % (t -2.39, 49 cases, 29 days). When the last trend was falling: -1.6 % (t -0.80, 50 cases). This is the turn from rise to fall before the falling state is confirmed.
- **F4:** The tested idea's grading by age in the falling state did not show. Next-10-day excess by age quartile was +1.1 %, +2.9 %, -1.5 % and -0.8 % (all |t| < 1, about 36 cases each), and the Spearman correlation of age with excess was -0.06. The book lost every year from 2019 to 2021 (-7.4, -9.8, -3.9 bps a day) and gained only in 2018 (+13.4 bps).
- **F5:** Against the brief, rebounds in young falling states were not given back. Young states (younger half by age) in the top third of 10-day return then rose a further +5.8 % against holding (t 1.73, 22 cases, 12 days). Old states in the same tercile were at -0.7 % (t -0.22). This was concentrated in 2020-2021 with few days, so it is too thin to carry an idea of its own.

## Ideas
- `114-03.g1.g1_choppy-slide-twenty-day-continuation` (from F1, F2): In a choppy market, the larger the coin's fall over the past 20 days, the larger its fall over the next 10 days.
- `114-03.g1.g2_lost-uptrend-slide-continues` (from F3, F2, F1): In a choppy market just after a rising state ended, the larger the coin's fall over the past 20 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
