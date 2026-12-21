---
line: 7.g patterns
backtest: 137-01.b1_deep-heavy-breakout-more-coins_4h
idea tested: 137-01.b1_deep-heavy-breakout-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6099 USD
---
## Findings
- **F1:** Among breakout bars (close above the prior 24 hours' high), only the cell with the deepest third of clearance and the heaviest third of volume is followed by a clear rise: +1.89 % unusual 3-bar move (t 2.88, 539 cases on 344 days). The other eight depth × volume cells range from -0.40 % to +0.44 %, and shallow-light breakouts fall (-0.40 %, t -2.27, 475 cases).
- **F2:** Sorted by log(clearance) + log(volume ratio), breakouts in the lower four sextiles are flat or negative over 3 bars (from -0.44 % to +0.09 %). The top two sextiles rise +1.07 % (t 3.99, 432 cases) and +1.77 % (t 2.21, 433 cases). So the effect sits only in the upper end of the product, and the test's mean over all its cases diluted it to +0.13 % (t 1.76).
- **F3:** The deep-and-heavy rise is many times the 0.31 % cost of a trade: +1.89 % unusual over 3 bars, median +0.70 %, 60 % of cases up, 5 %-trimmed mean +1.20 %. It holds in both halves of the explore period: w1-w12 +1.49 % (t 3.32, 236 cases) and w13-w18 +2.21 % (t 1.97, 303 cases).
- **F4:** The top-product breakouts keep rising rather than giving back. The top sextile's unusual move is +1.16 % over 6 bars (t 1.84) and +1.70 % over 12 bars, 2 days (t 2.36, 426 cases). The next sextile's is +1.35 % over 6 bars (t 2.94) and +0.99 % over 12 bars (t 1.74).
- **F5:** By trend regime, deep-and-heavy breakouts rise in falling markets: +1.42 % over 3 bars, t 3.28, 159 cases on 100 days. They also rise in rising markets: +3.68 %, t 2.19, 198 cases. They do nothing in choppy markets: +0.14 %, t 0.26, 148 cases.
- **F6:** By coin, the deep-and-heavy rise is clear on:
- **F7:** Across all bars, the middle deciles of the coin's one-day return scaled by its 4-hour volatility (deciles 5-7) are followed by an unusual 6-bar move of -0.42 % (t -2.90, 3266 cases) in w1-w12 and -0.49 % (t -2.38) in w13-w18; decile 6 alone is -0.62 % (t -3.93). The extreme deciles are positive. This pattern is not graded in one direction, so it gives no idea here.

## Ideas
- `137-01.b1.g1_deep-heavy-breakout-two-days` (from F1, F2, F3, F4): When a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 2 days. The rise grows steeply as the clearance (measured against the coin's average 4-hour range over the past 5 days) and the bar's volume (against its bars of the past 5 days) both stand far above their usual levels together.
- `137-01.b1.g2_falling-market-deep-breakout` (from F1, F5, F3): In a falling market, when a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise is larger the more the close clears that high (measured against the coin's average 4-hour range over the past 5 days) and the heavier the bar's volume against its bars of the past 5 days, both together.
- `137-01.b1.g3_rising-market-deep-breakout` (from F1, F5, F3): In a rising market, when a 4-hour bar closes above the highest price of the coin's previous 24 hours, the price rises over the next 12 hours. The rise is larger the more the close clears that high (measured against the coin's average 4-hour range over the past 5 days) and the heavier the bar's volume against its bars of the past 5 days, both together.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
