---
line: 7.c no effect
backtest: 103-01.d2_sharp-drop-extending-decline-rebound_1d
idea tested: 103-01.d2_sharp-drop-extending-decline-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3890 USD
---
## Findings
- **F1:** Inside the choppy agitated regime, the scaled one-day fall predicts the next day and not the next three. Among fall days, its correlation with the excess return is 0.256 over 1 day (163 cases), 0.042 over 3 days (52) and 0.012 over 5 days (38). The plan's 3-day horizon therefore measured the idea where its effect has already faded (step 5: slope t 0.75, unusual move +0.22 % per case, t 0.50).
- **F2:** Over the next day in the regime, the excess return grows toward the deepest falls. Falls of 1 to 1.5 usual moves give +1.04 % (t 1.31, 55 cases). Falls of 1.5 to 2 give +2.93 % (t 1.23, 28 cases). Falls above 2 give +3.63 % (t 2.12, 27 cases, 22 days). That is 13 times the 0.27 % cost of a trade.
- **F3:** The tested amplifier, the prior 5-day decline, carries nothing. Its correlation with the excess return of fall days is -0.019 at 1 day and 0.004 at 3 days. Falls after a 5-day rise rebound more over the next day (+1.25 %, t 2.39, 246 cases) than falls extending a decline (+0.63 %, t 0.45, 68 cases).
- **F4:** A close near the day's low carries part of the next-day rebound, and the effect is graded (correlation of the close's location with the excess return -0.166). Over the next day:
- **F5:** The next-day rebound after scaled falls of more than 1 usual move holds widely in the regime:
- **F6:** Outside the regime, the same deep falls rebound less over the next day: +0.61 % (t 1.15, 302 cases) after falls above 2 usual moves, against +3.63 % inside it. This is consistent with the brief's claim that the choppy agitated market concentrates the rebound.

## Ideas
- `103-01.d2.c1_sharp-fall-next-day-rebound` (from F1, F2, F3, F5, F6): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next day.
- `103-01.d2.c2_low-close-sharp-fall-rebound` (from F2, F4, F1): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, and the nearer that day's close to its low, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
