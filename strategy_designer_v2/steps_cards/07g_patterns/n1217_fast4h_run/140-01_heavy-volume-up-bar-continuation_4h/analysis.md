---
line: 7.g patterns
backtest: 140-01_heavy-volume-up-bar-continuation_4h
idea tested: 140-01_heavy-volume-up-bar-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4661 USD
---
## Findings
- **F1:** Rising 4h bars on light volume fall back below the coin's normal drift over the next 24 hours. On the grid at offset 0, the up bars in the lowest quarter of the volume ratio (volume over the mean of the prior 30 bars) average -0.63 % excess over 6 bars (t -3.09, cases of one day together). The sign is negative on all six grid offsets, at -0.51 %, -0.76 %, -0.49 %, -0.25 % and -0.44 % (t -2.37, -3.24, -2.26, -1.20, -2.21). The offsets overlap, so these are repeat readings of one effect rather than independent evidence.
- **F2:** The light-volume fade holds in both halves of the explored windows. On grid 0, the lowest volume-ratio quartile of up bars gives -0.89 % (t -2.74, 374 cases on 292 days) in w1–w9 and -0.53 % (t -2.12, 1008 cases on 512 days) in w10–w18.
- **F3:** The fade belongs to rising bars only:
- **F4:** Volume grades the next 24 hours across all rising bars, from fall to rise. The day-clustered slope of the excess 6-bar return on the log volume ratio is positive at every grid offset (t 2.44, 1.93, 2.86, 3.09, 1.60, 2.31). The heavy end alone (ratio ≥ 1.5) is weak: +0.59 % (t 1.72) on grid 0, and t 0.87 to 2.28 across offsets.
- **F5:** The tested heavy-volume book does not pay beyond holding.
- **F6:** Among heavy-volume bars, a close near the bar's high looks better, but it does not stand out from chance.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `140-01.g1_light-volume-rise-fades` (from F1, F2, F3, F4, F5): A rising 4-hour bar traded on volume light against the coin's average 4-hour volume of the past 5 days is followed by a fall below the coin's normal drift over the next 24 hours. The lighter its volume against that average, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
