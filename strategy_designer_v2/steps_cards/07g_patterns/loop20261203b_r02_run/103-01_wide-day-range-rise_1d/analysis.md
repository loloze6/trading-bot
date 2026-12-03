---
line: 7.g patterns
backtest: 103-01_wide-day-range-rise_1d
idea tested: 103-01_wide-day-range-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5958 USD
---
## Findings
- **F1:** In choppy calm bars, on the non-overlapping 5-day grid, the day's raw range over its 20-day mean range (rr, unstandardised, narrow days included) predicts the next 5 days' excess return: slope 0.035 with a day-clustered t of 2.13 (88 cases) and Spearman rho 0.269 (p 0.011). By tercile the excess return is −2.64 %, −2.00 % and +1.50 %. The tested forecast, standardised over 60 days and clipped at the average, read a slope t of only 1.62.
- **F2:** On the same grid, the narrow days (rr ≤ 0) are followed by a lower 5-day excess return than the wide days on all 5 coins. BCH is −2.30 % against +0.57 % (11 and 9 cases), ETH −7.20 % against +5.31 % (10, 8), XMR −4.24 % against −0.62 % (9, 9), XRP −3.16 % against +1.66 % (8, 16), and ZEC −1.15 % against +1.77 % (4, 4).
- **F3:** The day's direction does not carry the effect. Wide down days are followed by +2.17 % (28 cases) and wide up days by +0.83 % (18), while narrow down days are followed by −5.72 % (25) and narrow up days by −1.31 % (17). The slope on the day's own return has a t of 0.62.
- **F4:** Inside the tested book, the trades entered on the highest clipped forecasts earned least: +0.88 % net (68 trades) in the top tercile against +3.56 % (68) in the bottom tercile. Spearman rho between entry forecast and trade net is −0.14 (p 0.046), but the Welch t is only 1.08. A quarter of the entries sat at the cap of 20.
- **F5:** Over 3 days, the 3-day mean range against the 20-day mean range predicts the excess return with a slope t of 2.25 (146 grid cases). The single-day ratio reads t 1.61 and the 5-day mean range t 1.63 at that horizon. At 10 days, no range measure reaches a t of 1 except rr (0.64), on 46 cases.
- **F6:** The book does not pay.
- **F7:** The other angles show nothing that stands out beyond chance across the roughly 60 readings taken:

## Ideas
- `103-01.g1_range-multiple-graded-lift` (from F1, F2, F3, F4): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, across the whole scale from the narrowest days to the widest, the larger the coin's rise over the next 5 days.
- `103-01.g2_wide-cluster-short-lift` (from F5, F3): In a choppy, calm market, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
