---
line: 7.b inconclusive
backtest: 093-02_choppy-far-below-high-fall_1d
idea tested: 093-02_choppy-far-below-high-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5244 USD
---
## Findings
- **F1:** Step 5's slope of the drift-removed 5-day return on the forecast is on the idea's side, +0.00162, but its day-clustered t is 1.52, short of the bar of 2, on 1140 grid cases over 408 days; the supporting check passed (deepest third minus nearest third, Welch t -2.05).
- **F2:** On the explore half (w1–w18), in choppy bars over 5 days, the raw distance below the 30-day closing high grades the drift-removed return more clearly than the standardised forecast: slope t 2.08 day-clustered (216 cases, 119 days); t 2.28 with returns winsorised and 2.32 without DOGE; the forecast gives t 1.82. The two correlate at 0.86, so standardising against the last 60 values weakens the reading.
- **F3:** In choppy bars the effect points the same way across the range of distance:
- **F4:** Outside choppy markets there is no grading: the 5-day slope t is -0.24 on 1261 cases. The drift-removed return of the deepest distance quintile is +1.0 % against +1.9 % for the nearest quintile. This fits the brief's reason that the effect belongs to flat markets.
- **F5:** The slope is positive on most coins with enough cases, but each coin has at most 50 choppy 5-day cases, so no coin alone is clear:
- **F6:** The slope is positive in 2020 (t 3.22, 73 cases) and 2021 (t 1.60, 88 cases), flat in 2019 (t -0.13, 38 cases); 2017 and 2018 have under 15 cases each.
- **F7:** Step 5's size of the idea is tiny: an unusual move of +0.08 % per case (t 0.18, 864 days), or 0.004 of a usual 5-day move of 12.57 %, against a cost of 0.37 % per trade. The graded slope is where the evidence lies, not a mean move, and it needs more coins in choppy markets to be told from noise.

## Ideas
- `093-02.b1_choppy-far-below-high-fall-wider` (from F1, F2, F3, F5): In a choppy market, the further a coin's close is below its highest close of the past 30 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
