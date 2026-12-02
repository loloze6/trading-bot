---
idea: 093-02_choppy-far-below-high-fall
brief: 093_choppy-distance-from-month-high-carries
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: a close below the coin's highest close of the past 30 days, in a choppy market -> kept: the percent distance of the close below its 30-day closing high; the choppy profile is added by code.
- Comparison: the distance from the 30-day high, further below against nearer -> kept: the distance itself grades the short position.
- Outcome: the further below, the larger the fall over the next 5 days -> kept: a short whose size grows with the distance, held 5 bars.
- Verdict transfer: yes: a short scaled by the distance below the 30-day high earns the idea's graded fall, and fails if larger distances are not followed by larger falls.
Forecast: The forecast is the percent distance of today's close below the highest close of the last 30 daily bars, today included (DistanceFromHighComponent, period 30, source close). It is standardised against its own last 60 values, so a usual distance gives about -10. The distance is never positive, so the forecast is never positive. It is 0 at a new 30-day closing high and grows more negative, as a larger short, the further the close sits below that high, capped at -20. Each change is a bet held 5 bars. The choppy profile is added by code, so the book is flat outside choppy markets.
Config: 093-02_choppy-far-below-high-fall_1d_config.json
Regime: choppy (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 5 bars
- Main measure: On the non-overlapping 5-bar grid of each window, using bars with a recorded forecast, regress the coin's 5-day forward return minus that coin's mean 5-day return over all windows on the forecast (`post_pipeline_value` of dist_high). Measure the slope's t, with the cases of one day taken together.
- Supporting check: On the same grid, the drift-removed 5-day return of the third of cases with the most negative forecast is below that of the third nearest 0 (Welch's t below 0).
- Confirm: The slope is positive with t >= 2 (a deeper distance is followed by a larger fall beyond drift), and the supporting check's difference is negative.
- Reject: The slope is negative with t <= -2 (a deeper distance is followed by a rebound beyond drift).
- Inconclusive: A slope t between -2 and 2, or a confirming slope whose supporting check is not negative. At least 200 grid cases on at least 100 distinct days are needed; with fewer the result is inconclusive.
