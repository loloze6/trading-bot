---
line: 7.b inconclusive
backtest: 099-01.b1_high-close-fade-more-coins_1d
idea tested: 099-01.b1_high-close-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4137 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but stops short of the bar: the top-minus-bottom tercile difference is -0.59 % over 2 days with Welch t -1.82 (482 / 460 / 506 grid cases); in the explore half the same split within each coin-window gives t -3.33 (low tercile +1.98 %, high -0.37 %), and the unusual move falls steadily across close-location quintiles (+1.32 %, +1.19 %, +0.41 %, -0.76 %, -1.09 %, about 92 cases each).
- **F2:** The effect sits at the plan's own 2-day horizon and nowhere else: the top-minus-bottom quintile t is -0.19 at 1 day, -2.52 at 2 days, -1.82 at 3 days, +1.30 at 5 days and -0.89 at 10 days (458 cases at 2 days, 90 at 10 days). So the test measured the idea where it shows.
- **F3:** The effect is specific to the brief's regime: the high-minus-low tercile 2-day difference is -2.23 % with t -2.93 in rising calm (458 cases), against +1.44 % with t +1.92 in rising agitated (628) and +0.17 % with t +0.20 in falling calm (382).
- **F4:** The effect is too small to show clearly in this data, and most of it is on the long side, not the short one:
- **F5:** The effect points the same way everywhere it can be seen, but there are few cases:
- **F6:** The relation is ordered on both up days and down days. On up days the terciles go +1.38 %, -0.47 %, -1.23 % (unusual; t -2.54 high vs low). On down days they go +1.70 %, +0.61 %, -0.45 % (t -0.93). The weaker result is therefore not one side of the day hiding the effect.

## Ideas
- `099-01.b1.b1_high-close-fade-all-coins` (from F1, F2, F3, F5): In a rising, calm market, the nearer a coin's daily close sits to the top of that day's high-low range, on any day whether up or down, the larger the coin's fall over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
