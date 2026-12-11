---
line: 7.g patterns
backtest: 096-02.c2.g2_calm-uptrend-wide-day-decline_1d
idea tested: 096-02.c2.g2_calm-uptrend-wide-day-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4293 USD
---
## Findings
- **F1:** In rising calm markets, how far a coin's close sits below its 20-day high, in its own daily moves, predicts its excess return. The slope is +0.017 at 5 days (t 2.66, 233 cases, 132 days), +0.029 at 10 days (t 2.36, 115 cases, 64 days) and +0.076 at 15 days (t 3.43, 66 cases, 40 days), with the 10- and 40-day highs giving the same sign (t 1.72 to 3.35). So the deeper the pullback, the lower the return that follows.
- **F2:** The pullback pattern is held on its short side in only one place. The deepest fifth of pullbacks (mean 5.1 daily moves below the 20-day high) fell 2.9 % over 10 days, 6.6 % below drift, and 58 % of them fell. The next three fifths ranged from -0.3 % to +4.1 % excess, and the fifth nearest the high gained 10.4 % excess, with 19 % of them falling. The quintiles are not monotone, and most of the slope comes from the near-high side.
- **F3:** The pullback slope at 10 days survives leaving out any one window (t 1.93 to 2.49). It is not shown within any single coin (BTC t 1.57 on 37 cases, ETH t 1.69 on 35; the other coins have under 25 cases) or any single year (2020 t 1.73, 2021 t -0.10).
- **F4:** The tested idea's own situation points the other way. In rising calm, the rank of a day's width against its 20-day return swing has a positive slope on excess return at every horizon (3 days t +1.82, 5 days t +1.23, 15 days t +1.01): wider days are followed by relatively higher prices, not a decline.
- **F5:** The brief's exact situation shows no effect at any horizon. On down days, width times nearness of the close to the low gives a slope of t +0.04 at 5 days (113 cases), -0.28 at 10 days (58) and -1.14 at 15 days (38). By quintile of this shock, the two strongest fifths fell 1.8 % and 1.7 % below drift over 5 days, against +0.5 % to +3.3 % for the weaker fifths, but that is not graded and not distinguishable from chance.
- **F6:** Shorting in rising calm fights the drift. The coins' excess return over all rising calm grid bars is positive (+0.6 % at 5 days, +1.2 % at 15 days), the normal 15-day drift against the short is -2.71 %, and the book lost in 10 of 18 windows (w2 -1.40 %, w3 -1.30 % a day), ending with a Sharpe of -1.98.
- **F7:** The other angles showed nothing that stands out after about 40 tests:

## Ideas
- No ideas: The brief's situation (a wide down day closing near its low in a rising calm market) is followed by no graded decline at any horizon (F4, F5), so its effect is not in the data. The one pattern that stands out, that deeper pullbacks below the 20-day high do worse (F1, F2), is mostly carried by near-high coins rising, is weak on the short side, and only repeats nearness-to-high ideas the map already holds on both sides in rising calm (034-01, 034-01.b1, 035-01.b1, 058-02.b1.b2.b1.b2.b1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
