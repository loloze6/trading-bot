---
line: 7.c no effect
backtest: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.5839 USD
---
## Findings
- **F1:** The tested idea showed no effect in rising calm. The slope of the 10-day excess return on the forecast was +0.00101 with t 0.45 (156 cases, 88 days), and the unusual move was +0.45 % per case (t 0.38, 247 cases, 183 days), only -0.017 of a usual 14.09 % move. The book still paid (Sharpe 1.34, +0.27 over holding) because it caught the coins' +1.65 % normal drift, not timing.
- **F2:** The plain swing-scaled 5-day move, with no standardisation and no convex transform, does order the next 10 days in rising calm. On the explore windows its Spearman rho with the 10-day excess return averages +0.24 and is positive on all 10 grid offsets. The top fifth of 5-day moves beats the rest by +9.6 % on average over offsets. On the offset-0 grid the top quintile earned +9.9 % excess (n 14, t 1.44) against -1.8 % for the bottom quintile.
- **F3:** On the rise side alone (5-day move above 0), the day-clustered slope of the 10-day excess return on the swing-scaled rise is +0.073 per swing (t 1.79, 37 cases, 24 days), with a rank-slope t of 1.89. At 5 days it is +0.036 (t 1.76, 83 cases, 54 days). The top third beats the bottom third by +14.1 % at 10 days and +7.2 % at 5 days.
- **F4:** Much of the size comes from XRP. Without XRP, the rise-side 10-day slope falls to +0.023 per swing but grows surer (t 2.61, 35 cases, 23 days), and the 5-day slope is +0.012 (t 2.06). The two-sided slope without XRP drops to t 0.81. XRP's highest-tercile 20-day moves were followed by +96.8 % excess.
- **F5:** The effect is uneven across coins and years. On the rise side at 10 days, the correlation is positive for BTC (+0.21, n 18) and ETH (+0.41, n 11), but ETH's mean excess is -2.3 %. By year, 2020 carries it (corr +0.45, mean +8.4 %, n 19), while 2016 (-0.25) and 2021 (-0.16) point the other way.
- **F6:** The brief's own situation, a single large day, barely orders what follows in rising calm. The one-day swing-scaled move has a mean rho of +0.06 at 10 days, positive on only 7 of 10 offsets. The continuation shows only after large falls: the bottom quintile is followed by -3.8 % excess over 5 days (t -2.99) and -6.4 % over 10 days (t -3.3, n 14). That is the short side, outside this research's box.
- **F7:** The strategy's forecast does not match the idea's raw rise. It is positive on 57 % of the 10-day grid cases while the raw 5-day move is positive on only 41 % (correlation 0.88). Standardising against the last 65 values turns flat weeks after a quiet stretch into long cases, so the test diluted the rise-side ordering in F3.
- **F8:** The move is large next to cost where the ordering holds. The top-quintile excess of about +9.9 % over 10 days, and even the +2.3 % per swing slope without XRP, are many times the 0.29 % cost of a trade. The open question is whether the effect is real, not whether it is large enough to pay.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.e1.c1_calm-rise-swing-week-continues` (from F2, F3, F4, F7, F8): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swing of the past 60 days, the more the coin rises over the next 10 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e1.e1.e1.c2_calm-rise-week-short-follow` (from F3, F4, F8): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swing of the past 60 days, the more the coin rises over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
