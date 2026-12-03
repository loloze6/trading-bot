---
line: 7.d confirmed, not profitable
backtest: 093-01_rising-wide-bar-continuation_4h
idea tested: 093-01_rising-wide-bar-continuation
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6691 USD
---
## Findings
- **F1:** The check failed on Sharpe minus holding's Sharpe (-0.021), and the cause is that the book is long on narrow bars, where the coin lags its drift. In the rising profile, the bottom width fifth (range under 0.54 of the 14-day mean) is followed over 6 bars by -0.79 % against drift (t -4.53, 976 cases), and the second fifth by -0.22 % (t -1.32). Yet the book still holds 0.29 and 0.40 of the book on these bars, against 0.73 on the top fifth. This is because the standardised forecast of an always-positive ratio sits near +10 on an average bar.
- **F2:** Holding only after bars at or above the median width (ratio ≥ 1.02, held 6 bars, vol-sized, 0.12 % per side) turns the explore-half book from a Sharpe of 1.41 into 1.87, against holding's 1.60. Its turnover falls from 0.047 to 0.011 per bar and its daily standard deviation from 1.97 % to 1.16 %. A graded book that uses only the excess over the median reaches 1.76.
- **F3:** The effect sits in bars wider than usual, and its size there covers the cost while the whole signal's does not. Bars at or above the median width are followed by +0.82 % against drift (t 2.06, 2568 cases; +0.41 % with 1 % tails clipped), bars below it by -0.43 % (t -3.92, 2301 cases). The whole signal's unusual move is +0.23 % against a 0.24 % trade cost.
- **F4:** The top width fifth's mean of +1.71 % rests on a fat tail. Its median is -0.17 %, its 1 %-clipped mean +0.60 % and its share of positive cases 0.49. DOGE's top fifth alone gives +17.9 %, so a book sized linearly up to the widest bars buys mostly noise.
- **F5:** Among wide bars, the lift depends on where the bar closed in its range, against the brief's "whichever way it closed":
- **F6:** The close-location condition is not an effect of its own. Bars closing in the upper two thirds but narrower than the median are followed by -0.43 % (t -3.08, 1436 cases), so it only sharpens the wide-bar effect. A book on wide bars with that close reaches a Sharpe of 1.90 against 1.87 without it.
- **F7:** The effect also shows over 4 days. Top-fifth bars in the rising profile are followed by +2.54 % against drift over 24 bars (t 2.09, 241 cases), against -0.71 % to +0.69 % for the middle fifths. This is a move ten times the trade cost.
- **F8:** The profile holds. Outside rising markets the top width fifth is followed by +0.03 % (t 0.17), against +1.71 % inside. Within the rising profile:

## Ideas
- `093-01.d1_rising-excess-width-bar-lift` (from F1, F2, F3, F4): In a rising market, the further a 4-hour bar's high-to-low range exceeds the coin's average 4-hour range over the past 14 days, the larger the coin's rise over the next day, whichever way the bar closed.
- `093-01.d2_rising-wide-bar-closing-high` (from F5, F6, F3): In a rising market, the wider a 4-hour bar's high-to-low range is against the coin's average 4-hour range over the past 14 days, the larger the coin's rise over the next day, when the bar closed in the upper two thirds of its range.
- `093-01.d3_rising-wide-bar-four-day-lift` (from F7, F3, F8): In a rising market, the wider a 4-hour bar's high-to-low range is against the coin's average 4-hour range over the past 14 days, the larger the coin's rise over the next four days, whichever way the bar closed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
