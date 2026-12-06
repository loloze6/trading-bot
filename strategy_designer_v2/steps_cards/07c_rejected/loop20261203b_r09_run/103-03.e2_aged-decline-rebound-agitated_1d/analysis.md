---
line: 7.c no effect
backtest: 103-03.e2_aged-decline-rebound-agitated_1d
idea tested: 103-03.e2_aged-decline-rebound-agitated
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4089 USD
---
## Findings
- **F1:** The forecast the test traded did not carry the decline's age. Its rank correlation with the age of the falling agitated stretch was only 0.457 (0.586 with the falling stretch's age), over 73 in-regime cases on the 5-day grid. It graded nothing: its day-clustered slope on the excess return had t 0.03 at 5 days, 0.00 at 10 days and 0.29 at 20 days (71, 68 and 61 cases).
- **F2:** Measured directly as the count of consecutive falling agitated days, the decline's age grades the coin's later rise, and more clearly the longer the horizon. Per standard deviation of age, the day-clustered slope of the excess return was +2.25 % at 5 days (t 1.78, 71 cases, 42 days), +3.96 % at 10 days (t 2.85, 68 cases, 40 days) and +5.68 % at 20 days (t 2.90, 61 cases, 35 days).
- **F3:** The days below the 200-day mean (the falling label's age) grade the same way. The slope was +3.95 % per standard deviation over 10 days (t 2.80) and +5.84 % over 20 days (t 2.96), against t 1.72 over the plan's 5 days. The plan's horizon was the weakest of the three.
- **F4:** Old stretches rebound and young ones do not. Split at the median age of 20 days, the old stretches earned an excess +4.98 % over 5 days (n 34) against +0.42 % for the young (n 37). Over 10 days the old earned +9.17 % (n 32) against -0.04 % (n 36), and over 20 days +14.34 % (n 29) against +3.86 % (n 32). By quartile of age, the 10-day excess runs -1.4 %, +1.5 %, +11.1 % and +7.5 % from the youngest to the oldest.
- **F5:** Age, not depth or the time since the low, carries the grade:
- **F6:** The grade holds across coins and years, and the move is large against the cost of a trade:

## Ideas
- `103-03.e2.c1_aged-decline-rebound-ten-days` (from F2, F3, F4, F5, F6): In a falling, agitated market, the more days the coin has stayed below its 200-day mean, the larger its rise over the next 10 days, whatever its depth below its recent high.
- `103-03.e2.c2_old-agitated-stretch-rebounds` (from F1, F2, F4, F5, F6): In a falling, agitated market, the more days the coin's current falling, agitated stretch has lasted, the larger its rise over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
