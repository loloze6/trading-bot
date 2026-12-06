---
line: 7.c no effect
backtest: 051-02_falling-agitated-range-scaled-next-day-rebound_1d
idea tested: 051-02_falling-agitated-range-scaled-next-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4353 USD
---
## Findings
- **F1:** In the explore half's falling, agitated bars, the day after a down day the coin's excess return over its normal drift is +1.08 % (t 1.78, 165 cases on 73 days; raw +1.42 %). The day after an up day it is −0.04 % (t −0.11, 218 cases). So the rebound belongs to down days, as the brief says, but the effect is diluted across all down days.
- **F2:** The next-day rebound grows with the scaled fall. By quartile of the fall over the 30-day mean range it is +0.51 %, +0.32 %, +1.32 % and +2.18 % (the top quartile has t 2.15, 41 cases, 26 days). Weighting by the raw scaled fall gives +1.55 % with t 2.31. The Spearman correlation of the scaled fall with the next-day excess return is 0.16.
- **F3:** The effect sits on wide-range down days. When both the scaled fall and the day's high−low range against its 30-day mean are in their top halves, the next day earns +2.03 % (t 2.04, 62 cases, 35 days). Big falls on narrow days earn +0.88 % (t 0.74), and small falls earn +0.39 % to +0.43 %. Weighting by the scaled fall times the day's scaled range gives +1.85 % with t 2.72.
- **F4:** Over two days the graded rebound is larger. The top quartile of the scaled fall earns +4.16 % (t 2.10, 19 cases, 12 days) and the bottom quartile −0.94 %. The rank correlation rises to 0.32 at two days and 0.50 at three days. By three days only the top quartile stays positive (+10.8 %, t 2.15, 11 cases).
- **F5:** The book cannot grade the way the fall does, because its forecast saturates. The recorded forecast averages 18.1 in the third quartile of the scaled fall and 20.0 in the fourth, against the cap of 20. The mean position is 0.12 in the bottom quartile, whose cases earn only +0.51 % next day, which is little more than the 0.33 % cost of a trade.
- **F6:** Outside falling, agitated markets the same graded rebound is weaker. The top quartile of scaled falls earns +0.89 % next day (t 1.94, 480 cases), against +2.18 % inside the regime.
- **F7:** The explore half is not the whole story. Step 5's measure on all windows gives a forecast-weighted +0.16 % with t 0.70 over 1187 cases, and an unusual move of +0.06 % (t 0.25). The explore half's rebound is therefore much stronger than in the windows it does not show, where it may fade. By coin it is positive on all five coins at one day (+0.48 % on XMR to +2.25 % on ZEC).

## Ideas
- `051-02.c1_wide-violent-fall-rebounds` (from F2, F3, F5, F6): In a falling, agitated market, after a down day whose high-low range is wide against the coin's 30-day average daily range, the coin rises over the next day, and the rise is larger the larger that day's fall times its range, both in units of the coin's 30-day average daily high-low range.
- `051-02.c2_scaled-fall-two-day-rebound` (from F2, F4, F7): In a falling, agitated market, after a down day a coin rises over the next two days, and the rise is larger the larger that day's fall is in units of the coin's 30-day average daily high-low range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
