---
line: 7.g patterns
backtest: 092-01_flat-month-low-breakdown-fall_1d
idea tested: 092-01_flat-month-low-breakdown-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4811 USD
---
## Findings
- **F1:** Among closes in the bottom tenth of the 30-day closing range, the fall over the next 5 days grows as the 30-day return nears zero. Cases were taken one per 5-bar grid cell, 317 in all, with the 30-day return scaled by the coin's usual 30-day move. The unusual move against drift runs from +3.0 % in the deepest-slide fifth (t 0.68, 42 days) through -0.4 %, -0.7 % and -2.1 % to -2.8 % in the flattest fifth (t -1.35, 48 days). The Spearman rank correlation between the 30-day return's distance below zero and the fall is -0.110 (p 0.051).
- **F2:** The same grading is clearer over 10 days than over 5. The Spearman rank correlation is -0.140 (p 0.046, n 203). The second-flattest fifth falls -8.8 % against drift (t -3.74, 33 days) and the flattest fifth -4.8 % (t -1.50, 31 days). The two deepest-slide fifths show about -1 %, with t near -0.2.
- **F3:** Keeping only months with a negative 30-day return, the 5-day unusual move is graded by depth:
- **F4:** The tested book's grading did not pick up F1–F3. Its "flatness" is the 30-day return standardised against its own 60-day rolling mean, not distance from zero. The book has 1407 cases with an unusual move of +0.50 % over 5 days (t 1.04, 663 days), the supporting half-split came back None, and the total move is -0.06 % per case against a 0.37 % cost per trade.
- **F5:** In the flatter half of low closes, heavy volume removes the fall.
- **F6:** The flat-month fall is concentrated in a few places, so it is fragile.
- **F7:** Closes in the top tenth of the 30-day range are followed by an unusual rise of +5.1 % over 5 days (t 1.48, 76 days), except after the most extended months (30-day return above 1.3 usual moves: +0.1 %). This high-close continuation is already held on the map (034-01.b1, 035-01.b1), so it is not a discovery.
- **F8:** No other angle stood out given how many were looked at:

## Ideas
- `092-01.g1_flat-month-low-ten-day-fall` (from F1, F2, F3, F4): When a coin closes near its lowest close of the past 30 days, the closer its 30-day return is to zero, measured against the coin's usual 30-day move, the larger its fall over the next 10 days.
- `092-01.g2_light-volume-flat-month-breakdown` (from F5, F1): When a coin closes near its lowest close of the past 30 days after a flat month, the lighter that day's volume against its 20-day average, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
