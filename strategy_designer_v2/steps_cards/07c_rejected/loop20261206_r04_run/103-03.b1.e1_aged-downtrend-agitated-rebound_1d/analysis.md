---
line: 7.c no effect
backtest: 103-03.b1.e1_aged-downtrend-agitated-rebound_1d
idea tested: 103-03.b1.e1_aged-downtrend-agitated-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4439 USD
---
## Findings
- **F1:** The tested forecast does not grade the rebound: on the 5-day non-overlapping grid in falling agitated (90 cases, 43 days, explore windows), its slope t is 0.10 (rho -0.03), and its terciles give excess returns of +1.64 %, +0.86 % and +1.66 %. Step 5 found the same on every window: slope t -1.17 over 397 cases, size +0.10 % per case (t 0.12).
- **F2:** The age of the current falling agitated stretch does grade the rebound, which is the brief's own measure. The age is the days in a row the record's regime columns read falling and agitated. On the same 5-day grid its slope t is 2.48 (rho 0.24, 90 cases, 43 days).
- **F3:** By band, 5-day excess returns rise with the stretch's age. Stretches up to 20 days old give -1.11 % (47 cases), 20 to 40 days give +3.72 % (32) and 40 to 60 days give +5.28 % (11). The total moves are +0.53 %, +5.33 % and +6.92 %. So the move after a young stretch stays below the 0.29 % cost of a trade once drift is removed, while an old one is many times that cost.
- **F4:** The same grading holds over 10 days. The slope t is 2.13 (rho 0.38, 45 cases, 22 days), and the bands give -4.25 % (23), +9.87 % (16) and +6.43 % (6). Over 20 days the slope t is 1.35 (22 cases).
- **F5:** Why the test missed it: the forecast counts days below the 200-day mean, capped at 365 and standardised over 500 values. Inside the regime that count is not the stretch's age, since its rank correlation with the 5-day outcome is -0.03 against the stretch age's 0.24. The age is also undercounted where 18.7 % of in-regime bars belong to stretches that began before their window's first recorded bar.
- **F6:** At 5 days depth does not carry the effect: the 20-day drawdown has slope t -0.19 (rho 0.03), and its terciles give +0.71 %, +0.76 % and +2.69 %. Only at 20 days does depth matter, with slope t -3.49 on just 22 cases. Time since the 30-day low carries nothing at any horizon (slope t -0.15 to -0.47).
- **F7:** Falling agitated bars as a whole beat the coins' drift by +1.39 % over 5 days (t 1.38, 90 cases), against -0.14 % on all other bars (885 cases). The excess comes from the older stretches.

## Ideas
- `103-03.b1.e1.c1_aged-agitated-stretch-rebound` (from F2, F3, F5, F6, F7): In a falling, agitated market, the more days in a row a coin has spent in its current falling, agitated stretch, the larger its rise over the next 5 days.
- `103-03.b1.e1.c2_aged-stretch-ten-day-rebound` (from F4, F3, F5): In a falling, agitated market, the more days in a row a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
