---
line: 7.g patterns
backtest: 104-01.b1.b1_signed-three-day-range-stretch_1d
idea tested: 104-01.b1.b1_signed-three-day-range-stretch
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4257 USD
---
## Findings
- **F1:** In rising agitated markets the 3-day stretch, the brief's own situation, does not grade the next 5 days: on the in-regime grid (358 cases) its quintiles have mean excess 5-day returns of +0.24 %, +0.05 %, +1.98 %, -1.24 % and +1.80 %, the widest-against-narrowest Welch t is 0.67, and its slope t averages only 0.31 over the five grid offsets (from -0.42 to 0.93).
- **F2:** The single-day range does no better: stretch1 quintiles run from +0.81 % (narrowest) to -0.51 % (widest), with a widest-against-narrowest Welch t of -0.50, so the stretch over several days adds nothing a single day lacks.
- **F3:** The width also fails to grade once the direction of the stretch is fixed: up-closed stretches earn +1.37 %, +1.61 % and +1.54 % excess over 5 days by stretch tercile (about 54 cases each), while down-closed stretches earn +0.92 %, -3.17 % and +0.58 %. The sign of the 3-day close carries what the book earns, not the width.
- **F4:** The book's in-regime edge matches that sign condition: next-day coin returns average +0.50 % on the 1,420 in-regime days with a long position, against -0.12 % on the 402 flat days. On the grid, the 3-day return's bottom two quintiles have excess 5-day returns of -2.01 % and -3.01 % (t -1.19 and -1.99), but its slope t averages only 0.40 over the five offsets.
- **F5:** The strongest other angle, the close's place in its 20-day range, is not stable enough to count:
- **F6:** No other angle stood out beyond chance across about ten features and five grid offsets:

## Ideas
- No ideas: The brief's own width effect is not graded in the bars (F1–F3), and what the book earns rests on the 3-day close sign and on nearness to the 20-day high. These are weak across grid offsets (F4–F5), and the nearness to the high is already held in rising agitated long. Nothing else among the roughly ten angles checked over five offsets (stretch, single-day range, location in the 3-day and 20-day ranges, 3-day and 20-day returns, one-day return, volatility ratio, weekday, signed stretch) stands out from chance (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
