---
line: 7.c no effect
backtest: 114-03_many-up-days-continue_1d
idea tested: 114-03_many-up-days-continue
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4164 USD
---
## Findings
- **F1:** Inside a positive 28-day return, the share of up closes did not grade the next move: the slope of excess return on up-share was -0.019 (t -0.07, 308 non-overlapping cases) over 14 days, -0.080 (t -0.63, 692 cases) over 7 days and -0.325 (t -0.52, 151 cases) over 28 days. This matches the verdict's slope t of -0.51.
- **F2:** Measured other ways, the smoothness of a rise also showed no grade. Path efficiency (net log move over the summed absolute daily moves) gave a 14-day slope of -0.036 (t -0.26), and the largest day's share of the path gave -0.010 (t -0.04), on the same 308 cases.
- **F3:** Across up-share terciles, the 14-day excess return was U-shaped rather than rising: low +4.8 % (103 cases), middle -4.2 % (102), high +5.3 % (103). The supporting check's top-minus-bottom difference was -0.72 %.
- **F4:** What the market did instead was carry falls more than rises. By signed 28-day efficiency, the 14-day excess return was:
- **F5:** On the falling side (28-day return below 0), higher efficiency meant a smaller following fall over 14 days, so smoother falls continued more. The slope was 0.18 (t 2.01 per case, t 1.28 with the cases of one day clustered, 303 cases on 84 days). It was strongest in agitated markets: slope 0.45, clustered t 2.17, 87 cases on 40 days, against calm 0.17 (t 0.90).
- **F6:** The falling-side grade is not separable from the size of the fall. Adding the 28-day return left efficiency at 0.05 (t 0.26) and the return at 0.16 (t 0.68), over 303 cases.
- **F7:** Over the shorter horizon, signed path efficiency on all days predicted the next 7 days. The 14-day efficiency had slope 0.055 with day-clustered t 1.99 (1322 cases on 259 days). The 28-day efficiency had t 1.50, and the raw 28-day return alone had t -0.32 with efficiency included.
- **F8:** The tested long book's edge was small against costs: an unusual move of +0.43 % (t 0.43, 612 days) against a 0.30 % cost per trade. The smooth-fall quintiles' -3.9 % excess per 14 days, less the +2.45 % drift a short gives up, still leaves about 1.5 % per case, five times the cost.

## Ideas
- `114-03.c1_steady-slide-keeps-falling` (from F4, F5, F8): In an agitated market, the more of the past 28 days a coin closed down while its 28-day return was negative, its fall built from many small down days rather than a few big ones, the more it falls over the next 14 days.
- `114-03.c2_smooth-path-carries-one-week` (from F7, F4): The more a coin's past 14 days moved in one direction through many small same-way days, its net 14-day move large against the sum of its daily moves, the further it moves the same way over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
