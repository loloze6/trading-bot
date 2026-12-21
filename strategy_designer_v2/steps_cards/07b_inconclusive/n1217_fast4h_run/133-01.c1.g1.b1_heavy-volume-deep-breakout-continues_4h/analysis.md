---
line: 7.b inconclusive
backtest: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h
idea tested: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2546 USD
---
## Findings
- **F1:** The test's main measure is on the side the idea predicts: +0.37 % unusual move per case over 12 hours, t 3.59, 6638 cases on 2220 days. It is inconclusive only because the supporting check could not be computed. In the explore half, the forecast's median is 20 (its cap) and 59.9 % of the 2606 cases sit exactly at 20, so the strict "above the median" group is empty.
- **F2:** On the explore half, the excess return over the plan's 12 hours (3 bars) is +72 bps, t 3.41 (2606 cases, 1057 days). The lean persists at 24 hours (+92 bps, t 2.83) and 48 hours (+111 bps, t 3.19), but not at 4 hours (+8 bps, t 1.12). The rise builds over several bars rather than on the next bar.
- **F3:** The grading the idea claims is present before the cap.
- **F4:** The effect is uneven across the data.
- **F5:** The size against the cost of a trade:

## Ideas
- `133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider` (from F1, F2, F3): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours, only while that bar's volume is heavy against the coin's bars of the previous five days. The rise is larger the farther above that high the bar closed, measured against the coin's usual bar range of the previous five days, and the heavier that volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
