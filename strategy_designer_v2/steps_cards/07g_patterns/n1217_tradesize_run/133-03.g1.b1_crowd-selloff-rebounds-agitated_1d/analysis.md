---
line: 7.g patterns
backtest: 133-03.g1.b1_crowd-selloff-rebounds-agitated_1d
idea tested: 133-03.g1.b1_crowd-selloff-rebounds-agitated
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4096 USD
---
## Findings
- **F1:** On down days (all regimes, 2-day grid, 782 cases), the next-2-day unusual move rises with the day's trade-count ratio to its prior 30-day mean: the top count quintile (mean ratio 2.13) gains +2.32 % (day-pooled t 2.06, 157 cases on 97 days), while the second quintile (ratio 0.55) loses -1.42 % (t -2.22). The least-squares slope of the move on the count ratio is +0.020 per unit (t 5.11).
- **F2:** The average trade size adds nothing once the count is known. In a joint regression of the down-day 2-day move on count ratio, size ratio and the fall in usual moves, the count keeps its weight (+0.0199, t 3.71) while the size ratio does not (+0.00008, t 0.01) and neither does the fall's depth (-0.0023, t -0.40). Alone, the size ratio's slope is t 0.46, and on down days the size quartiles span only +0.18 % to +0.73 % (all t < 1.3).
- **F3:** The tested forecast's own grading fails while the plain count jump holds. The step-5 slope of the move on the forecast size is negative (-0.00106). In the joint score fall × count excess × size shortfall, the slope weakens to t 1.40, against t 2.22 for fall × count excess and t 5.11 for the count ratio alone.
- **F4:** The count effect points the same way across coins and in three of four years. Top-two count-quintile down days gain +0.88 % to +2.78 % on each of the five coins (BCH 86, XRP 89, ZEC 111, DOGE 16, TRX 11 cases). By year they gain +0.61 % (2019), +1.61 % (2020) and +3.17 % (2021), but lose -1.18 % in 2018 (25 cases).
- **F5:** The rebound after high-count down days is not confined to agitated markets.
- **F6:** Down-day volume against its 30-day norm grades the same way, from -0.69 % in the lowest quintile to +3.03 % in the top quintile (t 2.71, 157 cases; slope t 3.63). The trade count carries it more strongly in the joint fit (F2).
- **F7:** The mirror case does not hold. Up days with a trade-count jump show no continuation and no reversal: every count quintile is between -0.92 % and +0.47 % over 2 days, all |t| < 1.3.
- **F8:** Other angles I looked at gave nothing that clears the many-angles bar: weekday (Saturday +1.01 %, t 2.01, alone among 7), 5-day moves by agitation or volatility tercile (all |t| < 1.7), and trend × agitation regimes (all |t| < 1.7).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.b1.g1_crowded-fall-count-graded-rebound` (from F1, F2, F3, F4, F5): A coin's one-day fall made on a day when its number of trades rises above its own 30-day norm is followed by a rise over the next 2 days. The more the trade count exceeds its norm on the falling day, the larger the rise.
- `133-03.g1.b1.g2_calm-crowded-fall-rebound` (from F1, F2, F5): A coin's one-day fall made on a day when its number of trades rises above its own 30-day norm is followed by a rise over the next 2 days in a calm market. The more the trade count exceeds its norm, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
