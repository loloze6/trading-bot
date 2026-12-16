---
line: 7.c no effect
backtest: 133-03.e2_extreme-up-volume-shift-rise_1d
idea tested: 133-03.e2_extreme-up-volume-shift-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4081 USD
---
## Findings
- **F1:** The plan's test missed the tested shift where it shows; across all rising-calm bars on a non-overlapping grid, the top quintile of the raw 10-vs-20-day up-volume-share shift is followed by a clear rise only over short horizons: +1.06 % excess over the next day (t 3.00, 253 cases, 61 % up), +2.55 % (forecast top quintile, t 2.06, 74 cases on 63 days) over 3 days, and only t 1.16 over 10 days and t 1.16 over 20 days.
- **F2:** The rise sits in the largest shifts alone: at the 1-day horizon quintiles 1 to 4 of the shift give -0.18 %, -0.13 %, +0.25 % and -0.19 % excess against +1.06 % in the top one, and at 5 days the plan's top fifth of positive forecasts gives only +0.64 % (t 0.28, 49 days) while the top raw quintile gives +5.42 % (t 2.14, 49 cases).
- **F3:** The level of the 10-day up-day volume share sorts the next days more cleanly than its shift: its top quintile is followed by +5.96 % excess over 5 days (t 2.06, 45 cases on 39 days) against +1.59 % for its bottom quintile, and over 3 days by +2.15 % (t 1.55) against -1.13 % (t -1.18); the 5-day rank correlation is 0.061 for the level against 0.066 for the shift, whose top quintile gives only +3.92 % (t 1.52).
- **F4:** Much of the volume lean overlaps the coin's own 10-day return (correlation 0.67), and with both in one regression the share keeps a positive but unsure weight (level: t 1.38 at 3 days, t 1.10 at 5 days; shift: t 0.83 and 0.15), which is the brief's second test and still undecided here.
- **F5:** The effect is uneven by coin and year: over 5 days the top-minus-bottom level quintile is positive for BTC (+2.43 % vs +0.14 %), ETH (+6.59 % vs +1.55 %) and XRP (rank correlation 0.30), but negative for BCH (-6.09 % vs +4.84 %) and ZEC, and the rank correlation is negative in 2017, 2018 and 2021.
- **F6:** The opposite side the brief describes does not show as a fall: after a negative shift the 5-day excess is +0.14 % (t 0.11, 131 cases) and the 10-day excess is -0.28 % (t -0.10), against +2.95 % (t 1.85) after a positive shift; volume moving to down days brings flat drift in rising calm, not a decline.

## Ideas
- `133-03.e2.c1_extreme-up-volume-shift-short-horizon` (from F1, F2, F6): In a rising calm market, the larger a coin's 10-day share of volume on up days, against the 20 days before, is compared with its own past swings in that share, the more its price rises, with the rise concentrated in the largest shifts, over the next 1 to 3 days.
- `133-03.e2.c2_up-day-volume-share-level` (from F3, F4, F5): In a rising calm market, the larger the share of a coin's last 10 days of volume that traded on its up days, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
