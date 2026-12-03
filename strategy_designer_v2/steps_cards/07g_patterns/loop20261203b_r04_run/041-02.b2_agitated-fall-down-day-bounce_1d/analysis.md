---
line: 7.g patterns
backtest: 041-02.b2_agitated-fall-down-day-bounce_1d
idea tested: 041-02.b2_agitated-fall-down-day-bounce
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.9065 USD
---
## Findings
- **F1:** In falling agitated bars, the day's fall measured against the 30-day average daily range keeps paying after the first day: on all 165 down days (73 days), its slope on the excess return is about the same on day 1 (0.022, t 1.34), on day 2 alone (0.022, t 1.29) and on day 3 alone (0.024, t 1.81). The rebound is spread over three days, not spent after one, and this is why the one-day test found no effect.
- **F2:** Over 3 days, the slope of the 3-day excess return on the fall is positive on all three non-overlapping grids (t 4.18 with 43 cases on 23 days, t 1.44 with 70 cases, t 0.19 with 52 cases). The largest third of falls (0.46 to 1.38 average ranges) ends +7.96 % above drift (15 cases), against −1.89 % and −3.38 % for the two smaller thirds.
- **F3:** The 3-day grading holds in most slices. Its Spearman correlation, averaged over the three grids, is positive on 4 of 5 coins (BCH 0.46, LTC 0.36, XMR 0.75, XRP 0.24; ZEC −0.06) and in both years with data (2020 0.16, 2021 0.38). Over 4 and 5 days it is positive on 3 of 4 and 4 of 5 grids (t up to 3.09 and 4.78).
- **F4:** The grading belongs to the falling agitated regime. On down days in falling calm bars, the same slope is flat (h1 t 0.03 with 401 cases; h3 t 0.03 with 127 cases). In choppy bars (h3 t 1.65) and rising bars (h3 t 0.80) it is weaker.
- **F5:** The book's long days already rank with the fall: on the day after the largest fifth of falls (32 days, allocation 0.72), the coin rose 2.29 % and the book 1.83 %, against 0.68 % and 0.16 % after the smallest fifth. The size of that rise is above the 0.33 % cost of a trade, while the one-day mean over all cases is only 0.16 %.
- **F6:** Other angles did not stand out once checked against the number of angles looked at. The 60-day drawdown depth at 5 days had a day-clustered t of 1.40 and opposite signs in 2020 (−0.59) and 2021 (+0.54). The drop of recent swing against the 90-day swing at 5 days had a clustered t of −0.35, with signs that flip by year. Saturday's −1.9 % next day (t −4.1, 66 cases) came from 2020 alone (−3.5 %, against +0.1 % in 2021).

## Ideas
- `041-02.b2.g1_agitated-fall-three-day-rebound` (from F1, F2, F3, F4, F5): In a falling, agitated market, the larger a one-day fall against the coin's 30-day average daily range, the larger the coin's rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
