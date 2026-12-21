---
line: 7.g patterns
backtest: 133-03.g1_crowd-selloff-burst-rebounds_1d
idea tested: 133-03.g1_crowd-selloff-burst-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4318 USD
---
## Findings
- **F1:** The trade count against its own prior 30-day norm grades the next 2 days on its own. On non-overlapping 2-day cases, the slope of the unusual 2-day return on the log count ratio is +0.0152 (t 2.62, 2617 cases, cases of one day together). Every year from 2017 to 2021 has a positive slope (t 1.39, 0.59, 2.12, 0.21, 2.41), and 8 of 9 coins do too (only CRV is negative, t -0.63).
- **F2:** The two ends of the count scale point in opposite directions. In the top count quintile the unusual 2-day move is +1.65 % (t 2.09, 282 days). In the two lowest quintiles it is -1.12 % (t -2.16, 264 days) and -1.43 % (t -2.55, 300 days). Measured against the same weekday's norm, the count still grades the move (slope t 2.33, 3255 cases), so this is not a weekend-volume artefact.
- **F3:** The average trade size adds nothing. By size-ratio quintile alone, the unusual 2-day move stays between -0.34 % and +0.32 % with every |t| under 0.92. This matches step 5's failed slope check: the forecast built from fall × count × size shortfall had a slope of -0.033 against a mean move of +0.93 % (t 3.16).
- **F4:** The count effect is strongest on falls. On down days the slope is +0.0219 (t 3.46, 1303 cases), against +0.0102 (t 1.20, 1314 cases) on up days. Down days in the top count quintile are followed by +2.31 % (t 2.31, 132 days), and down days in the two lowest quintiles by -1.17 % (t -1.97) and -1.65 % (t -2.62).
- **F5:** Small-trade rallies do not reverse, contrary to the brief. Up days in the top count quintile are followed by +1.15 % (t 1.06), and the largest up-day quintile overall by +0.03 % (t 0.06).
- **F6:** The tested book earns its money in agitated markets. On days in a position, the mean book return by the previous day's regime is:

## Ideas
- `133-03.g1.g1_agitated-crowd-selloff-rebound` (from F6, F4): In an agitated market, a coin's one-day fall made on a day when its trade count jumps above its own 30-day norm while its average trade size falls below its norm is followed by a rise over the next 2 days. The bigger the fall in usual moves and the count jump together, the larger the rise.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.g2_busy-down-day-rebound` (from F1, F3, F4): A coin's one-day fall on a day when its number of trades rises above its own 30-day norm is followed by a rise over the next 2 days. The larger the count's excess over its norm, the larger the rise, whatever the average trade size.
- `133-03.g1.g3_trade-count-level-drift` (from F1, F2, F5): The higher a coin's number of trades stands against its own 30-day norm on a day, the higher the coin's return over the next 2 days, and the further it stands below its norm, the lower that return.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
