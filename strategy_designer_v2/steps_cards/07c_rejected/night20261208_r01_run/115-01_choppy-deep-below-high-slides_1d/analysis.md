---
line: 7.c no effect
backtest: 115-01_choppy-deep-below-high-slides_1d
idea tested: 115-01_choppy-deep-below-high-slides
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6860 USD
---
## Findings
- **F1:** The test found no effect where the plan looked. In the deepest fifth of the standardised forecast, the short-direction excess over the coin's drift was +0.88 % with t 0.48 (121 cases on 59 days). The deepest fifth did worse than the shallower half by 0.18 points. The unusual move per case was -0.67 % (t -0.77, 310 days), so after the signals the coins rose 2.16 % in total. The book lost money: Sharpe -0.74, 499 trades with mean gain -4.88 % and only 35.9 % winners.
- **F2:** The raw depth, measured in percent under the 30-day closing high, does order the 10-day return in a choppy market. Spearman rho between depth and excess return is 0.188 (p 0.006, 217 non-overlapping cases), so deeper closes do worse. By quintile, the three deeper fifths return -4.9 %, -5.4 % and -4.2 % against drift (t -1.33, -1.87, -1.25). The two nearest fifths return +2.2 % and -1.3 %.
- **F3:** The fall is not concentrated at the deepest distances, so the plan's steep cube at the deep end bet on the wrong part.
- **F4:** Standardising the depth over its own 60 days (as the plan did) blurs the signal.
- **F5:** The fall in the second-deepest raw quartile holds across agitation states: calm -9.6 % (t -4.57, 50 days), agitated -4.6 % (t -3.34, 51 days), unknown -5.0 % (t -2.47, 51 days). So the effect is not confined to one agitation.
- **F6:** The brief's contrast with falling markets holds: there, depth does not order the 10-day return (Spearman rho 0.05, p 0.38, 282 cases). The same gradient also appears in rising markets (rho 0.17 at 10 days, p 0.0008), which is off the theme.

## Ideas
- `115-01.c1_choppy-raw-depth-slides` (from F2, F3, F4, F5, F6): In a choppy market, the further a coin's close sits below its highest close of the past 30 days, measured in percent of that high, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
