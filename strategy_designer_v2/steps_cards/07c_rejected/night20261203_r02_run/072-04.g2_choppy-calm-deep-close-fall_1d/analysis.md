---
line: 7.c no effect
backtest: 072-04.g2_choppy-calm-deep-close-fall_1d
idea tested: 072-04.g2_choppy-calm-deep-close-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4213 USD
---
## Findings
- **F1:** In choppy calm bars, the next 3 days split by depth rather than following a straight line: closes 3 to 5 usual daily moves below the 20-day high fell 2.3 % beyond the coin's drift (t -2.31, 39 cases on 30 days) and closes more than 5 below fell 2.4 % (t -1.49, 25 cases); closes 0.25 to 3 below were flat to slightly up, at -0.1 %, -0.2 % and +0.5 % (t between -0.12 and +0.67, 67 cases); closes at the high fell 1.2 % (t -1.16, 33 cases).
- **F2:** The deepest two fifths of choppy calm closes (mean raw depth -5.9 and -3.7) fell 2.9 % and 2.4 % beyond drift over 3 days (t -2.09 and -2.11, 33 cases each) and 9.0 % over 10 days for the deepest fifth (t -2.48, 10 cases). Those moves are 7 to 8 times the 0.34 % cost of a trade, against the tested book's average unusual move of -0.29 % per case.
- **F3:** The test diluted this. The forecast was standardised over its own past 60 values and was short on 88 % of regime days, shallow closes included. The slope over all cases is weak: 3 days, raw depth 0.0031 (t 1.05, 164 cases) and standardised 0.0009 (t 1.10). Inside the deep part alone (depth below -2) the slope is near zero (t 0.39), so the effect is a step at depth, not a straight line through it.
- **F4:** The fall grows with the horizon. The choppy calm slope on depth rises from t 0.84 at 1 day to 1.05 at 3, 1.41 at 5 (standardised forecast 1.78) and 1.52 at 10 days. Over 5 days, closes 3 to 5 moves below the high fell 6.1 % beyond drift (t -2.65, 18 cases on 14 days) and closes more than 5 below fell 4.2 % (t -1.64, 18 cases).
- **F5:** The effect lives in calm chop only. In choppy agitated bars every depth bin rose over 3 days, by +0.4 % to +2.1 % beyond drift (all t under 1.1), and the slope was flat (t 0.17).
- **F6:** Over 3 days the deep fall (depth below -2) holds on the long-history coins and in most years:
- **F7:** The brief's up-day versus down-day test is not met against the idea. In choppy calm the 1-day slope is positive after both up days (t 1.18, 254 cases) and down days (t 0.23, 233 cases), and the 3-day slope is positive after both (t 0.32 and 1.21).

## Ideas
- `072-04.g2.c1_deep-calm-chop-close-five-days` (from F1, F2, F3, F4, F5): In a choppy, calm market, the further a coin's close sits below its 20-day high, in units of its 20-day daily-return standard deviation, the larger its fall over the next five days, with the fall growing faster than the depth so that the deepest closes carry most of it.
- `072-04.g2.c2_deep-calm-chop-close-ten-days` (from F2, F4, F6): In a choppy, calm market, the further a coin's close sits below its 20-day high, in units of its 20-day daily-return standard deviation, the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
