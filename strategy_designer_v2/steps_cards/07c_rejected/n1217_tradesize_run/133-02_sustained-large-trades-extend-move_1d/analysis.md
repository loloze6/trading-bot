---
line: 7.c no effect
backtest: 133-02_sustained-large-trades-extend-move_1d
idea tested: 133-02_sustained-large-trades-extend-move
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4220 USD
---
## Findings
- **F1:** The tested situation did not continue; it slightly reversed: with 3 or more days of average trade size above its 30-day norm, the signed 5-day excess return was -0.76 % (t -0.63, 149 cases on 103 days) and -0.42 % over 1 day (t -1.81, 775 cases on 554 days), and step 5's size was -0.49 % per case (t -1.57) against a 0.34 % cost per trade.
- **F2:** The market did the opposite of the idea across all 3-day moves: the signed excess return, in units of the coin's usual move, falls as the 3-day mean of the trade-size ratio rises, with a slope of -0.34 over 3 days (t -3.34, 1495 cases), -0.40 over 5 days (t -2.95, 874 cases) and -0.39 over 10 days (t -1.97, 406 cases).
- **F3:** Moves made on many small trades continued rather than gave back, against the brief's second claim; the crowd measure is the log of the trade-count ratio minus the log of the trade-size ratio. Its slope was +0.10 over 3 days (t 2.48), +0.13 over 5 days (t 2.51) and +0.31 over 10 days (t 3.71).
- **F4:** The crowd effect is graded and grows with the horizon:
- **F5:** The continuation of crowd moves sits on the long side: over 5 days the slope is +0.21 after 3-day rises (t 2.90, 427 cases) against +0.03 after 3-day falls (t 0.41, 447 cases).
- **F6:** The crowd effect is not even across time and coins:
- **F7:** The crowd slope holds in both kinds of agitation, so it names no regime: over 5 days it is 0.197 in calm markets (t 2.59, 278 cases) and 0.200 in agitated ones (t 1.80, 208 cases).

## Ideas
- `133-02.c1_crowd-driven-rises-keep-going` (from F3, F4, F5, F6, F7): A coin's 3-day rise made while its daily trade count runs above its own 30-day norm and its average trade size runs below its own 30-day norm keeps rising over the next 10 days; the larger the excess of trades over trade size, the larger the further rise.
- `133-02.c2_large-trade-moves-partly-reverse` (from F1, F2): A coin's 3-day move made while its average trade size runs above its own 30-day norm is partly given back over the next 3 days; the further the trade size stands above its norm across the move's days, the larger the giveback.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
