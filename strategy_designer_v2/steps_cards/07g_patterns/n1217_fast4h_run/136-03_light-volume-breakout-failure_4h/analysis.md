---
line: 7.g patterns
backtest: 136-03_light-volume-breakout-failure_4h
idea tested: 136-03_light-volume-breakout-failure
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3874 USD
---
## Findings
- **F1:** The tested idea's effect is small and the brief's other side is large: closes above the prior 24 hours' high, split into volume quintiles (volume against the prior 30 bars' mean), give a 12-hour move net of drift that grows step by step: -0.18 % (t -1.24, 1259 cases), -0.24 % (t -1.79), +0.02 % (t 0.17), +0.46 % (t 2.91, 1286 cases), +1.24 % (t 3.09, 1229 cases, 644 days). The light-volume fall is about a fifth the size of the heavy-volume rise and cannot be told from 0.
- **F2:** The heavy-volume rise grows with how far the close sits above the old high, at volume and distance correlation 0.33. Over 12 hours, heavy-volume breakouts give +0.22 % near the high (t 0.94, 417 cases), +0.67 % mid (t 3.13, 601 cases) and +1.45 % far (t 3.45, 1171 cases, 612 days). Light-volume breakouts give -0.31 % near (t -2.52), -0.14 % mid and +0.27 % far.
- **F3:** Heavy-volume breakouts rise beyond drift over 12 hours in 5 of 6 years: 2017 +1.66 % (t 2.38), 2018 +1.05 % (t 2.24), 2019 +0.44 % (t 1.06), 2020 +1.00 % (t 3.45), 2021 +1.04 % (t 1.34). 2016 is the exception at -0.11 % (98 cases).
- **F4:** The heavy-volume rise holds across trend states: rising +1.64 % (t 2.63, 718 cases), falling +0.67 % (t 2.52, 635 cases) and choppy +0.15 % (t 0.52). It also holds across agitation states: agitated +0.79 % (t 2.85) and calm +0.35 % (t 1.61). It does not live in one regime; rising, heavy-volume continuation is already held on the map (122-01, 127-01.e1.e1.e1).
- **F5:** The heavy far-from-high move per case, +1.45 % over 12 hours, is about 4.7 times the backtest's cost of a trade (0.31 %). The light-volume short's +0.13 % unusual move is 0.4 times that cost.
- **F6:** No other angle stood out against the many looked at: weekday (Friday +0.58 %, t 1.99), hour of the day (all |t| < 0.5), the size of the 4-hour return against its volatility (all |t| < 1.5), and closes under the prior 24 hours' low by volume quintile (all |t| < 1.4).

## Ideas
- `136-03.g1_heavy-far-breakout-continues` (from F1, F2, F3, F4, F5): After a 4-hour bar closes above the highest high of the prior 24 hours, the price rises over the next 12 hours. It rises more the heavier that bar's volume is against the coin's average 4-hour volume of the past 5 days, and the farther the close sits above that high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
