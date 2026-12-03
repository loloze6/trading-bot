---
line: 7.c no effect
backtest: 103-03_wide-down-day-rebound_1d
idea tested: 103-03_wide-down-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3770 USD
---
## Findings
- **F1:** The tested down-day effect is not there at any width. Among rising-agitated 5-day cases, down days in the widest range quartile ended −1.39 % against drift (t −0.49, 18 cases). Down days the book actually took (forecast > 0) ended −0.67 % (t −0.33, 26), while the down days it skipped ended +3.42 % (t 0.92, 32). The verdict's −0.27 % per case (t −0.28, 173 days) matches this.
- **F2:** Width does not grade the move after a down day. The rank correlation between range ratio and excess return on down days was 0.059 at 3 days (p 0.60) and −0.018 at 5 days (p 0.89). The down-day middle quartile (+7.4 %, t 2.88, 13) sat between a negative narrowest and a negative widest quartile.
- **F3:** After up days (close above open), width does grade the move.
- **F4:** Among the widest third of rising-agitated days at 3 days (either direction), the higher the close sat in the day's range, the larger the rise. The top third of close location gave +5.99 % above drift (t 2.24, 21 cases), the middle +2.47 % (t 0.92, 15) and the bottom +1.52 % (t 0.45, 21).
- **F5:** The wide-day rise at 3 days is uneven across coins and periods.
- **F6:** Per case, the tested book's total move was +0.27 % over 5 days against a trade cost of 0.32 % (0.9 times the cost). The up-day wide cases in F3 move 4 to 7 % above drift, more than ten times that cost.

## Ideas
- `103-03.c1_wide-up-day-continues` (from F3, F1, F2, F5, F6): In a rising, agitated market, on a day that closes above its open, the wider the day's high-to-low range against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.
- `103-03.c2_wide-day-high-close` (from F4, F3, F1, F5): In a rising, agitated market, on a day whose high-to-low range is wide against the coin's average daily range over the past 20 days, the nearer the day's close is to its high, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
