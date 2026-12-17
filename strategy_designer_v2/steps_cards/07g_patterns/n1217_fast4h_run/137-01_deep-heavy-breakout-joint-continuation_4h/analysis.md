---
line: 7.g patterns
backtest: 137-01_deep-heavy-breakout-joint-continuation_4h
idea tested: 137-01_deep-heavy-breakout-joint-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3888 USD
---
## Findings
- **F1:** Among 4h bars that close above the prior 24h high, split into thirds by depth (clearance over the 5-day mean range) and by volume against the past 5 days, only the deepest-and-heaviest cell carries a reliable rise: +194 bp unusual 3-bar move, t 2.89, 546 cases on 349 days. That is about 6 times the 31 bp cost of a trade, against the +12 bp, t 1.71, the tested idea found over all its cases.
- **F2:** Outside that cell the move is small or negative. Deepest with middle volume gives +33 bp (t 1.09), middle depth with heaviest volume +35 bp (t 0.80), and shallowest with heaviest volume +53 bp (t 1.15). Deepest with lightest volume gives -28 bp (t -0.55), and shallowest with lightest volume -38 bp (t -2.20, 482 cases). The rise appears only where depth and volume are both large, and grows faster than either one alone.
- **F3:** Every other angle stayed inside what chance gives across the roughly 60 groups examined:
- **F4:** The book earns less than holding in every regime except rising calm (+13.0 bp a day against -4.8) and choppy calm (-2.5 against -0.6). Its weight on the many ordinary breakouts of F2 dilutes the strong cell of F1.

## Ideas
- `137-01.g1_extreme-deep-heavy-breakout-convex` (from F1, F2, F4): When a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise grows much faster than the product of the bar's clearance of that high (measured against its average 4-hour range over the past 5 days) and its volume (against its bars of the past 5 days): it is small for ordinary breakouts and large only where both are extreme together.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
