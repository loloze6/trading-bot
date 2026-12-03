---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1_calm-rise-strong-week-continues_1d
idea tested: 063-01.d2.e1_calm-rise-strong-week-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3845 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not timing. On the 956 rising-calm coin-days the position earned 18.2 bps a day (t 1.48). Of that, 15.4 bps is the market's own rise: the mean position of +0.52 times the coins' mean daily return. That leaves only about 2.9 bps a day for timing, while holding the coins earned 37.4 bps a day on the same coin-days.
- **F2:** All the gain is on the long side. Long coin-days (693, mean size 0.92) earned +32.6 bps a day, summing to +2.26. Short coin-days (261) lost −19.7 bps a day, summing to −0.51, while the coins rose 60.6 bps a day under them. On the grid, shorting after a 5-day fall gives −39 bps of excess 10-day return (t −0.11, 34 cases, 20 days).
- **F3:** The effect is concentrated in the largest swing-scaled 5-day rises. On the non-overlapping 10-day grid, the top fifth by scaled 5-day move (mean 1.81 usual swings) had an excess 10-day return of +1236 bps (t 2.20, 15 cases on 10 days). The other four fifths ranged from −210 to +214 bps, each with |t| under 0.62. On all overlapping regime bars, the top fifth gained +757 bps over 5 days and +1352 bps over 10 days, against 27–227 bps and 84–648 bps for the other fifths.
- **F4:** Among rises only, the continuation grows with the size of the rise. Over 39 grid cases on 26 days, the scaled 5-day rise and the excess 10-day return correlate at Spearman 0.38 and Pearson 0.52. The forecast-weighted product averages +1142 bps (t 1.34), and the mean strength is 0.13 of a usual 10-day move. The top tercile beat the bottom in 2016 (+632 vs +32 bps) and 2020 (+1615 vs +222 bps).
- **F5:** The gain rests mainly on one coin and a few windows, so it is thin. BTC longs carry +1.59 of the +1.74 summed gain and ETH longs +0.71, while XRP longs lose −0.40 and ZEC shorts −0.37. By window, w11 (+0.98), w14 (+0.86) and w3 (+0.74) carry it, and w4 (−0.51) and w15 (−0.33) lose.

## Ideas
- `063-01.d2.e1.e1_calm-rise-strong-week-long` (from F2, F3, F4, F1): In a rising, calm market, the larger a coin's rise over the last 5 days against its usual daily swing (the standard deviation of its daily returns over the past 30 days, scaled to 5 days), the larger its rise over the next 10 days, beyond the coin's normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
