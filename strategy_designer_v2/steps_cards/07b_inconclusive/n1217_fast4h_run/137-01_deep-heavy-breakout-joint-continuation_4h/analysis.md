---
line: 7.b inconclusive
backtest: 137-01_deep-heavy-breakout-joint-continuation_4h
idea tested: 137-01_deep-heavy-breakout-joint-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5590 USD
---
## Findings
- **F1:** The effect sits in the strongest breakouts. Across the explore half's breakout cases (one per 3-bar cell), the unusual 3-bar move climbs from −0.43 % (t −2.35, 419 days) in the lowest decile of depth × volume to +0.91 % (t 3.35, 394 days) and +1.90 % (t 2.24, 353 days) in the top two. The top quintile alone gives +1.40 % (t 3.07, 597 days), while the lowest four quintiles range from −0.37 % to +0.20 %.
- **F2:** Depth and volume work together, as the brief claims. Deep-and-heavy cases (top tercile of both) move +1.48 % over 3 bars (t 3.29, 605 days), while deep-on-light-volume cases move +0.27 % (t 1.00) and shallow-but-heavy cases −0.04 % (t −0.12). Over 12 hours (u12) the joint cell still shows +1.44 % (t 2.74).
- **F3:** The test's overall result is on the predicted side but diluted by the many weak breakouts. All breakouts together give +0.25 % (t 1.88, 1456 days) in the explore half, and the test gives +0.12 % (t 1.71, 2847 days). The Spearman correlation of the product with the 3-bar move is only 0.10, and the lowest forecast quintile is negative (−0.38 %, t −2.45).
- **F4:** In the strongest fifth, the move is large enough to pay for a trade. The total 3-bar move there is +1.58 % (t 3.42, 597 days), against a trade cost of 0.31 %. Across all cases the total move is only +0.20 %, 0.6 times the cost.
- **F5:** The top fifth points the same way in most of the data. Its mean is positive in every year from 2016 to 2021 (+0.06 % to +2.18 %) and in 9 of 11 coins (the exceptions are ATOM −0.14 % and GRT −2.23 %). It is absent in choppy markets (+0.07 %, t 0.17) and present in rising (+2.70 %, t 2.29) and falling (+1.13 %, t 3.20) ones.

## Ideas
- `137-01.b1_deep-heavy-breakout-more-coins` (from F3, F5): When a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise is larger the more the close clears that high, measured against the coin's average 4-hour range over the past 5 days, and the heavier the bar's volume against its bars of the past 5 days, both together.
- `137-01.b2_extreme-deep-heavy-breakout` (from F1, F2, F4): When a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise appears in the breakouts whose clearance of that high (measured against the coin's average 4-hour range over the past 5 days) times the bar's volume (against its bars of the past 5 days) is among the largest of the coin's recent breakouts, and it grows the further that product stands above the coin's usual breakout.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
