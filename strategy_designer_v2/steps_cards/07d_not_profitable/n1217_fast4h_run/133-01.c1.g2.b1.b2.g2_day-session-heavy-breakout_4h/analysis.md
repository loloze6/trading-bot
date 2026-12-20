---
line: 7.d confirmed, not profitable
backtest: 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h
idea tested: 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7433 USD
---
## Findings
- **F1:** The check fails only on Calmar (0.6685 against 0.75, yearly +14.3 % over 10.59 years). On the explore half (w1 to w18) the book has a Sharpe of 2.23, a yearly return of +28.6 % and a deepest fall of -8.9 %, for a Calmar of 3.2. So the shortfall comes from the check half (2022 onward), where step 5's main measure shrinks to +0.09 % per case against +0.47 % on every window. The book's gain per case over a cost of 0.31 % is thin there.
- **F2:** The deepest fall (-8.9 % in 27 days, w4, 2017) came while holding the coins was about flat (-0.9 %). In it, 67 % of the coin-days in a position were in a rising, agitated market. That box has the worst left tail among the cases (5th percentile -7.3 %, mean +0.58 %, t 1.91, 387 cases). The other deep falls (-6.1 % in w17 to w18, -5.8 % in w11 to w12) are slow, over 106 to 136 days, with only about 14 % of coin-days in a position.
- **F3:** A stop does not repair the falls. When the next bar closes back below the broken high, the full 3-bar move is -2.05 % (t -9.9, 398 cases), but the two bars after that close still gain +0.48 % (t 2.42, 312 days). Similarly, cases whose first bar falls more than 1 % lose -2.0 % over 3 bars (t -8.7, 529 cases). Exiting on that first failure would lock in the loss and give up the later rebound.
- **F4:** The move grows with the holding period. Over 24 hours (6 bars) the mean excess per case is +1.22 % (t 3.02, 1974 cases on 895 days), against +0.91 % (t 3.48) over 12 hours on the same cases. That is 3.9 times the 0.31 % cost of a trade instead of 2.9 times, with half as many trades for the same cases.
- **F5:** In a falling market the cases are as large and less risky. Their mean is +0.90 % (t 3.55, 561 cases on 279 days), with a standard deviation of 4.3 % and a 5th percentile of -4.4 %. Outside falling markets the mean is +0.92 % (t 2.66), with a standard deviation of 10.5 % and a 5th percentile of -6.6 %. The falling regime alone earns nothing: on the grid without the signal the mean is -0.01 % (t -0.14, 7161 cases). However, the book restricted to falling days has a Calmar of 1.85 (deepest fall -13.9 %) against 3.2 on all days in the explore half, so the tighter case tail did not yet carry over to the book.
- **F6:** Choppy markets carry the weakest cases: +0.32 % (t 1.19, 493 cases) against +0.90 % falling and +1.14 % rising. The choppy calm box earns 0.38 bps a coin-day against 7 to 16 bps in the other boxes. The grid without the signal is flat in every trend (choppy -0.04 %, rising +0.02 %).
- **F7:** The size grows with volume and depth, as the idea says, but the top quartiles are fat-tailed rather than reliable.

## Ideas
- `133-01.c1.g2.b1.b2.g2.d1_day-breakout-held-one-day` (from F1, F3, F4, F7): When a 4-hour bar opening between 04:00 and 12:00 UTC closes above the highest high of the coin's previous 24 hours on volume heavier than its bars of the previous five days, the price keeps rising over the next 24 hours. The rise is larger the heavier that volume and the further the close sits above that high.
- `133-01.c1.g2.b1.b2.g2.d2_falling-market-day-breakout` (from F2, F5, F6): In a falling market, when a 4-hour bar opening between 04:00 and 12:00 UTC closes above the highest high of the coin's previous 24 hours on volume heavier than its bars of the previous five days, the price keeps rising over the next 12 hours. The rise is larger the heavier that volume and the further the close sits above that high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
