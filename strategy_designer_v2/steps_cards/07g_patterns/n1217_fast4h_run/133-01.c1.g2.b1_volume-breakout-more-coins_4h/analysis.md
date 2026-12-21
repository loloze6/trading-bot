---
line: 7.g patterns
backtest: 133-01.c1.g2.b1_volume-breakout-more-coins_4h
idea tested: 133-01.c1.g2.b1_volume-breakout-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4404 USD
---
## Findings
- **F1:** Breakouts that close far beyond the prior 24-hour high keep rising, and the effect is in the depth rather than in breakouts as such. Depth is measured as the log distance of the close above the prior 6-bar high, in units of the coin's 30-bar standard deviation of 4h returns. The top quartile of depth gave a mean excess 12-hour return of +1.29 % (t 3.70, 299 cases, 201 days) in w1–w12 and +1.92 % (t 1.93, 346 cases, 196 days) in w13–w18. The three lower quartiles were between −0.36 % and +0.19 %, all with |t| < 1.7.
- **F2:** That deep-breakout move is about 4 to 6 times the 0.31 % cost of one trade. The tested signal's average total move was only 0.21 % per case, 0.7 times the cost. The money sits in the deep, heavy tail, and the forecast spreads its position across thin, shallow breakouts that lose (low volume, shallow: −0.26 %, t −1.77, 886 cases).
- **F3:** Depth and volume together carry the long breakout effect.
- **F4:** The deep-breakout continuation holds in every agitation state, so it needs no regime. The top-quartile-depth long averaged:
- **F5:** Downside breakdowns through the prior 24-hour low continue down only in calm markets. The top-depth-quartile breakdowns, read short, averaged:
- **F6:** The brief's own situation, a sweep that pierces the 24-hour extreme and closes back inside, shows no reversal.
- **F7:** The other angles showed nothing that stands out against the number of cuts looked at.

## Ideas
- `133-01.c1.g2.b1.g1_deep-heavy-breakout-continues` (from F1, F2, F3, F4): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours. The rise is larger the farther the close sits above that high, measured against the coin's usual 4-hour move over the previous five days, and the heavier the bar's volume is against those five days.
- `133-01.c1.g2.b1.g2_calm-deep-breakdown-continues` (from F5): In a calm market, when a 4-hour bar closes below the lowest low of the coin's previous 24 hours, the price keeps falling over the next 12 hours. The fall is larger the farther the close sits below that low, measured against the coin's usual 4-hour move over the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
