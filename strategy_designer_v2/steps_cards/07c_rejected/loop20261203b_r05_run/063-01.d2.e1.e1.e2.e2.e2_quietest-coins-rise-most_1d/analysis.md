---
line: 7.c no effect
backtest: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d
idea tested: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4204 USD
---
## Findings
- **F1:** The tested idea showed no effect. The verdict's slope of 10-day excess return on the low-swing forecast was +0.00057 with a day-clustered t of 0.30 over 130 days and 284 coin-days. Its size was an unusual move of −1.52 % per case (t −1.12, 156 days, 198 cases), −0.097 of the usual 14.09 % move, against a trade cost of 0.29 %.
- **F2:** In rising calm markets the coins simply drifted up, whatever their swing. On regime grid bars the raw forward return was +0.45 % over 1 day (t 2.98, 769 cases), +2.79 % over 5 days (t 2.85, 145 cases) and +4.80 % over 10 days (t 2.32, 69 cases). The book's Sharpe of 1.33 was only 0.10 above holding's, so the book earned the regime's rise and not the swing ordering.
- **F3:** The brief's own effect is present in rising calm. The 5-day excess return grew by 3.26 % per unit of the day's return scaled by its 30-day swing (plain t 3.81, day-clustered t 1.91, 145 cases on 81 days). Over 10 days it grew by 5.11 % per unit (plain t 3.05, clustered t 1.62, 69 cases on 38 days).
- **F4:** Graded by thirds of the swing-scaled day move in rising calm, the 5-day excess return was −1.15 % after the lowest third, +0.85 % after the middle and +4.20 % after the highest (48–49 cases each). Over 10 days the highest third gave +9.02 % against +0.59 % for the lowest.
- **F5:** The continuation lives only in rising calm. The day-clustered 5-day slope was +3.26 % (t 1.91) there, against +0.73 % (t 0.68) in rising agitated, +0.44 % (t 0.63) in falling calm, −0.16 % (t −0.21) in choppy calm and −1.90 % (t −0.94) in choppy agitated. Over 10 days, rising calm gave +5.11 % (t 1.62) against at most +1.0 % elsewhere. Pooled over all trends, calm gave a 5-day slope of 1.79 % (t 3.40) against 0.24 % (t 0.33) in agitated.
- **F6:** The 5-day slope in rising calm pointed the same way on every coin and in every year with cases. By coin: BTC +0.11 % (t 0.22), ETH +2.48 % (t 2.08), XMR +3.08 % (t 1.37), XRP +14.6 % (t 1.98), ZEC +12.8 % (t 1.78). By year: 2016 +0.05 %, 2019 +5.04 %, 2020 +3.28 %, 2021 +5.44 %.
- **F7:** The slope is not carried by down days alone. It was +4.29 % per unit after up days (t_cl 1.40, 74 cases) and +5.34 % per unit after down days (t_cl 2.61, 71 cases).
- **F8:** On the five coins of the explore half, the low-swing forecast itself had a positive clustered slope: 0.52 % per forecast point over 7 days (t 3.45, 136 cases on 78 days) and 0.55 % over 10 days (t 2.11, 94 cases). Its top forecast quarter gained +10.1 % excess over 10 days (t 3.32) against −5.0 % in its bottom quarter. This contradicts the full test's t of 0.30, so the coins outside the explore half are where the tested idea failed.

## Ideas
- `063-01.d2.e1.e1.e2.e2.e2.c1_calm-uptrend-big-day-continues` (from F3, F4, F5, F6, F7): In a rising, calm market, a coin's one-day rise that is large against its 30-day daily swing is followed by a further rise over the next 5 days, and the larger the day's rise against that swing, the larger the rise that follows.
- `063-01.d2.e1.e1.e2.e2.e2.c2_calm-uptrend-big-day-ten-days` (from F3, F4, F5): In a rising, calm market, the larger a coin's one-day return against its 30-day daily swing, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
