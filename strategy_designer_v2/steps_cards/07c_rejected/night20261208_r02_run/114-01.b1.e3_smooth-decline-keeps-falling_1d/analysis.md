---
line: 7.c no effect
backtest: 114-01.b1.e3_smooth-decline-keeps-falling_1d
idea tested: 114-01.b1.e3_smooth-decline-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3992 USD
---
## Findings
- **F1:** The tested slope is absent because, among falling coins at 14 days, smoothness adds nothing beyond the size of the fall: regressing the excess return on the 28-day return and the efficiency ratio gives an efficiency t of -0.11 (303 grid cases). The smoothest third of falls averaged -2.6 % excess (t -1.25) and the jumpiest third +1.6 % (t 0.63), both within noise.
- **F2:** In a choppy market, falls continue: grid bars with a 28-day loss averaged -5.3 % excess over the next 14 days (t -2.82, 81 cases). Rises there did not (+1.6 %, t 0.38, 57 cases), and falls in a falling market did not either (+1.2 %, t 0.65, 130 cases).
- **F3:** The choppy continuation is graded by the size of the fall, not by its smoothness. The deepest third of 28-day falls lost -11.4 % excess (t -3.24) against -1.6 % and -2.9 % for the other two. The efficiency terciles were not monotonic (-6.7 %, +0.2 %, -9.3 %).
- **F4:** The choppy fall effect is broad. It holds without DOGE (-5.1 %, t -2.63, 77 cases), 10 of the 11 coins with cases there are negative, and it shows in both calm (-4.5 %) and agitated (-5.5 %) choppy periods.
- **F5:** In a falling market, size and smoothness act in opposite directions, which cancels them out in the tested product. In the joint regression on falling coins, the 28-day return has a negative coefficient: deeper falls are followed by excess rises (t -2.24 at 14 days, 130 cases; t -3.07 at 7 days). The efficiency ratio's coefficient is also negative, so smoother falls of the same size keep falling (t -2.34 at 14 days; -2.42 at 28 days, 62 cases; -2.20 at 7 days, 285 cases).
- **F6:** Over 7 days, both sides of the 28-day direction carry on in choppy and rising markets. The excess return signed by the 28-day direction is +2.67 % in choppy markets (t 2.94, 287 cases) and +2.73 % in rising ones (t 2.29, 543 cases), against -0.12 % in falling markets (t -0.17, 417 cases).

## Ideas
- `114-01.b1.e3.c1_choppy-fall-keeps-falling` (from F2, F3, F4): In a choppy market, the more a coin has fallen over the past 28 days, the more it keeps falling over the next 14 days.
- `114-01.b1.e3.c2_smooth-slide-in-bear-continues` (from F1, F5): In a falling market, the more smoothly a coin fell over the past 28 days (its net 28-day loss being a larger share of the sum of its daily moves), the more it keeps falling over the next 14 days.
- `114-01.b1.e3.c3_choppy-four-week-direction-carries` (from F6, F2): In a choppy market, a coin's 28-day move carries on over the next 7 days, the more so the larger that move was: a rise after a rise and a fall after a fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
