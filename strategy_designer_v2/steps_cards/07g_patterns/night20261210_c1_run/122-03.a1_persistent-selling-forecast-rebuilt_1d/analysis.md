---
line: 7.g patterns
backtest: 122-03.a1_persistent-selling-forecast-rebuilt_1d
idea tested: 122-03.a1_persistent-selling-forecast-rebuilt
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4350 USD
---
## Findings
- **F1:** The book never traded, so it says nothing about the market. On all 12,662 bars the forecast and the position were 0 (non-zero share 0.0 and 0.0). This happened even though the regime detector sent every one of the 4,079 falling bars to the active `unknown` slot. Step 5 found 0 cases for the same reason. This is a build or recording failure of the forecast, not a reading of the idea.
- **F2:** The 10-day continuation the theme claims is present in falling calm. On the non-overlapping 10-day grid, the mean move after removing the coin's normal drift was -3.8 % (t -2.34, 167 cases on 62 days, strength -0.18 of a usual move). Falling with an unsettled agitation was close behind at -3.4 % (t -1.32, 87 cases on 56 days). Either size is more than ten times the 0.26 % cost of a trade.
- **F3:** In falling agitated the sign turns. The unusual 10-day move was +4.9 % (t +1.42, 78 cases on 27 days). There, a larger share of down days in the past 20 days was followed by a higher return (Spearman +0.26, p 0.02), which is a rebound and the opposite of the tested idea. In falling calm the same correlation was -0.08 (p 0.31), on the idea's side but not distinct from zero.
- **F4:** Across all falling bars the share of down days shows no gradient. Every bin from 40 % to 70 % down days had a mean unusual move between -0.9 % and -2.4 %, with t no larger in size than 1.33. The 20-day return quintiles were not graded either: the extreme quintiles were +1.3 % and -1.9 %, and the middle ones were -3.5 % to -3.7 % (t about -1.9).
- **F5:** Other patterns do not stand out after about 30 angles looked at:

## Ideas
- `122-03.a1.g1_calm-falling-persistent-selling` (from F1, F2, F3, F4): In a falling, calm market, the larger the share of down days in a coin's past 20 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
