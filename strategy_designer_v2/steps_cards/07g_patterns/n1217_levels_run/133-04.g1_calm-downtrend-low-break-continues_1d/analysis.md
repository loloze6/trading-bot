---
line: 7.g patterns
backtest: 133-04.g1_calm-downtrend-low-break-continues_1d
idea tested: 133-04.g1_calm-downtrend-low-break-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5815 USD
---
## Findings
- **F1:** The brief's core claim does not show here: across the 12 coins' 2-bar swing lows broken by a close, the move beyond the level over 5 days does not grow with the number of earlier touches within 2 %: +0.33 % for 1 touch (t 0.37, 221 days), +0.36 % for 2 (t 0.27, 100 days) and +1.12 % for 3 or more (t 0.86, 47 days); on swing highs it shrinks instead, +0.56 % (t 0.65), -0.14 % (t -0.14) and -0.19 % (t -0.10).
- **F2:** The depth of a break, scaled by 20-day volatility, does not grade the move that follows: by tercile of depth, breaks below swing lows give +0.17 %, -0.45 % and +0.78 % in the break's direction (t 0.19, -0.37, 0.59), and breaks above swing highs give +0.27 %, +0.61 % and -0.58 % (t 0.29, 0.56, -0.43).
- **F3:** Inside falling calm the tested forecast grades the wrong way: on the 5-day grid, bars with a strongly negative forecast (-21 to -5) are followed by an unusual move of -1.19 % (t -1.10, 98 days), weaker ones (-5 to 0) by -2.30 % (t -2.12, 71 days), and the deepest bin (-21 to -10) by only -0.64 % (t -0.60, 105 cases).
- **F4:** The falling calm regime as a whole drifts below the coins' average over 5 days, with an unusual move of -1.39 % per grid case (281 cases, 136 days), but the day-clustered t is only -1.63; the effect sits in windows w8, w9 and w12 (-4.1 %, -4.1 % and -2.6 %, 179 of 281 cases) and reverses in w13 and w14 (+6.2 %, +3.7 %).
- **F5:** The strongest single cell found among about 18 cells of break direction by regime is a close above a swing high in falling calm, followed by an unusual 5-day move of -2.21 % (74 cases, 58 days, t -2.08). Its mirror, a close below a swing low in falling calm, gives +1.97 % in the break's direction (115 cases, 92 days, t 1.91). Given how many cells were read, neither stands out from chance. The first also repeats the falling calm short "relief fade" family the regime map already holds (074-01.b1.g2, 070-01.b1.b1.b1).
- **F6:** No other angle stood out. Weekday means of the 5-day unusual move run from -1.34 % to +1.87 %, all with |t| < 1.9. Within falling calm, the gap between the top and bottom quintiles stays under 1.5 in |t| for the 1-, 5- and 20-day return, the volatility ratio, the distance to the 90-day low and high, the day's range and the close's position in it.
- **F7:** For any idea along these lines, the size is the barrier: the tested idea's unusual move is +0.29 % per case (0.026 of a usual 5-day move of 11.86 %), against a trade cost of 0.33 %. Even the best cell in F5 (about 2 %, t near 2) would need to hold in the check windows before it covers costs with margin.

## Ideas
- No ideas: Across touch counts, break depth, forecast size, regimes, weekdays and the recent-return, volatility, range and close-position angles, nothing stood out beyond what that many looks produce by chance (the best |t| is about 2.1 in roughly 18 cells), and the one near-significant cell repeats the falling calm short relief-fade family the map already holds; the brief's theme reads as "the theme's effect is not in the data".

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
