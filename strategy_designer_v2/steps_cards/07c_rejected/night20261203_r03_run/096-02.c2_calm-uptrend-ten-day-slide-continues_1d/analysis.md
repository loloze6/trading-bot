---
line: 7.c no effect
backtest: 096-02.c2_calm-uptrend-ten-day-slide-continues_1d
idea tested: 096-02.c2_calm-uptrend-ten-day-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4611 USD
---
## Findings
- **F1:** The tested 10-day slide shows no continuation in rising calm markets. Over 15 bars the short unusual move is +1.42 % with t 0.92 (92 cases, 74 days), and the Spearman between forecast size and move is −0.15. On my non-overlapping grid, rising-calm cases with a 10-day fall of at least one usual move number only 0 to 2 at 15 days (by coin: ETH 1, BTC 0, ADA 0, ZEC 0), so the idea's own situation is too rare to grade at its horizon.
- **F2:** Right after the deepest 10-day falls in rising calm, the coin bounced. Where the scaled 10-day return was at or below −1.5, the next day's long unusual move was +3.3 % (t 3.30, n 15) and over 3 days +2.3 % (t 1.81, n 5).
- **F3:** The positive rank link between the 10-day return and later moves in rising calm (Spearman +0.27 at 5 days, n 89, p 0.01; +0.49 at 15 days, n 26, p 0.01) comes from rises continuing, not falls continuing. Scaled 10-day returns above +1 were followed by +2.8 % unusual over 5 days (t 2.17, n 28) and +10.0 % over 15 days (t 2.37, n 8).
- **F4:** The brief's own situation first rebounds instead of extending the fall. In rising calm, a down day of at least two usual daily moves that closes in the bottom 30 % of its range was followed by +1.8 % unusual the next day (t 2.95, n 23) and +2.9 % over 3 days (t 5.28, n 11). Down days of 2 to 3 usual moves gave +3.1 % over 3 days (t 5.68, n 12).
- **F5:** After that bounce, the decline the brief describes shows up from day 3 on. On non-overlapping rising-calm down days of at least one usual daily move (28 events), the return from day 3 to day 15 was −5.5 % unusual (t −1.65), and from day 5 to day 15 it was −4.1 % (t −1.56). Over 3 days alone these events moved +2.1 % (t 1.48, 38 events, 32 distinct days).
- **F6:** The delayed decline is sharper when the down day closes near its low. For events closing in the bottom 30 % of the range, day 3 to day 15 was −8.3 % (t −1.78, n 18) and the full 15 days −5.2 % (t −1.23). For other closes it was −0.5 % (t −0.14, n 10).
- **F7:** In rising agitated markets the same down days were followed by a rise, the opposite of rising calm, which matches the brief's contrast. Day 5 to day 15 was +5.2 % (t 2.01, n 29) and the full 15 days +5.1 % (t 1.49).
- **F8:** The delayed decline is uneven across years and coins, and the day's width does not grade it. By year the 15-day move was −16.1 % in 2019 (t −2.48, n 4), −8.5 % in 2021 (t −2.75, n 9) and +4.8 % in 2020 (t 0.83, n 12). By coin it was −11.6 % for ETH (t −1.77, n 9) and +9.4 % for XMR (t 1.87, n 4). The Spearman of width against the day 3 to 15 move was only −0.13 (n 28).

## Ideas
- `096-02.c2.c1_calm-shock-delayed-decline` (from F4, F5, F6, F7, F8): In a rising, calm market, a coin that had a down day unusually wide against its usual daily swing, closing near its low, within the last 3 days falls over the next 12 days. The nearer that day closed to its low and the wider it was against the usual swing, the larger the decline.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
