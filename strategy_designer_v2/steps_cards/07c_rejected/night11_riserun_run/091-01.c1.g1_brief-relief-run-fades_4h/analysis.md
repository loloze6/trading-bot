---
line: 7.c no effect
backtest: 091-01.c1.g1_brief-relief-run-fades_4h
idea tested: 091-01.c1.g1_brief-relief-run-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3727 USD
---
## Findings
- **F1:** In the falling calm profile (bars in regime mean_reversion or unknown, i.e. not vetoed), the 18-bar (3-day) short-direction unusual move after a down bar ending an up run is graded by run length. Measured against the 18-bar drift of 0.89 % pooled over all coins and windows, it is +1.53 % after 1-bar runs (t 2.37, 131 grid cases), +1.67 % after 2-bar runs (t 2.41, 89), +0.58 % after 3-bar runs (t 0.44, 49) and −1.28 % after 4-bar runs (t −0.72, 25). The effect exists on short runs and the test's pooled mean of +0.25 % (t 0.87) diluted it.
- **F2:** Outside the profile the same break bars show nothing. After runs of 1 to 3 bars the 18-bar short unusual move is +0.08 %, +0.16 % and +0.06 % (t ≤ 0.35; 637, 459 and 252 cases). After runs of 5 bars it is −1.65 % (t −1.73, 73 cases), so long runs keep rising there.
- **F3:** Inside the profile, the run's total gain grades the fall better than its bar count. By gain quartile, runs that added 0.3 %, 1.0 % and 2.2 % are followed by a short unusual move of +1.39 %, +1.65 % and +1.19 % (about 78 cases each). Runs that added 5.8 % are followed by −0.29 % (79 cases). This is the opposite of the brief's "large gain is given back".
- **F4:** The effect builds over the three days and is weaker over one day. At 6 bars (1 day) the in-profile short unusual move after 1- and 2-bar runs is only +0.27 % (t 1.28, 417 cases) and +0.41 % (t 1.61, 239 cases), against about +1.6 % at 18 bars.
- **F5:** Inside the profile the effect differs by coin. It is +2.07 % on ADA (33 cases), +2.00 % on ETH (95) and +1.58 % on ZEC (74), but −0.67 % on BTC (62) and −0.52 % on XMR (50). By window it is uneven, from +1.58 % in w12 (86 cases) to −5.43 % in w13 (18 cases).

## Ideas
- `091-01.c1.g1.c1_small-relief-rise-fades` (from F1, F3, F4): In a falling, calm market, the smaller the gain of the unbroken run of rising 4-hour bars that has just ended, the larger the coin's fall over the next three days.
- `091-01.c1.g1.c2_brief-relief-fades-altcoins` (from F1, F5): In a falling, calm market, the shorter the unbroken run of rising 4-hour bars that has just ended (measured in hours), the larger the coin's fall over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
