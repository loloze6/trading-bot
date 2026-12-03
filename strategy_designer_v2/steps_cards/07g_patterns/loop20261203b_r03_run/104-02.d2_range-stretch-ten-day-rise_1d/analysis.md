---
line: 7.g patterns
backtest: 104-02.d2_range-stretch-ten-day-rise_1d
idea tested: 104-02.d2_range-stretch-ten-day-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3632 USD
---
## Findings
- **F1:** The tested measure, the 3-day range over the 20-day return volatility, has no graded link to the coin's excess return over any horizon in rising agitated cells, with day-clustered t of -0.79 (1 day, 516 cells), -0.69 (2 days, 258), 0.09 (3 days, 170), 1.34 (5 days, 101) and 0.81 (10 days, 50); this matches step 5's size of -1.37 % per case (t -1.00, 189 days).
- **F2:** The 1-day range over the 20-day volatility looked like it carried a 3-day effect (t 2.12, 170 cells; top tercile +3.6 % against the bottom's -1.2 %, Welch t 2.34), but the same regression on the two shifted 3-day grids gives t -0.39 (168 cells) and -0.75 (172 cells). The pattern belongs to one grid, not to the market.
- **F3:** The 1-day range shows no effect at 1, 2, 5 or 10 days (t -0.42, -0.26, -0.02, -0.19), so the 3-day reading in F2 is isolated across horizons as well as across grids.
- **F4:** The explore half holds rising agitated bars on only three coins (ETH 19 %, XMR 23 %, XRP 19 %; ADA 0 %), giving 57 non-overlapping 10-day cells, and the year split of the 1-day-range reading is uneven (Spearman 0.02 in 2020 on 53 cells, 0.28 in 2021 on 117 cells).
- **F5:** The other angles in rising agitated cells, read without a correction for how many were tried, stand out from chance on none. Close location in the day's range gives t -1.39 at 10 days (57 cells) and t 0.50 at 3 days. The 3-, 10- and 20-day returns, nearness to the 20-day high and the volume surge give Spearman p of 0.16 or more at 3 days. The weekday means of the book's daily return all lie within ±0.13 %.

## Ideas
- No ideas: The only pattern that reached t 2 (the 1-day range before a 3-day rise, F2) changes sign on the two shifted grids and appears at no other horizon (F3). It comes from about 170 cells on three coins (F4), against roughly fifteen angles tried (F5), so no pattern in this backtest can be told apart from chance and none supports an idea in rising agitated markets on the long side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
