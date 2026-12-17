---
idea: 133-02_much-tested-high-gives-way
brief: 133_repeated-tests-wear-out-levels
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the close comes back up to a past 90-day high that has turned the price down several times -> adapted: a regime condition, on only when at least 3 swing highs (side 2) cluster within 2 % of the nearest swing high at or above the close, and the close sits within 2 % below it (the convention band).
- Comparison: the more often the high was tested before, the larger the rise -> kept: inside the regime the forecast is graded by the number of tests of that level.
- Outcome: the coin rises over the next 5 days -> kept: long, held 5 bars on daily bars.
- Verdict transfer: yes: the book is long only at a much-tested high reached from below, sized by its test count, so its 5-day excess return tests the idea's claim directly.
Forecast: The forecast is zero outside the situation. The regime detector selects a bar only when two conditions both hold. First, the 90-bar swing-high cluster count is 3 or more. That count is the number of swing highs (side 2) within 2 % of the lowest swing high at or above the close. Second, the close is within 2 % below that high: the swing-high proximity is at least 1/3. On those bars the forecast is the cluster count itself, standardised against its own past 90 values (min 22). It is always positive, so the book is always long, and it is larger the more often the level was tested.
Config: 133-02_much-tested-high-gives-way_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The mean 5-bar return after each case, minus the coin's mean 5-bar return over all windows. A case is a long bet: the forecast rises by 2 or more points inside the regime. Cases are read on the non-overlapping 5-bar grid, and their t is taken with the cases of one day pooled.
- Supporting check: Compare cases whose test count (`tests` last_history_value) is above the median count of all cases with those at or below it. The higher-count group must have the larger mean excess 5-bar return: the difference must be above 0.
- Confirm: The mean excess return is positive with t >= 2, and the supporting check passes.
- Reject: The mean excess return is negative with t <= -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. A positive main result with a failed check is also inconclusive. At least 30 independent cases are needed, on at least 30 distinct days; fewer cases is inconclusive.
