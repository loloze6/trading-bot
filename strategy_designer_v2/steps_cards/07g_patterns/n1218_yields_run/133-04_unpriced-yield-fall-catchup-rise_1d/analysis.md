---
line: 7.g patterns
backtest: 133-04_unpriced-yield-fall-catchup-rise_1d
idea tested: 133-04_unpriced-yield-fall-catchup-rise
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4077 USD
---
## Findings
- **F1:** The 2-year yield's 20-day change does not grade the coins' next 20 days. Across all 374 non-overlapping cases on 90 days, the day-clustered slope of the excess return on the yield change is -0.055 (t -0.31). The quintiles show no order: the largest-fall quintile has -2.1 % (t -0.28) and the largest-rise quintile -9.1 % (t -1.48), while the middle quintile has +9.7 %.
- **F2:** The coins had not already priced the yield change in. The coin's own past 20-day return and the 20-day yield change have a Spearman correlation of 0.006 (0.003 in calm regimes). So there is no move that comes first and then lags, and nothing for the idea's "not yet risen" condition to select.
- **F3:** The book's long positions did slightly worse than flat periods, and the book roughly matches holding. Grid cases in a position had a mean excess of -4.3 % (t -1.02, 162 cases on 55 days) against +3.3 % when flat. The book's daily mean was 0.10 % against holding's 0.38 %, with a correlation of 0.61.
- **F4:** Calm regimes ended below the coin's drift, but not in step with the yield. Excess returns were -13.5 % in choppy calm (t -2.65, 27 cases on 18 days) and -10.7 % in falling calm (t -2.67, 51 cases on 23 days). Yet all three yield-change terciles in calm were negative (-9.0 %, -7.0 %, -9.7 %), and the calm slope on the yield change was +0.076 (t 0.25). The standardised yield change gave -0.049 (t -1.66, 45 cases).
- **F5:** Other angles stood no further out than chance among the roughly 50 cells looked at:

## Ideas
- No ideas: The yield signal grades nothing in either direction and the coins show no lagged response to it (F1, F2). The only cells near |t| 2.7 are a calm-regime shortfall that does not vary with the yield, or with anything else we measured that could grade it (F4). Falling calm short is already held by 8 strategies on the map. Across the many angles examined, no pattern is distinct enough to write as a graded idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
