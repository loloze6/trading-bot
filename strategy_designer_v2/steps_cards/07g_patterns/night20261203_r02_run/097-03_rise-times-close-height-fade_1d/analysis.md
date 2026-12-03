---
line: 7.g patterns
backtest: 097-03_rise-times-close-height-fade_1d
idea tested: 097-03_rise-times-close-height-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4126 USD
---
## Findings
- **F1:** On the non-overlapping 2-day grid inside choppy calm (244 cells; 4 coins in the explore half: BTC, LTC, XMR, ADA), the day's rise measured in 30-day average daily ranges is graded against the next 2 days' unusual move in the short direction. The lowest tercile gives -0.45 %, the middle +0.29 % and the top +2.27 % (t 3.50). Spearman is 0.216 (p 0.002, 202 cells). This is the strongest of the 12 features looked at.
- **F2:** How high the day closes in its own range is graded the same way, with terciles of +0.38 %, +0.06 % and +2.24 % (top t 3.43; Spearman 0.175, p 0.006). Days with a smaller upper shadow fade more: the upper shadow in average ranges gives +1.88 % for the lowest tercile (t 2.39) against -0.06 % for the highest (Spearman -0.165, p 0.019).
- **F3:** The length of the current run of consecutive up closes is also graded, with terciles of +0.39 %, +0.53 % and +1.77 % (top t 3.14; Spearman 0.163, p 0.011). The 5-, 10- and 20-day returns, the distance to the 20-day high or low, the day's range and volume show no gradient (all |Spearman| ≤ 0.09, p ≥ 0.13).
- **F4:** The top-tercile fade of about 2.2 % over 2 days is about 6.5 times the 0.34 % cost of a trade. Yet the tested product forecast, standardised over its own past 60 values and read on rises of at least 2 points, had a unusual move of only +0.04 % per case (t 0.12, 498 days) and a book at -17.7 bps a day in a position. The raw grading against the coin's usual range is therefore lost by the forecast's relative standardisation and its case definition. This is not shown to be lost in the market.
- **F5:** All choppy calm cells together fade +0.90 % beyond the coins' all-window drift (t 2.38, 244 cells). The fade is positive in every year (2016 to 2021, +0.47 % to +4.9 %) and on 6 of 7 weekdays, with no weekday standing out (all |t| < 1.7). The graded effects in F1 to F3 come on top of this regime-wide drift: the gap between the top and bottom tercile is about 2.7 points.

## Ideas
- `097-03.g1_choppy-calm-range-scaled-rise-fade` (from F1, F4, F5): In a choppy, calm market, an up day is followed by a fall over the next 2 days that grows with the day's rise measured against the coin's 30-day average daily range: the larger the rise in usual ranges, the larger the fall.
- `097-03.g2_choppy-calm-clean-high-close-fade` (from F2, F4): In a choppy, calm market, an up day falls back over the next 2 days more the higher it closes in its own range, that is the smaller the upper shadow it leaves against the coin's 30-day average daily range.
- `097-03.g3_choppy-calm-up-run-fade` (from F3, F5): In a choppy, calm market, the longer the run of consecutive up daily closes at a day's close, the larger the fall over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
