---
line: 7.c no effect
backtest: 122-03_near-cost-basis-weekly-fall_1d
idea tested: 122-03_near-cost-basis-weekly-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3723 USD
---
## Findings
- **F1:** In falling agitated markets the coins rose rather than kept falling, on the explore windows' non-overlapping grid: the unusual move was +0.43 % over 1 day (t 1.96, 363 cases), +1.29 % over 3 days (t 2.30, 120 cases), +3.63 % over 7 days (t 2.29, 53 cases) and +7.83 % over 14 days (t 1.99, 24 cases). Only 32 % of the 7-day cases ended lower.
- **F2:** The brief's own test fails. The coin was higher, not lower, several days after the next day: the unusual move grows from +0.43 % at 1 day to +3.63 % at 7 days. Step 5's full-data measure agrees, with the short side's unusual move at -0.19 % (t -0.20, 193 days) and a slope t of -0.76 (265 cases).
- **F3:** Nearness to the 60-day VWAP does not grade a fall. The 7-day unusual move was +2.7 % for closes 0 to 6 % below it (6 cases) and +8.9 % above it (t 2.34, 11 cases). Its Spearman correlation with the gap was +0.15 at 7 days (p 0.37) and +0.24 at 3 days (p 0.04), so closes nearer the VWAP rose more, against the idea.
- **F4:** No other recent-bar situation in this regime points down over 3 or 7 days.
- **F5:** The rise was not confined to one coin or period. Its sign was positive in every coin with 7-day cases: ATOM +8.9 %, BTC +1.5 %, XMR +4.3 %, ZEC +4.2 %. It was positive in 2018, 2020 and 2021 (+3.9 %, +7.5 %, +4.8 %) and negative only in 2019 (-1.1 %, 13 cases).
- **F6:** The book confirms there is no short edge to scale up. The per-case total move on the short side was -1.00 %, -3.2 times the 0.31 % cost of a trade. The book's Sharpe was -0.49 and its yearly return -19.7 %.

## Ideas
- No ideas: In falling agitated markets the coins recovered over 1 to 14 days, and none of the measured situations points to a further fall (F1, F2, F4, F5). Nearness to cost basis grades the move upward, not downward (F3), so the theme's short-side effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
