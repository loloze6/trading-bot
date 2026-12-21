---
line: 7.c no effect
backtest: 133-01_feeble-rebound-after-sharp-drop_1d
idea tested: 133-01_feeble-rebound-after-sharp-drop
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5681 USD
---
## Findings
- **F1:** In rising, agitated markets, sharp one-day falls (at least 1.5 usual moves) did not lead to a further decline; the coin rose instead. Over 5 days the move above its normal drift was +3.30 % (t 1.09, 29 cases on 24 days, strength +0.28). Over 10 days it was +8.66 % (t 2.27, strength +0.46). In the step-5 cases the short side's unusual move was +0.31 % (t 0.20, 34 days), meaning the coin rose slightly against the short.
- **F2:** In rising, agitated markets the feeble rebounds also went up, not down. Where less than half the fall was recovered two days later, the coin beat its drift by +5.31 % over 5 days (t 1.23, 18 cases on 15 days) and by +7.47 % over 10 days (t 1.86). Strong rebounds gained only +0.19 % over 5 days (t 0.05, 11 cases) and +10.50 % over 10 days (t 1.37).
- **F3:** Inside rising, agitated markets the grading runs against the idea. The slope of the 5-day strength on the recovered share is -0.40 over all 29 cases and -1.04 within the feeble rebounds: the weaker the recovery, the larger the rise that follows. The fall's own size does not grade the move (correlation of the fall's usual moves with the 5-day strength +0.04).
- **F4:** The decline after a feeble rebound that the brief describes does appear, but only outside its regime. After weak rebounds in choppy calm markets the coin fell -3.15 % below drift over 5 days (t -3.83, 36 cases on 28 days). In falling calm markets it fell -3.24 % (t -2.06, 53 cases on 39 days). Across non-rising trends, weak rebounds fell -4.0 % (choppy, t -1.46) and -3.3 % (falling, t -1.80), against about +1.3 % and -0.9 % after strong rebounds.
- **F5:** The rising, agitated sample is thin and concentrated. With the plan's 2-move fall there were only 10 cases on 9 days, from 5 coins, almost all in 2020 and 2021. The plan's test therefore met its 30-case minimum (34 case days) only narrowly. Its 5-day horizon misses most of the move, which shows over 10 days (F1).
- **F6:** Over 10 days the rise after sharp falls in rising, agitated markets (+8.66 %, F1) is about 28 times the 0.31 % cost of a trade. The 5-day short's total move (-0.31 %) was negative, -1.0 times the cost.

## Ideas
- `133-01.c1_feeble-rebound-catches-up` (from F1, F2, F3, F6): In a rising, agitated market, after a sharp one-day fall, the smaller the share of that fall the coin has recovered by the close two days later, the more the coin rises over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
