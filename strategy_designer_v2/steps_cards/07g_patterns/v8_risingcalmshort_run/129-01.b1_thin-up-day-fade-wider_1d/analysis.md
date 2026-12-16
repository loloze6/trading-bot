---
line: 7.g patterns
backtest: 129-01.b1_thin-up-day-fade-wider_1d
idea tested: 129-01.b1_thin-up-day-fade-wider
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4109 USD
---
## Findings
- **F1:** On the rising calm 5-day grid of the explore windows, the short side earns nothing on average: 208 cases on 119 days, a drift-adjusted short return of -0.32 % with t -0.33. Being short in this regime has no edge by default.
- **F2:** Ranked by how large the day's move is against its 20-day swing, the top fifth of days (z1 0.65 to 3.88) is followed by a short loss of -6.03 % (t -2.01, 34 cases, 28 days), with a slope t of -3.46 across 171 cases. A strong up day in a calm uptrend keeps rising, which is the long continuation the regime map already holds 27 times.
- **F3:** Among up days only, ranked by volume against the 30-day mean, the gradation runs the brief's way (slope t -1.91, 86 cases): heavier days lose the short more (top fifth -8.51 %, t -1.31). But the lightest fifth earns only +0.34 % short (t 0.18, 18 cases). Light up days stall rather than fall, so the brief's gradation comes from heavy days rising, not thin days falling.
- **F4:** Closes near the 20-day high are followed by short losses: the two top fifths show -3.25 % (t -2.30) and -5.18 % (t -1.94). Again the long side, already held (nearness to high, 034-01, 110-03.e2.e1).
- **F5:** The best short-side cells are small and lone: closes deepest below the 60-day high give +3.49 % short (t 2.24, 22 cases, 17 days), but that variable's slope t is only -1.76. The lowest fifth of day moves gives +1.38 % (t 1.05). Neither stands out among the roughly 80 cells looked at.
- **F6:** The short result is not stable across subsets. By coin it ranges from ADA +6.25 % (t 3.58, 15 cases) to ZEC -4.90 % (t -1.34). By year it ranges from 2021 +2.58 % (t 1.09) to 2020 -2.08 % (t -1.27). No weekday reaches |t| 2: the best is Tuesday at +2.72 %, t 1.07, and the worst Saturday at -4.27 %, t -1.84.

## Ideas
- No ideas: I looked at move size, 5- and 20-day stretch, distance to the 20- and 60-day highs, close location, day width, volume, swing level, up-streaks, weekday, coin and year. Across these, every pattern that stands out in rising calm markets points to the long side, which the map already holds (F2, F4). No short-side pattern clears chance given the number of angles (F1, F3, F5, F6). The brief's thin up days stall rather than fall, so its effect is not in these data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
