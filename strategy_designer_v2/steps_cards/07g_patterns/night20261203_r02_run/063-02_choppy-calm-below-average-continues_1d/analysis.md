---
line: 7.g patterns
backtest: 063-02_choppy-calm-below-average-continues_1d
idea tested: 063-02_choppy-calm-below-average-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3793 USD
---
## Findings
- **F1:** In choppy calm bars, a coin's position inside its past 20-day high-low range grades its excess return. Over 10 days the lowest third of range positions is followed by -9.09 % against the coin's drift, the middle third by -2.92 % and the top third by -0.39 %. The slope t is 2.04 on 41 non-overlapping cases, and 2.45 on 28 day means. Over 5 days the same thirds read -4.53 %, -1.42 % and -0.24 % (t 2.33, 82 cases; t 1.96 on 56 day means).
- **F2:** Sorted into quartiles of 20-day range position, the total 10-day return in choppy calm runs -6.57 %, -5.17 %, +2.85 % and +3.58 % (about 10 cases each). The bottom quartile's total fall is about 19 times the 0.34 % cost of a trade, against a per-case total move of only +0.62 % for the tested idea.
- **F3:** The grading does not rest on one coin or one era. Over 5 days the correlation of range position with excess return is +0.31 for BTC (26 cases), +0.10 for LTC (34) and +0.33 for XMR (18); only ADA, with 4 cases, goes the other way. It is +0.37 up to 2019 (23 cases) and +0.22 from 2020 (59 cases), and in every group the lower half of the range is followed by a fall of 3.4 % to 6.1 %.
- **F4:** The same grading holds with a 40-day range: over 10 days the thirds read -10.99 %, -5.94 % and -2.09 % (t 2.10 on 30 cases; t 2.26 on 20 day means). It fades with a 60-day range (t 1.18 to 1.56). The distance above the 20-day low, scaled by daily swings, is weaker (t 0.78 to 1.54).
- **F5:** The raw swing-scaled distance from the 20-day average, without the plan's standardisation against its own past 60 values, points the idea's way. Over 5 days its lowest third is followed by -4.45 % against drift and its top third by -0.35 % (corr 0.21, t 1.92, 82 cases). The standardised, clipped forecast that was tested gave a slope t of -0.80, so the transform may have blurred the stretch.
- **F6:** The choppy calm regime itself carries a negative excess drift for these coins: -3.1 % to -5.5 % per 10 days on every coin with at least 12 cases (t -2.98, 48 cases).
- **F7:** These patterns are only borderline after many angles. About 40 feature-horizon pairs were examined, and the weekday, one-day-shock, close-in-bar and volume angles showed nothing beyond t 1.1. So the range-position pattern stands out only through its consistency across coins, eras and range lengths, not through its size of t alone.

## Ideas
- `063-02.g1_choppy-calm-low-range-fall` (from F1, F2, F3, F4, F7): In a choppy, calm market, the lower a coin's close stands inside its own 20-day high-low range, the larger its fall over the next 10 days.
- `063-02.g2_raw-stretch-below-average` (from F5, F6, F7): In a choppy, calm market, the farther a coin's close stands below its 20-day average price, in units of its 20-day standard deviation of daily returns, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
