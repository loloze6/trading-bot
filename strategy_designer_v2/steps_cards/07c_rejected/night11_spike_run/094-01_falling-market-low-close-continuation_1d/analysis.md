---
line: 7.c no effect
backtest: 094-01_falling-market-low-close-continuation_1d
idea tested: 094-01_falling-market-low-close-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4278 USD
---
## Findings
- **F1:** The claimed continuation is absent: in falling coins (60-day return below -10 %), down days closing in the lower half of their range were followed over the next 3 days by an unusual move of -0.07 % on the long side (t -0.12, 821 non-overlapping cases on 402 days). Only 46.6 % of them fell, and the total move was +0.50 %, a slight rise, not a fall.
- **F2:** The grading runs the wrong way at the extreme, so a close at the very low marks a turn. Down days closing in the bottom eighth of their range (nearness 0.87 to 1) rose +1.67 % over 3 days above the coin's drift (t 1.55, 204 cases, 126 days), and only 35.9 % of them fell. Days at nearness 0.62 to 0.75 drifted -1.59 % (t -1.95, 216 cases).
- **F3:** Where the strategy actually entered short, the market did the opposite of the bet. On the bars where the forecast pushed it into a new short, the coin then rose above its drift by +0.94 % over 1 day (t 2.08, 246 days), +1.49 % over 3 days (t 2.26, 243 days) and +1.59 % over 5 days (t 1.68, 226 days). Under 40 % of those entries were followed by a 3-day fall.
- **F4:** A low close is not worse than a high close in a falling month. Falling down days closing in the upper half of their range moved +0.73 % over 3 days (t 0.90, 286 cases). Low-close down days in coins not falling moved +0.68 % (t 1.20, 1215 cases). Neither differs from the falling low-close cases' -0.07 %.
- **F5:** The rebound grows with the depth of the recent fall. Among falling low-close down days, the third with the deepest 20-day fall rose +1.45 % over 3 days above drift (t 1.30, 250 cases). The middle third fell -1.84 % (t -2.23, 242 cases).
- **F6:** The result swings by period and has no stable sign. By year, 2020 rose +2.40 % (t 2.24, 103 cases) and 2018 fell -1.75 % (t -1.77, 246 cases). By coin, no coin's t reaches 2 (DOGE -3.66 %, t -1.92; GRT +2.74 %, t 1.34).
- **F7:** The longer horizon is no better. Over 10 days the falling low-close cases moved +1.15 % above drift (t 0.56, 334 cases), and the rank correlation of nearness to the low with the 10-day move was +0.20, meaning nearer the low tends to rise more.

## Ideas
- `094-01.c1_falling-market-low-close-rebound` (from F2, F3, F7): In a falling market, a down day that closes at its low is followed by a rise over the next 3 days. The nearer the close sits to the day's low within its high-low range, the larger that rise.
- `094-01.c2_deep-fall-low-close-rebound` (from F5, F2, F3): In a falling market, a down day closing near its low is followed by a rise over the next 3 days. The deeper the coin's 20-day fall before that day, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
