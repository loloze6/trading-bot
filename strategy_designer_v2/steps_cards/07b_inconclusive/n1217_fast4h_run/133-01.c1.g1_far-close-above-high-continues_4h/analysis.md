---
line: 7.b inconclusive
backtest: 133-01.c1.g1_far-close-above-high-continues_4h
idea tested: 133-01.c1.g1_far-close-above-high-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3884 USD
---
## Findings
- **F1:** Among breakouts (close above the prior 24-hour high, read on 3-bar grid cells), the 12-hour unusual move rises with the bar's volume against the previous five days: from -0.42 % (t -2.41, 519 cases) in the lowest volume quintile, through -0.10 %, -0.07 % and +0.41 %, to +1.84 % (t 2.66, 519 cases) in the highest; the Spearman correlation of volume ratio with unusual move is 0.12 (p 4e-10, n 2595).
- **F2:** Depth alone splits the same way, which is why the test's pooled mean stays small: the three shallower depth quintiles are flat to negative (-0.06 %, -0.19 %, -0.36 %), while the two deepest are +0.63 % (t 2.47) and +1.64 % (t 2.41).
- **F3:** Depth and volume together hold the effect: deep, high-volume breakouts (top depth tercile and top volume tercile) gain +1.89 % over 12 hours (t 2.88, 539 cases on 344 days); shallow, low-volume ones lose -0.40 % (t -2.27, 475 cases); the top quintile of the combined depth-and-volume score gains +1.92 % (t 2.79), against -0.47 % (t -2.76) for the bottom.
- **F4:** The high-volume breakouts' gain holds across the data: it is positive in every year from 2016 to 2021 (+0.20 % to +2.55 %), significant in both halves of the windows (w1–w9 +1.49 %, t 3.10; w10–w18 +1.28 %, t 2.28), and positive on 9 of 11 coins (LTC +1.97 % t 3.94, XRP +1.91 % t 2.96, BTC +0.69 % t 2.65), with GRT the exception (-2.88 %, 18 cases).
- **F5:** The plan's 12-hour horizon is the only one where breakouts lean up: pooled, +0.33 % (t 1.85, 2595 cases) at 12 hours against -0.02 % (4 h), -0.29 % (24 h) and -0.06 % (48 h), so the effect is short-lived, as the idea says.
- **F6:** The brief's own sweep-and-reclaim situation shows no reversal: closing back under a pierced 24-hour high gives +0.10 % short (t 0.83) over 12 hours, and closing back above a pierced low gives -0.05 % long (t -0.37).
- **F7:** Deep, high-volume breakouts gain about +1.9 % per case over 12 hours, about six times the 0.31 % cost of a trade, while the test's pooled total move is +0.17 %, half that cost.

## Ideas
- `133-01.c1.g1.b1_heavy-volume-deep-breakout-continues` (from F1, F2, F3, F4, F5, F7): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours, only while that bar's volume is heavy against the coin's bars of the previous five days. The rise is larger the farther above that high the bar closed, measured against the coin's usual bar range of the previous five days, and the heavier that volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
