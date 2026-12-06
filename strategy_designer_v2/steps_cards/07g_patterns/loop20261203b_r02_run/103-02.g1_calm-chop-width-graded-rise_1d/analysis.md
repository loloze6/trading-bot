---
line: 7.g patterns
backtest: 103-02.g1_calm-chop-width-graded-rise_1d
idea tested: 103-02.g1_calm-chop-width-graded-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6229 USD
---
## Findings
- **F1:** In choppy calm bars of the explore half, the 5-day excess return rises with the day's width, but the move sits in the narrow days rather than the wide ones: width quintiles 1 and 2 give -3.68 % (t -1.78) and -4.56 % (t -1.94), while quintiles 4 and 5 give only +2.24 % (t 1.01) and +0.92 % (t 0.91), on 88 cases over 57 days (pooled slope 0.035, day-clustered t 2.15).
- **F2:** The width slope is the same sign but weaker at every other horizon: t 1.72 at 1 day (451 cases, 291 days), 1.61 at 3 days (146 cases), 0.65 at 10 days (46 cases), 1.55 at 20 days (24 cases). No horizon carries a stronger graded effect than the tested 5 days.
- **F3:** At 10 days the widest tercile only matches the coin's drift (excess +0.07 %, total +3.11 %, 16 cases), while the narrowest tercile falls (excess -9.41 %, total -6.81 %, 15 cases). The long side gains nothing beyond drift after wide days.
- **F4:** The day's direction and close location add nothing to width. The slopes on the day's return are t -0.67 at 1 day and -0.48 at 3 days, on close location t 0.34 and 0.35, and on width × close location t -0.35 and 0.40. At 5 days, wide down days (+1.98 %, 17 cases) and wide up days (+0.86 %, 13 cases) are both above narrow down days (-4.64 %, 19 cases).
- **F5:** Choppy calm periods themselves trail the coins' normal drift: the 5-day excess return on regime grid cases averages -1.02 % (total +0.39 %, against +1.38 % for all grid cases). The idea's measured size is negative as well (unusual move -0.28 %, t -0.48, 335 days), and its total move of +0.26 % is 0.7 times the 0.35 % cost of a trade.
- **F6:** Inside the regime the book's held days earn more than its flat days: the next-day coin return is +0.226 % on 464 coin-days in a position and -0.478 % on 89 flat coin-days. The book's largest gains follow wider days than its largest losses (mean width 0.97 against 0.48).
- **F7:** Other angles show isolated cells, not graded patterns, among roughly 15 variables tested:
- **F8:** No other angle carried a usable slope at 5 days: volume ratio, 20-day volatility, 5-day and 20-day past return, and weekday next-day returns all had every bucket |t| < 2. The results also split widely by coin (-2.43 % for XMR to +0.31 % for ZEC) and by year (-7.53 % in 2018 to +3.77 % in 2020) on small counts.

## Ideas
- No ideas: Across the angles examined, nothing stands out beyond chance except the tested width effect. That effect sits in narrow days falling, not in wide days rising above drift (F1, F3). Its long-side move does not exceed drift or the 0.35 % trade cost at any horizon measured (F2, F5), so no long, choppy-calm idea with a larger move is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
