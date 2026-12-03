---
line: 7.g patterns
backtest: 097-02_range-widening-precedes-decline_1d
idea tested: 097-02_range-widening-precedes-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3676 USD
---
## Findings
- **F1:** In rising calm markets, sampled on a 5-day grid (181 cases on 106 days, 5 coins), the coins' mean 5-day return above their normal drift is +1.10 % (t 1.37). The short side the brief asks for loses on average in this regime, and the gap cannot be told from 0.
- **F2:** Widening does not grade a fall. The 10-day/90-day widening the strategy uses has a rank correlation of -0.106 (p 0.16) with the excess 5-day return, and its quintiles do not fall in order (+1.69 %, +1.88 %, -0.78 %, +4.03 %, -1.35 %). The top quintile's -1.35 % has t -1.09. A 10-day/30-day widening gives a rank correlation of -0.055 (p 0.51) and a top quintile of -0.12 %.
- **F3:** The strongest of the 12 angles tested is the last day's return. The fifth of cases with the largest one-day fall are followed by -2.82 % excess over 5 days (t -1.91, about 35 cases), and the top-minus-bottom quintile gap has t 2.29. With 12 features read, a t near 2 is what chance alone would give, and every other feature's gap has |t| < 1.75.
- **F4:** No weekday stands out. The mean excess return by weekday ranges from -2.00 % to +5.16 % on 23 to 29 cases each, all with |t| < 1.9.
- **F5:** Stretched coins with widening ranges are no lead either. Coins in the lowest 20-day stretch tercile with the widest ranges show -4.43 % excess, but on 12 cases only. The highest-stretch, widest-range cell, the case the brief's leverage story points to, is +0.82 % on 26 cases.
- **F6:** The book's trades lose on the coins that carry it:

## Ideas
- No ideas: Across the 12 bar features, the weekday, the coin, the year and the stretch-by-widening split, no short-side pattern in rising calm markets stood out from chance. The best one, a large one-day fall continuing (t -1.91), is weaker than what 12 angles produce by luck.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
