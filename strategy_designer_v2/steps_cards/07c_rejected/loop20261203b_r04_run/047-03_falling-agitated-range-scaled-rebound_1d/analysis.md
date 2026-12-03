---
line: 7.c no effect
backtest: 047-03_falling-agitated-range-scaled-rebound_1d
idea tested: 047-03_falling-agitated-range-scaled-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4161 USD
---
## Findings
- **F1:** The test found no effect because it averaged every down day, and most of those cases continued down. In the falling agitated regime, on all three 3-day grids together, the excess 3-day return by quartile of the day's fall in 30-day average ranges was −1.18 % (q1, mean fall 0.07 range, n 36), −0.69 % (q2, 0.20 range, n 36), +1.08 % (q3, 0.42 range, n 35) and +5.76 % (q4, 0.73 range, n 36). The rebound exists only after the larger falls and grows steeply with them; it is diluted by the many small down days in the plan's mean (+0.21 %, t 0.38).
- **F2:** The grading the idea claims is present but depends on which 3-day grid is used. On in-regime down days, the slope of the 3-day excess return on the scaled fall was 0.152 (t 4.06, day-clustered, 42 cases on 22 days) on the plan's grid (offset 0), 0.085 (t 1.53, 56 cases) on offset 1 and 0.013 (t 0.28, 45 cases) on offset 2. The slope on the forecast itself on the plan's grid was 0.0074 (t 3.28).
- **F3:** On the plan's grid the slope on fall size was positive for 4 of 5 coins: BCH 0.17 (t 5.0, 6 cases), LTC 0.22 (t 2.7, 16), XRP 0.21 (t 1.3, 9), ZEC 0.08 (t 2.9, 7). XMR was the exception at −0.07 (t −0.7, 4). The slope was also positive in both halves of the windows: 0.188 (t 1.74) in w≤14 and 0.135 (t 5.95) in w>14. The mean of all down days was negative in the late half (−0.67 %), consistent with F1.
- **F4:** The scaled-fall slope is shorter-lived than 5 days. On the plan's grid it was 0.023 (t 1.70) at 1 day, 0.069 (t 2.38) at 2 days, 0.152 (t 4.08) at 3 days, −0.001 (t −0.01) at 5 days and 0.11 (t 0.52) at 10 days. By bin, falls of 0.25–0.75 range were followed by +1.59 % excess at 1 day (t 1.57) and +3.24 % at 2 days (t 1.66).
- **F5:** The market did not reverse large rises in this regime. The slope of the 3-day excess return on rise size was +0.019 (t 0.81), and rises of 0.25–1.5 range were followed by +1.78 % and +2.94 % excess. The brief's mirror (rises undone) does not hold, which fits a long-only reading.
- **F6:** The rebound after very large falls is not unique to the regime. Outside it, 3-day excess returns were +6.48 % (t 1.80, 14 cases) after falls beyond 1.5 range and +1.15 % (t 0.86, 98) after falls of 0.75–1.5 range. The in-regime gradient (F1) is steeper over a smaller range of falls: the outside-regime slope on fall size is 0.029 (t 1.69).
- **F7:** The step-6 book was profitable on the days of its regime (Sharpe 0.99, Calmar 1.31), even though the verdict was "no effect". Its money comes from the large-fall cases of F1, which are worth several times the 0.33 % trade cost (q4 +5.76 %). The all-down-day average total move of +0.71 % is only 2.2 times that cost.

## Ideas
- `047-03.c1_ranked-fall-rebound-falling-agitated` (from F1, F2, F3, F7): In a falling, agitated market, a down day whose fall is large against the coin's own down days of the past 30 days is followed by a rise over the next 3 days. The higher the day's fall ranks among those past falls, the larger the rise.
- `047-03.c2_two-day-range-scaled-rebound` (from F2, F4): In a falling, agitated market, a down day is followed by a rise over the next 2 days, and the larger the day's fall in units of its 30-day average daily range, the larger that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
