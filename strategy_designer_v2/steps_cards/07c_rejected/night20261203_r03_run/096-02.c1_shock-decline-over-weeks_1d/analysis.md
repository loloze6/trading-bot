---
line: 7.c no effect
backtest: 096-02.c1_shock-decline-over-weeks_1d
idea tested: 096-02.c1_shock-decline-over-weeks
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4157 USD
---
## Findings
- **F1:** The tested shock (a fall of at least 2 usual 30-day moves, close in the lowest quarter of the range) occurs only 11 times in rising calm across the 5 coins with explore-half data (933 rising-calm coin-days). It first rebounds: short-direction unusual move -1.11 % at 1 day (t -1.28), -2.45 % at 3 days (t -1.20) and -2.50 % at 5 days (t -1.18), then turns to a fall of +2.46 % at 10 days (t 0.62) and +4.80 % at 20 days (t 0.62, n 10).
- **F2:** The path is the same for the wider set of rising-calm down days closing near their low (fall of at least 1 usual move, close in the lowest quarter), one case per grid cell. The mean short-direction move is -1.19 % at 1 day, -3.51 % at 3 days and -0.57 % at 5 days, then +0.33 % at 10 days, +2.76 % at 15 days and +7.52 % at 20 days (t 1.72, 21 cases on 18 days). 62 % of cases end the 20 days below drift, with a median of +3.5 %.
- **F3:** The later fall is graded by the day's fall. Among rising-calm down days closing in the lower half of their range (20-day grid, 43 cases), the Spearman correlation of the fall in usual moves with the 20-day short-direction move is +0.323 (p 0.035). By tercile of fall size, the move is -3.5 % for the small third, -8.7 % for the middle third and +10.1 % for the large third (15, 13 and 15 cases).
- **F4:** The step-5 verdict measured from the shock's own close over 20 days. That span includes the bounce of the first 3 to 5 days (F1, F2), and the verdict found -0.82 % (t -0.30, 39 cases). The test also measured where the general bias of rising calm works against shorts: all rising-calm days give -1.32 % at 10 days (t -2.03) and -1.68 % at 20 days (t -1.40) in the short direction.
- **F5:** The contrast the brief asks for appears in the same data. In rising agitated markets, the same shocks give -9.47 % at 20 days in the short direction, a rebound (t -1.23, n 10), while rising calm gives +4.80 %.
- **F6:** The later decline is concentrated and thin. By coin, the 20-day short move after rising-calm low-close down days is +9.6 % on BTC (7 cases), +7.7 % on ETH (8), +17.0 % on ZEC (2), +0.9 % on XMR (3) and -7.7 % on ADA (1). By year it is +7.6 % in 2019, +10.1 % in 2020 and +8.3 % in 2021, against -5.1 % in 2016. Every result here rests on 10 to 43 cases, with t under 2.

## Ideas
- `096-02.c1.c1_calm-uptrend-shock-delayed-decline` (from F1, F2, F4, F6): In a rising, calm market, a day that closes near its low with a one-day fall that is large against the coin's usual daily move over the past 30 days is followed by a further fall from the fifth to the twentieth day after it, once its first days' bounce has passed. The larger that fall against the usual move, the larger the decline over those weeks.
- `096-02.c1.c2_graded-calm-uptrend-fall-continuation` (from F3, F2, F5): In a rising, calm market, a down day that closes in the lower half of its range is followed by a fall over the next 20 days that grows with the day's fall against the coin's usual daily move over the past 30 days: small falls are followed by further rises, large ones by declines.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
