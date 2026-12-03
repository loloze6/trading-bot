---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1_calm-rise-strong-week-long_1d
idea tested: 063-01.d2.e1.e1_calm-rise-strong-week-long
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4258 USD
---
## Findings
- **F1:** The book earns mostly from the market's own rise, not from the idea's timing: on the 956 rising-calm coin-days it makes 37.9 bps a coin-day (position × next return 38.5 bps), of which the position × the coin's mean daily return accounts for 24.1 bps. That leaves about 14 bps of timing, while simply holding the same coin-days returns 37.4 bps.
- **F2:** The forecast's flat days were not worse days to be out of. On the 84 regime coin-days with no position, the next day's return was 78.5 bps, against 33.5 bps on the 872 coin-days in a position, so being in the market (91 % of regime days, mean position 0.82) is what carries the book.
- **F3:** The gain sits in a few windows and one coin. Windows w14 and w15 give 2.74 of the 3.68 summed position-return over all explore windows (74 %); w18 loses 0.24 and w4 loses 0.51. Holding's own sums in w14 and w15 are similar (1.69 and 1.03). BTC (mean position 1.12, against 0.55 to 0.86 for the others) gives 1.48 of the 3.68 (40 %).
- **F4:** The test measured the idea through a forecast standardised against its own past 60 values and clipped at 0, which dilutes it. On the same non-overlapping grid of rising-calm cases, the unusual move's day-clustered slope t on that forecast is 1.07 at 10 days (94 cases, 53 days) and 1.26 at 5 days. On the raw swing-scaled 5-day rise it is 1.95 at 10 days (73 cases, 42 days), 1.63 at 5 days (149 cases, 85 days) and 1.74 at 3 days (250 cases, 144 days). Restricted to positive rises, the raw rise gives a t of 2.11 at 10 days (39 cases, 26 days).
- **F5:** The continuation lives in the strongest weeks and is convex.
- **F6:** The brief's own situation, a single day's move against the 30-day daily swing, shows the same shape at 10 days.
- **F7:** The graded effect is not yet stable across coins and periods.

## Ideas
- `063-01.d2.e1.e1.e1_calm-rise-raw-week-strength` (from F4, F5, F7): In a rising, calm market, the larger a coin's rise over the last 5 days measured in usual 5-day swings (its 30-day daily swing scaled to 5 days, read as it is rather than against its own recent values), the larger its rise over the next 5 days beyond the coin's normal drift, and the strongest weeks carry most of it.
- `063-01.d2.e1.e1.e2_calm-rise-big-day-continues` (from F6, F1, F2): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 10 days beyond the coin's normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
