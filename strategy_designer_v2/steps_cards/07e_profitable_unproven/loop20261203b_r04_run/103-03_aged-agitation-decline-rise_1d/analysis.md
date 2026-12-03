---
line: 7.e profitable but not proven
backtest: 103-03_aged-agitation-decline-rise_1d
idea tested: 103-03_aged-agitation-decline-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4005 USD
---
## Findings
- **F1:** The book's gain is not the idea's. The position's correlation with the next day's return is only 0.055, and the forecast's own age (the raw agit_age, the days the 90-day swing has stayed above its median) predicts nothing: its 5-day excess-return slope t is 0.13 on 33 non-overlapping cases and its 1-day t is 0.36 on 172.
- **F2:** The book earns less than simply holding the coin on the same regime days. Over 172 regime days the book averages 26.7 bps a day (t 1.82) against 49.8 bps for holding. 11.3 bps of its 26.9 bps gross is the market's own rise, so about 42 % of the gain is drift.
- **F3:** The gain is concentrated. In the explore half only one coin, LTC, ever enters the regime. Window w17 carries 0.32 of the 0.46 summed gross gain, and the 10 best days add up to 0.557, more than the whole sum of 0.458.
- **F4:** A different age does carry the rise: the days since the coin entered its current falling-agitated run (one run per window, lasting 35 to 57 days). Holding returns are negative in the run's first 20 days (-16 and -19 bps a day, 40 days each), then rise to +36 bps on days 20–30 and +179 bps on days 30–45 (excess t 1.71, 41 days). The 30–45-day bucket is gross positive in all four windows (w10 0.062, w13 0.010, w14 0.022, w17 0.180).
- **F5:** This run age grades the forward excess return more strongly the longer the horizon. Its Spearman correlation is 0.11 at 1 day, 0.20 at 3, 0.31 at 5 and 0.57 at 10 days (slope t 1.84, 1.69, 1.63, 1.67, on 172, 57, 33 and 16 cases). It holds without w17 (5-day t 2.00, 10-day Spearman 0.61).
- **F6:** The age of the coin's falling trend gives the same or slightly stronger reading than the regime run's age. Its 5-day slope t is 1.87, rising to 2.28 without w17, and its 10-day Spearman is 0.59 (t 1.97). Depth does not grade the rise: the 60-day drawdown has t 0.56 at 1 day, 0.83 at 5 days and -0.15 to 0.39 without w17. With run age and depth together, depth's t is -0.11.

## Ideas
- `103-03.e1_falling-agitated-stretch-age-rebound` (from F1, F4, F5): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days. The rise is negative early in the stretch and grows as the stretch ages.
- `103-03.e2_aged-decline-rebound-agitated` (from F1, F6): In a falling, agitated market, the more days the coin has stayed below its 200-day mean, the larger its rise over the next 5 days, whatever its depth below its recent high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
