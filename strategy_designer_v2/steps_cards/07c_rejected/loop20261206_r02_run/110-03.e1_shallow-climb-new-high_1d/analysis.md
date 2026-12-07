---
line: 7.c no effect
backtest: 110-03.e1_shallow-climb-new-high_1d
idea tested: 110-03.e1_shallow-climb-new-high
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7645 USD
---
## Findings
- **F1:** In rising calm markets, a close above the prior 60-day closing high rises far more than the coin's other rising-calm days, at every horizon. Over 10 days the excess return is +12.6 % (t 2.30, 33 cases on 31 days), against −1.0 % for the non-breakout days (t −0.61, 165 cases). Over 5 days it is +7.3 % (t 2.18, 49 cases), and over 20 days +17.3 % (t 1.97, 19 cases). So the brief's breakout effect is in the data.
- **F2:** The test's grading runs the wrong way, so the test measured the weakest slice. Among rising-calm breakouts, the third with the smallest 20-day run-up (median 1.05 usual 20-day moves) gains +0.1 % over 5 days (t 0.07, 16 cases). The third with the largest run-up (median 3.65 usual moves) gains +15.9 % (t 1.78, 17 cases). The rank correlation of run-up with excess return is positive at all three horizons (+0.09, +0.15, +0.22). This matches the verdict's negative forecast slope (−0.021).
- **F3:** The plan's forecast is zero once the run-up reaches one usual 20-day move. Even the lowest run-up third has a median of 1.04 usual moves, so most breakouts got no position. The book was in a position on only 12 % of regime days, and its test kept just 38 cases with t 0.60.
- **F4:** On every rising-calm day, the longer since the coin last closed at or above today's close, the larger the 10-day excess return, though not in a straight line:
- **F5:** The breakout effect is concentrated, so it may not hold on the check windows. Over 10 days, ETH gains +21.0 % (t 2.37, 9 cases) and XRP +51.5 % (4 cases), but BTC only +0.4 % (t 0.16, 15 cases). By year, 2017 gains +33.1 % (t 3.09) and 2020 +15.2 % (t 1.81), while 2016 shows −0.4 % and 2021 shows −11.3 % (3 cases).
- **F6:** Many rising-calm breakouts close back below the old 60-day high at some point afterwards: 48 % within 10 days and 63 % within 20 days. The gain therefore comes with deep pullbacks rather than a clean extension. The move per case (total +18.2 % over 10 days in F1) is still about 57 times the 0.32 % cost of a trade.

## Ideas
- `110-03.e1.c1_strong-run-new-high-continuation` (from F1, F2, F3, F5): In a rising, calm market, when a coin closes above the highest close of its prior 60 days, it rises over the next 10 days, and the larger its 20-day gain on the way to that close (counted in its usual 20-day moves), the larger the rise.
- `110-03.e1.c2_long-stood-level-clearance-rise` (from F4, F1, F6): In a rising, calm market, the longer it has been since a coin last closed at or above today's close, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
