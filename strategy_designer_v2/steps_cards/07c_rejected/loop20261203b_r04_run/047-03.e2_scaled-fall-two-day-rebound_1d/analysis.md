---
line: 7.c no effect
backtest: 047-03.e2_scaled-fall-two-day-rebound_1d
idea tested: 047-03.e2_scaled-fall-two-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4254 USD
---
## Findings
- **F1:** Inside falling agitated, the 2-day horizon the plan tested is where the scaled fall predicts least robustly. The day-clustered slope of the excess return on the scaled fall has t 1.55 over 2 days (169 cases, Spearman 0.07), which drops to t 0.88 once the top 5 % of |excess| moves are removed. Over 1 day the same slope has t 2.11 (343 cases, Spearman 0.14), and t 1.89 with the outliers removed.
- **F2:** The 1-day rebound grows with the scaled fall inside the regime. The mean excess return over the next day is -0.02 % after up or flat days (n 200), +0.53 % after falls of 0 to 0.3 ranges (n 73, t 0.99), +1.81 % after 0.3 to 0.6 ranges (n 43, t 2.56) and +1.79 % after 0.6 to 1 ranges (n 25, t 1.99). These moves are about 5 times the 0.33 % cost of a trade.
- **F3:** The 1-day slope points the same way on every coin. Its t is BCH 2.32, ZEC 2.18, XRP 1.78, LTC 1.37 and XMR 0.41. By year it is +2.73 in 2020 (136 cases) and +1.12 in 2021 (188), and -0.56 in 2019 on only 19 cases.
- **F4:** The plan's forecast diluted the raw signal. The scaled fall standardised against its past 60 values has a 1-day slope t of 1.71 and a 2-day t of 1.19, against 2.11 and 1.55 for the raw scaled fall.
- **F5:** The effect lives more strongly inside the regime than outside it. The 1-day slope is 0.028 per range unit inside the regime (t 2.11), against 0.012 outside (t 2.45, 3,512 cases), about 2.4 times larger inside.
- **F6:** What the market did instead: the regime's bars mostly rose regardless of the day's move. The mean excess return over all-window drift was +0.47 % over 1 day, +1.0 % over 2 days and +2.7 % over 5 days. Up or flat days were followed by +5.3 % over 5 days (t 2.70, n 28). The book's mean daily return on regime days stayed below holding's every year (2020: +0.17 % against +0.47 %; 2021: +0.28 % against +0.69 %).
- **F7:** Over 5 days the scaled fall's link to the excess return turns negative (slope t -0.92, Spearman -0.17, 69 cases). The rebound is a next-day effect, not a multi-day one.

## Ideas
- `047-03.e2.c1_scaled-fall-next-day-rebound` (from F1, F2, F3, F5, F7): In a falling, agitated market, the larger a day's fall in units of its 30-day average daily range, the larger the coin's rise over the next 1 day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
