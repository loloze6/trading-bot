---
line: 7.c no effect
backtest: 103-01.g2.d1.e2_widened-down-day-lift_1d
idea tested: 103-01.g2.d1.e2_widened-down-day-lift
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4475 USD
---
## Findings
- **F1:** In choppy calm bars on the 2-day grid, a down-closing day was followed by a 2-day excess return over holding of +1.58 % when its range was in the wide half against the 20-day average (45 cases), against −0.39 % after a narrow down day (37 cases), −1.51 % after a wide up day (45 cases) and −1.89 % after a narrow up day (53 cases).
- **F2:** The market's own drift in choppy calm runs the other way from the brief's "rise": the mean 2-day excess return over all cases is −0.62 % (t −1.27, 180 cases), and after up-closing days it is −1.71 % (t −2.68, 98 cases); at 5 and 10 days it is −1.69 % (72 cases) and −2.74 % (35 cases).
- **F3:** On all choppy calm days, the size of the day's close-below-open drop measured against the coin's 20-day average range grades the 2-day excess return. By tercile it is −1.37 %, −1.30 % and +0.82 % (Spearman 0.171, top minus bottom t 1.96, 180 cases), with a day-clustered rank-score t of 1.86.
- **F4:** That grading by the drop is stronger on wide days: inside the wide half of day ranges the drop terciles give −1.36 %, −1.45 % and +2.92 % (Spearman 0.222, t 2.45, day-clustered t 1.88, 90 cases). Inside the narrow half it is flat: −0.94 %, −2.40 %, −0.48 % (t 0.28).
- **F5:** The tested measure, the 3-day widening on down days, grades the 2-day return in my grid: terciles −1.19 %, +0.73 %, +2.47 % (t 2.01, 82 cases). The backtest's standardised forecast still gave a main t of only 0.79 and an upper-minus-lower difference of −0.62 %. The single-day range on down days gives a similar grading: −1.29 %, +1.16 %, +2.16 % (t 1.87).
- **F6:** The effect is concentrated in time and horizon:
- **F7:** Where on the day's range the close lands points the same way: a close in the top third of the day's range is followed by −3.02 % over 2 days, and a close in the bottom third by +0.72 % (t −3.06, day-clustered −2.16, 180 cases). Most of this separation is the fall after high closes, not a rise after low ones.

## Ideas
- `103-01.g2.d1.e2.c1_calm-chop-deep-drop-lift` (from F1, F3, F4, F6): In a choppy, calm market, the further a day closed below its open, measured against the coin's average daily high-to-low range of the past 20 days, the larger its rise over the next 2 days, more so the wider that day's own range.
- `103-01.g2.d1.e2.c2_wide-single-down-day-lift` (from F1, F5, F6): In a choppy, calm market, after a day that closed below its open, the wider that day's own high-to-low range against the coin's average daily range of the past 20 days, the larger its rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
