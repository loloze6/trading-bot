---
line: 7.b inconclusive
backtest: 133-01.c1.g2_heavy-volume-high-break-continues_4h
idea tested: 133-01.c1.g2_heavy-volume-high-break-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.4044 USD
---
## Findings
- **F1:** The tested breakout-continuation lean is on the predicted side but too small for this data to settle: per case over 3 bars, the unusual move is +0.13 % (t 1.86 with one day's cases pooled, 13,546 cases on 2,892 days). In my 3-bar grid on the explore half, breakouts give +28 bp (t 2.27, 5,646 cases, 1,506 days). At 1, 6 and 12 hours' horizons the same breakouts give -0.4 bp, +7 bp and +8 bp, with t between -0.1 and 0.4. So the effect sits at the plan's 12-hour horizon and nowhere else.
- **F2:** The effect grows steadily with the breakout bar's volume against the prior five days, as the idea says. By volume quintile, the unusual 3-bar move is -19, -17, +8, +32 and +118 bp, with t -1.27, -1.12, 0.51, 1.97 and 2.65 (about 1,085 cases each). Only the top quintile's total move (+136 bp) is well above the 0.31 % a trade costs.
- **F3:** The effect also grows with how far the close sits beyond the prior 24-hour high, measured in recent bar ranges. By depth quintile it is -29, -9, -12, +44 and +129 bp, with t -1.99, -0.61, -0.77, 2.52 and 2.97. So the weak average mixes deep, heavy breakouts with shallow ones that slightly reverse.
- **F4:** The lean is mixed across coins and windows, which is why the pooled t stays under 2. ADA, BCH and XRP are positive with t 2.13, 2.15 and 2.36. GRT is negative (-107 bp, t -2.27), and ATOM and ZEC are near 0. Across windows the move runs from -52 bp (w18, t -1.95) to +172 bp (w16, t 2.06).
- **F5:** By regime, the move is largest in rising markets: +46 bp in rising agitated (t 2.37, 1,052 cases) and +119 bp in rising with the agitation not yet settled (t 1.73). It is negative in choppy markets (-24 bp and -26 bp, with t -0.60 and -1.35). The brief's own sweep-and-reclaim situation shows no reversal at 3 bars (+3 bp, t 0.33) and none at 6 hours (-21 bp, t -1.45).
- **F6:** Several available coins were not in the test (ETH, XMR, LINK, TRX, UNI, AVAX, SOL, NEAR, SUI, TAO, ONDO). INJ was named but did not run. More cases on the same 4h bars and folds can therefore lift a t that is +1.86 on the predicted side.

## Ideas
- `133-01.c1.g2.b1_volume-breakout-more-coins` (from F1, F2, F4, F6): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours. The rise is larger the heavier the bar's volume is against the coin's bars of the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
