---
line: 7.c no effect
backtest: 103-02_long-below-mean-decline-rise_1d
idea tested: 103-02_long-below-mean-decline-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3947 USD
---
## Findings
- **F1:** Inside falling agitated bars, the coin's excess return rises with the age of its current falling agitated stretch at every horizon from 1 to 10 days. The slopes are +0.056 % per day of age at 1 day (t 2.89, 264 cases), +0.14 % at 3 days (t 2.55, 87 cases), +0.26 % at 5 days (t 2.42, 53 cases) and +0.56 % at 10 days (t 2.07, 26 cases). With the cases of one day taken together, t stays between 2.24 and 2.43 (172, 57, 33 and 16 days).
- **F2:** The tested forecast does not carry this; the stretch's age does. The forecast is the below-mean run, standardised against its past 500 values and correlated only about 0.5 with the stretch's age. On its own its slope has t 0.97 to 1.28 at 1 to 10 days. Fitted together with the forecast, depth below the window's peak and days since the lowest close, age keeps t 2.57 (1 day), 2.08 (3 days), 2.24 (5 days) and 1.88 (10 days). The other three all stay between t -1.68 and +0.17.
- **F3:** The move is graded by age and changes sign with it.
- **F4:** Depth does not grade the rise, as the brief says it should not. The slope on drawdown from the window's peak has t -0.27 to -0.96. The slope on the 20-day return has t -0.08 to +0.35 at 1 to 10 days. The slope on the rise off the 20-day low has t -0.98 to +0.88 at 1 to 10 days.
- **F5:** The age of the coin's falling trend alone (days in a row labelled falling) grades the rise almost as well: t 2.87 at 1 day, 2.70 at 3 days, 2.59 at 5 days and 2.21 at 10 days. The age of its agitation alone grades it weakly: t 1.55, 1.16, 1.04 and 0.89.
- **F6:** The effect points the same way on every coin, but is thin across periods.
- **F7:** Overall the regime's 5-day excess return is +2.5 % per case (t 1.66, 53 cases), with a raw mean of +3.5 %. That is about ten times the 0.33 % cost of a trade, but the average hides a negative early phase and a positive late phase (F3).

## Ideas
- `103-02.c1_aged-agitated-stretch-rebound` (from F1, F2, F3, F4, F6): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 3 days, with young stretches still falling and old ones rebounding.
- `103-02.c2_old-falling-trend-rebounds` (from F2, F5, F3, F4): In a falling, agitated market, the more days in a row a coin has been in a falling trend, the larger its rise over the next 5 days.
- `103-02.c3_aged-stretch-next-day-rebound` (from F1, F3, F6): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
