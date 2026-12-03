---
line: 7.c no effect
backtest: 052-01.d2_falling-agitated-low-close-rebound_1d
idea tested: 052-01.d2_falling-agitated-low-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3871 USD
---
## Findings
- **F1:** The close's place in the range does not grade the next-day rebound after down days in falling agitated markets. By quartile of close location (high to low), the mean excess next-day returns are +0.40 %, +0.76 %, +1.51 % and +0.37 % (49 cases each; the bottom quarter's t is 0.50). The Spearman correlation is 0.067, and the clustered slope on location has t 0.77 (168 cases, 75 days). Once the size of the fall is in the regression, the location coefficient is about 0 (0.00039).
- **F2:** What the market did instead is rebound after every down day, whatever the close's location. In falling agitated markets, down days are followed by a mean excess next-day return of +0.76 % (t 2.36, 195 cases, 57 % up). Up days are followed by -0.20 % (t -0.82, 254 cases).
- **F3:** The rebound is graded by the size of the down day's fall, scaled by the coin's recent daily volatility. By quartile of the scaled fall, from small to big, the excess next-day returns are +0.51 %, +0.80 %, +1.05 % and +1.85 % (the biggest quartile has t 2.85, 42 cases, 74 % up). The clustered slope is positive (t 1.31, 75 days). Raw fall size points the same way: the two biggest quartiles give +1.49 % (t 2.65) and +1.44 % (t 2.26), against -0.15 % and +0.24 % for the two smallest.
- **F4:** The large-fall rebound holds across the data's coins and years. On the bigger half of scaled falls, the excess next-day return by coin is +1.13 % to +1.82 % (BCH, LTC, XMR, XRP, ZEC). By year it is +0.42 % in 2019, +1.98 % in 2020 (t 3.10) and +1.19 % in 2021. After the smaller falls, 2021 gives -0.05 %.
- **F5:** Large falls almost always close in the lower half of their range (80 of 84 cases), so the close's location only repeats what the fall size already says. This is why a forecast graded by location alone spreads its money onto small falls, which do not rebound (F3).
- **F6:** The rebound lasts one day only. On non-overlapping grids, the excess return after down days is +0.49 % over 2 days (t 0.77, 92 cases), +0.57 % over 3 days (t 0.52) and +0.37 % over 5 days (t 0.30).
- **F7:** After large falls the one-day move is larger than a trade's cost. The biggest quartile of scaled falls rebounds +1.85 %, against a 0.33 % cost. The tested idea's overall move was +0.20 % per case, 0.6 times the cost.

## Ideas
- `052-01.d2.c1_scaled-fall-next-day-rebound` (from F1, F2, F3, F4, F5, F6, F7): In a falling, agitated market, after a down day, a coin rises over the next day, more so the larger that day's fall measured against the coin's daily swings over the past month.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
