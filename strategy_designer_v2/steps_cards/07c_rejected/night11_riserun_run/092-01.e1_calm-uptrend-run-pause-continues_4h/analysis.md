---
line: 7.c no effect
backtest: 092-01.e1_calm-uptrend-run-pause-continues_4h
idea tested: 092-01.e1_calm-uptrend-run-pause-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3504 USD
---
## Findings
- **F1:** The tested idea's own grading holds, but the plan diluted it. Across all run-breaking down bars, one case per 18-bar cell, the next-18-bar unusual move rises with the run's bar count. Outside the profile, 1-bar runs give -0.12 % (1466 cases) and 2-bar runs -0.42 % (t -1.59). In rising calm, 3–5-bar runs give +0.97 % (t 1.61) and 6–8-bar runs +2.64 % (t 2.70, 56 cases). The plan's forecast, the count standardised over its past 60 values, trades every run of one bar or more, so the many flat-to-negative short runs swamp the main mean (+0.28 %, t 0.98).
- **F2:** It is the run's length in bars that carries the move, not its gain. In one regression on 1988 cases, the run length's slope on the 18-bar unusual move is +1.19 % per standard deviation (t 5.48), while the absolute run gain's slope is +0.22 % (t 0.99). Within each run-length bucket, the gain terciles show no ordered pattern (3–5 bars: +0.40 %, +0.60 %, +0.66 %; 6–8 bars: +1.38 %, -0.38 %, +3.73 %).
- **F3:** The effect does not need the rising-calm profile. Over all profiles, long runs give clearer evidence:
- **F4:** Three days is the right horizon. At 36 bars (6 days) the same long-run cases weaken, to +0.79 % (t 1.04) for 5 bars or more over all profiles. At 6 bars, rising calm 3–5-bar runs give +0.50 % (t 1.77). So the move lives in the first days, not later.
- **F5:** The long-run continuation is uneven across coins and periods:

## Ideas
- `092-01.e1.c1_long-run-pause-continues` (from F1, F2, F3, F4, F5): When an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days, and the more rising bars the run lasted, the larger that rise, growing steeply with the run's length so that runs of a few bars are followed by little and runs of a day or more by a clear further rise, whatever the size of the run's gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
