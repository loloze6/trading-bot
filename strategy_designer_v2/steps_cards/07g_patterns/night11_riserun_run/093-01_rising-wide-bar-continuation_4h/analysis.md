---
line: 7.g patterns
backtest: 093-01_rising-wide-bar-continuation_4h
idea tested: 093-01_rising-wide-bar-continuation
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4355 USD
---
## Findings
- **F1:** In rising markets the tested effect sits mostly at the narrow end. The narrowest fifth of 4h bars by range against its 14-day mean range is followed by a next-day return of −0.77 % against the coin's normal drift (median −0.59 %, t −3.41 with each day's cases taken together, 948 cases on 573 days). The second-narrowest fifth gives −0.24 % (t −1.15). The widest fifth gives +1.77 %, but its median is −0.17 % and its t only 1.65 (534 days), so a few large outliers carry that mean.
- **F2:** The fall after narrow bars in rising markets has the same sign in every year from 2016 to 2021: −0.23 % to −1.36 %, with t −2.06 in 2020 and −2.26 in 2021. It also has the same sign on all 7 coins with enough cases: DOGE −2.86 % (t −4.64, 108 cases), ADA −1.61 % (t −2.49), ZEC −0.93 % (t −2.00), BTC −0.15 %, ETH −0.40 %, TRX −0.59 % and XMR −0.07 %.
- **F3:** In rising markets the next day's excess return grows with the logarithm of the width ratio (slope +0.0108, t 2.67 with days taken together, 4738 cases on 1484 days). It does not grow with the width signed by the close (slope −0.0003, t −0.06). Outside rising markets the width has no slope at all (+0.000125, t 0.13, 4559 cases). The lean is therefore graded in width and independent of the close, but its reliable part is the fall after narrow bars.
- **F4:** Among the two widest fifths in rising markets, the outcome depends on where the bar closed. Bars closing in the middle third of their range give +1.37 % (median +0.62 %, t 3.44, 373 days). Bars closing in the low third give +0.08 % (t 0.17) and bars closing in the high third give +1.49 % with a median of −0.02 % (t 1.13). Only the mid-close wide bars carry a steady lift. I tested three close groups, so this stands out only moderately.
- **F5:** Outside rising markets the 1-day return reverts. The slope of the next-day excess on the vol-scaled 1-day return is −0.0045 (t −2.23) in falling markets and −0.0004 (t −0.15) in choppy markets. The top fifth of 1-day returns there is followed by −0.62 % (t −2.65). This is the falling-market fade of bounces that the map already holds (11 falling short strategies, 16 falling agitated long), so it is not a discovery.
- **F6:** The book's size sits right at the cost of a trade. The unusual move per case is +0.23 % (t 1.66) against a 0.24 % trade cost, and the book's Sharpe of 1.269 falls 0.021 short of holding's. That is consistent with F1: being long on all bars of a rising market collects the drift, and the timing edge sits on the bars the book holds least, the narrow ones.

## Ideas
- `093-01.g2_rising-wide-indecisive-bar-lift` (from F3, F4): In a rising market, the wider a 4-hour bar's high-to-low range is against the coin's average 4-hour range over the past 14 days, and the closer its close sits to the middle of that range, the larger the coin's rise over the next day.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `093-01.g1_rising-narrow-bar-fade` (from F1, F2, F3, F6): In a rising market, the narrower a 4-hour bar's high-to-low range is against the coin's average 4-hour range over the past 14 days, the larger the coin's fall below its normal drift over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
