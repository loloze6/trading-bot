---
line: 7.g patterns
backtest: 091-01.c1.g1_brief-relief-run-fades_4h
idea tested: 091-01.c1.g1_brief-relief-run-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6281 USD
---
## Findings
- **F1:** Across all profiles, after a down bar ends an unbroken run of rising 4h bars (first case per 18-bar grid cell), the coin's 3-day move above its normal drift grows with the run's length: runs of 1–2 bars −0.37 % (t −1.04, 1314 cases, 608 days), 3 bars −0.18 % (t −0.28, 302), 4 bars +0.73 % (t 1.02, 182), 5 bars +1.47 % (t 1.69, 86), 6–7 bars +1.46 % (t 1.61, 81). The rank correlation of run length with the move is 0.043 (p 0.056).
- **F2:** Taken together, runs of at least 4 bars (16 hours or more) are followed by +1.05 % above drift over 3 days (t 2.21, 372 cases, 265 days), and runs of at least 5 bars by +1.35 % (t 2.34, 190 cases, 153 days). Both moves are 4.4 to 5.6 times the 0.24 % cost of a trade. This is the opposite of the brief's claim that long runs are given back.
- **F3:** The continuation after long runs is not even over time. Runs of at least 4 bars give −0.15 % in windows w1–w6 (48 cases), +0.02 % in w7–w12 (107 cases) and +1.82 % in w13–w18 (t 2.80, 217 cases). By year, the t only reaches about 2 in 2020 (t 2.06) and 2021 (t 1.95). With the many angles looked at, the pattern is moderate, not strong.
- **F4:** The continuation follows the number of rising bars, not the size of the gain. Among runs of 3 bars or more, the run's gain scaled by the coin's 30-day swing has a rank correlation of 0.038 (p 0.39) with the next 3 days. For runs of at least 4 bars, its terciles give +0.33 %, +2.27 % and +0.78 %, with no order.
- **F5:** The continuation after long runs shows in both trends that are not choppy. For runs of at least 4 bars the move is +2.33 % (t 1.65, 52 cases) when the 60-day return is below −10 %, +1.57 % (t 1.76, 101 cases) above +10 %, and −0.19 % (28 cases) in between. Each of these alone is under t 2.
- **F6:** The tested idea in its own falling calm regime is not graded the way it claims.
- **F7:** Other angles show nothing that is not already held or that stands out from chance.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `091-01.c1.g1.g1_long-up-run-continues` (from F1, F2, F3, F4, F5): When an unbroken run of rising 4-hour bars ends with a down bar, the longer the run lasted in hours, the more the coin rises over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
