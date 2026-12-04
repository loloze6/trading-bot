---
line: 7.b inconclusive
backtest: 106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d
idea tested: 106-01.b2.g2.d2.d1_outsized-fall-short-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3794 USD
---
## Findings
- **F1:** The test's own measure is on the predicted side and only just short of the bar: the slope is +0.00153 per forecast unit with a day-clustered t of 1.96 (2 needed), on 515 cases over 377 days, and the mean unusual move is +0.18 % (passed).
- **F2:** Rebuilt the plan's way on the explore half (windows w1–w18; signals with forecast ≥ 2, first per 3-day cell, choppy agitated days only), the slope is clearly positive: +0.0040 with t 2.85 on 173 cases over 126 days. The test's t falls to 1.96 on the full data, so the later windows are weaker or noisier, not opposite.
- **F3:** The effect is graded as the idea says. On the 3-day horizon, the unusual move rises across forecast terciles: −1.18 % (mean forecast 4.0, 58 cases), +1.23 % (9.3, 57 cases), +4.14 % (17.6, 58 cases).
- **F4:** The grading holds at every nearby horizon, which points to a real effect that is too small for this data, not a wrong horizon. The slope t is 2.78 at 1 day (258 cases), 3.23 at 2 days (213), 2.85 at 3 days (173), 2.30 at 5 days (135) and 1.91 at 7 days (101). The slope grows from 0.0029 to 0.0053 as the horizon lengthens.
- **F5:** The effect is broad but thin.
- **F6:** Grading the raw scaled fall on the plain 3-day grid of down days in the regime gives the same sign but too few cases to read. The slope t is 1.57 on 80 cases, and the fall-size quartiles are not monotonic (+0.91 %, −1.89 %, +3.07 %, +0.80 %, 20 cases each). The signal grid in F2 is the more powerful reading, and it is also the plan's.
- **F7:** The idea's size is too small to trade on its own move. The mean unusual move is +0.18 % per case (t 0.38, strength 0.022 of a usual 8.56 % 3-day move), only 0.6× the 0.30 % cost of a trade. The total move is +0.73 %, or 2.5× the cost. The book's Sharpe of 0.98 trails holding's by 0.15. What the test does show is the ordering: the strongest falls (top tercile, +4.14 %, F3) are the cases that would cover the cost.

## Ideas
- `106-01.b2.g2.d2.d1.b1_outsized-fall-rebound-more-coins` (from F1, F2, F3, F4, F5): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
