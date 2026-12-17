---
line: 7.g patterns
backtest: 133-03.g1.g2_calm-day-turn-move-reverses_1h
idea tested: 133-03.g1.g2_calm-day-turn-move-reverses
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4564 USD
---
## Findings
- **F1:** Across the explore windows, the 1-hour return of the bar closing at 21:00 UTC is the strongest hourly pattern: +12.24 bp, t 3.33 with day-clustered errors over 1,581 days. It holds on every coin (+6.96 bp on TRX to +17.77 bp on DOGE) and in four of five years (2018 +4.94, 2019 +8.72, 2020 +10.01, 2021 +18.36; 2017 -6.38). This t still stands out after looking at all 24 hours (Bonferroni about p 0.02).
- **F2:** The 21:00 UTC rise is graded on the coin's prior 24-hour move, from +21.22 bp after the bottom quintile (the largest falls) to +8.31 bp after the top quintile, over about 1,013 cases per quintile. But even its largest cases are below the 31 bp a trade costs.
- **F3:** In calm markets, the four hours ending at 00:00 UTC are followed by a reversal over the next 8 hours. Measured raw (sign of the move scaled by the usual four-hour move), the reversal is 22.15 bp, t 2.79 over 2,170 cases, and 71.59 bp, t 2.83 over 408 cases when the move exceeds 1.5 usual moves. In agitated markets it is 9.83 bp, t 0.71, and -23.18 bp on large moves. The tested standardised book measured only +0.05 % per case (t 1.23), against a cost of 0.31 %.
- **F4:** The calm reversal is not linear; it sits at the extremes and differs by side:
- **F5:** By regime, the 00:00 calm reversal is strongest in falling calm: 30.02 bp, t 3.08 over 887 cases, against 20.34 bp (t 1.32) in rising calm and 14.01 bp (t 1.07) in choppy calm. In falling calm, the bottom quintile rises +43.21 bp over 8 hours and +84.89 bp over 24 hours (173 cases), while every other quintile is followed by falls (-13.83 to -46.19 bp over 24 hours).
- **F6:** The 00:00 calm reversal is positive in 11 of 13 explore windows. The two exceptions are w15 (-47.3 bp, 67 cases) and w16 (4 cases). It weakens year after year, from 74.46 bp in 2017 to 8.38 bp in 2021.
- **F7:** Hours 2:00 and 3:00 UTC, the start of the quiet hours (relative volume 0.87 to 0.97), fall on average: -4.51 bp (t 2.63) and -6.78 bp (t -4.00 per bar; -2.74 by day). This drift is part of the negative 8-hour returns that follow the middle quintiles at 00:00 (-8.23 to -14.37 bp).

## Ideas
- `133-03.g1.g2.g1_calm-day-turn-fall-rebounds` (from F3, F4, F6): In a calm market, the larger a coin's fall over the four hours ending at the turn of the UTC day, compared with its usual four-hour move, the larger its rise over the next 24 hours.
- `133-03.g1.g2.g2_falling-calm-day-turn-rebound` (from F4, F5): In a falling, calm market, the larger a coin's fall over the four hours ending at the turn of the UTC day, compared with its usual four-hour move, the larger its rise over the next 24 hours.
- `133-03.g1.g2.g3_post-fall-21h-utc-lift` (from F1, F2): The larger a coin's fall over the past 24 hours, the larger its rise over the hour that ends at 21:00 UTC.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
