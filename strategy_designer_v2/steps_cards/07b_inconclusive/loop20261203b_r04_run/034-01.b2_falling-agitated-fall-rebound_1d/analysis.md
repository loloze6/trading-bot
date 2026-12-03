---
line: 7.b inconclusive
backtest: 034-01.b2_falling-agitated-fall-rebound_1d
idea tested: 034-01.b2_falling-agitated-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3807 USD
---
## Findings
- **F1:** In the explore half, the 1-day effect points the idea's way but is too weak to tell from zero. On falling-agitated fall days, the next-day excess return rises 140 bps per unit of scaled fall, with day-clustered t 0.94 (139 cases, 61 days). On the plan's own forecast the slope t is 0.93 (195 cases, 89 days). This matches step 5's slope t of 1.12 on all windows.
- **F2:** The test measured the idea at a horizon shorter than where it shows. With day-clustered t, the slope on the scaled fall grows with the horizon:
- **F3:** Over 3 days the regain is graded and carried by the deepest falls. The largest fall quintile gains +5.99 % excess over 3 days (+6.05 % over 5), against −0.49 % for the smallest. The middle quintiles are negative (−1.92 %, −0.31 %). The larger half of falls gains +3.44 % (by-day t 2.16) against −1.14 % for the smaller half.
- **F4:** The 3-day slope is positive in every coin and in both years with enough cases.
- **F5:** Over 1 day the move is too small to pay. The total move per case is +0.12 %, 0.4 times the 0.33 % cost of a trade, and the unusual move is +0.02 % (t 0.09). Over 3 days the deepest-fall quintile moves about 6 %, many times that cost.
- **F6:** The regime is rare in this data, so the 1-day test has few independent cases.

## Ideas
- `034-01.b2.b1_falling-agitated-fall-three-day-rebound` (from F2, F3, F4, F5): In a falling, agitated market, the larger a coin's one-day fall measured against its 30-day daily swing, the larger its rise over the next three days.
- `034-01.b2.b2_fall-rebound-more-coins` (from F1, F6): In a falling, agitated market, the larger a coin's one-day fall measured against its 30-day daily swing, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
