---
line: 7.b inconclusive
backtest: 092-01.e1.e2_shallow-pause-after-climb_4h
idea tested: 092-01.e1.e2_shallow-pause-after-climb
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4535 USD
---
## Findings
- **F1:** The tested grading points the wrong way. In the explore half's in-profile cases, the unusual 18-bar move by down-bar depth quartile is +0.26 %, +0.41 %, +0.93 % and −0.56 % from shallowest to deepest, with every t under 1.3 and 117 to 118 cases each. Its Spearman correlation with depth is −0.05, and step 5's own split is −0.09 %, so the shallow-dip grading does not explain the move.
- **F2:** The run's length, counted in up bars, does grade the move, and it grades it the way the brief predicts. In the rising-calm cases, runs of 2 and 3 bars give −0.22 % (t −0.39, 210 cases) and −0.20 % (t −0.24, 123 cases). Runs of 4, 5 to 6 and 7 or more bars give +1.02 % (t 0.99, 75 cases), +0.77 % (t 0.74, 54 cases) and +3.10 % (t 1.81, 23 cases).
- **F3:** The same run-length grading holds on every run-ending down bar, in any profile. Runs of 2, 3, 4 to 5 and 6 or more bars give −0.71 % (t −1.82, 909 cases on 589 days), +0.10 % (t 0.20, 487 cases), +0.46 % (t 0.85, 404 cases) and +1.56 % (t 2.24, 142 cases on 118 days). Over 36 bars the same groups give −0.71 %, −0.20 %, +0.98 % and +2.18 %.
- **F4:** The persistence counts, and the run's gain does not. In a regression of the unusual move on log run length, log run gain and dip depth, run length has slope +0.0169 with t 2.90, while gain has t 0.59 and depth has t 0.90. Within the lowest third of run gains, runs of 4 or more bars beat shorter runs by +1.11 % against −0.76 % (Welch t 2.30, 54 long-run cases).
- **F5:** The tested idea's result is weak because most of its cases are short runs with no effect. Runs of 2 to 3 bars make 333 of the 485 in-profile cases, and they dilute the in-sample mean to +0.24 % (t 0.53). The long-run effect is spread across coins and is not tied to the rising trend:

## Ideas
- `092-01.e1.e2.b1_long-climb-pause-continues` (from F1, F2, F4, F5): In a rising, calm market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days, and the more rising bars the run lasted, the larger the rise.
- `092-01.e1.e2.b2_run-length-predicts-continuation` (from F3, F4, F5): When an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days, and the more rising bars the run lasted, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
