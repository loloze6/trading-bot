---
line: 7.c no effect
backtest: 075-02_falling-calm-down-stretch-falls_1d
idea tested: 075-02_falling-calm-down-stretch-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6492 USD
---
## Findings
- **F1:** Over all windows the test found no effect. The mean short-signed unusual 10-day move after far-below stretches was +0.14 % (t 0.13, 294 cases on 188 days), a strength of only 0.020 of the coin's usual 15.04 % move. The coins' normal drift ran against the short by -0.48 %, so the total move was -0.34 % per case, against a trade cost of 0.32 %. The book had a Sharpe of -0.22 and earned -18 % a year.
- **F2:** In the explore half the same situation looks better but rests on two years. Closes at least 2 usual moves below the 20-day average (first case per 10-day cell) were followed by a short-signed unusual 10-day move of +4.8 % (t 1.89, 45 cases, 33 days; total +1.9 %, strength 0.28). By year it was +7.7 % in 2018 (24 cases) and +3.8 % in 2019 (14), against -7.4 % in 2020 (2) and -2.2 % in 2021 (4). So the full-sample flatness comes from the later and non-2018/19 periods.
- **F3:** The deepest stretches carry least, so the move is not graded by depth:
- **F4:** The fall in falling calm markets does not depend on being below the average. Closes above it were also followed by falls over 10 days: z>0 gave a short-signed unusual move of +3.3 % (t 1.76, 53 cases), and 0<z≤1 gave +3.9 % (t 1.75). This contradicts the brief's upside carry. Across all falling-calm cases, however, the 10-day short-signed unusual move was only +1.8 % (t 0.90, 90 cases) while the total was -1.2 %, so most of the "fall" is the removal of a rising drift.
- **F5:** Over 20 days the below-average fall is larger and clearer:
- **F6:** A different stretch measure is roughly graded. Grouped by the 5-day return divided by the 20-day daily swing, the quartiles of falling-calm cases were followed by short-signed unusual 5-day moves of +3.0 % (most fallen), +1.2 %, +2.6 % and +0.05 % (least fallen), with 39 cases each and Spearman 0.099 (n 156) between the past and forward move.
- **F7:** The book's per-bar gain in a position was positive only in early windows: w8 +0.14 % (122 bars) and w9 +0.27 % (150). It was negative in w12 (-0.12 %, 120), w14 (-1.5 %, 21) and w18 (-0.52 %, 50).

## Ideas
- `075-02.c1_falling-calm-stretch-twenty-day-fall` (from F5, F2, F4): In a falling, calm market, a close stretched below its 20-day average, measured against the coin's usual daily swing, is followed by further fall over the next 20 days, and the further the close below the average, the larger the fall.
- `075-02.c2_falling-calm-five-day-fall-continues` (from F6, F3): In a falling, calm market, the larger a coin's fall over the last 5 days, measured against its usual daily swing, the larger its further fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
