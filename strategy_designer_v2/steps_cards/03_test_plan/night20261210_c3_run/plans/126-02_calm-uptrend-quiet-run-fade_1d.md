---
idea: 126-02_calm-uptrend-quiet-run-fade
brief: 126_rising-calm-thin-volume-stretch-fade
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6b8ca6152a94
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a run of consecutive days, each on volume below the 20-day average volume, in a rising calm market -> adapted: "after the run" made "while the run lasts"; a run of 2 or more days is a regime condition, and the forecast is graded by the run's length inside it.
- Comparison: each day's volume against the coin's 20-day average volume -> kept
- Outcome: the price falls over the next 2 days, more the longer the run -> kept
- Verdict transfer: yes: the book shorts only during runs of 2 or more quiet days, sized by run length, and holds for 2 days, so a confirm or reject is about the idea itself.
Forecast: `VolumeBelowAverageStreakComponent` (period 20, exclude_current 0, max_bars 60) counts the consecutive days, up to today, whose volume was under their 20-day mean. The regime detector selects `mean_reversion` only when this count is 2 or more; every other bar is flat. Inside that regime the forecast is the same count, standardised (window 60, min_periods 20) and negated. So it is short only, never positive, and its size grows with every further quiet day, up to the cap of 20. The header's rising-calm regime is added by code.
Config: 126-02_calm-uptrend-quiet-run-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The coin's 2-day return after each case, minus the coin's mean 2-day return over all its windows, taken in the short direction. A case is a bar where the forecast is below 0, on the non-overlapping 2-bar grid of each window. The measure is the mean of this excess fall and its t, with cases on the same day counted together.
- Supporting check: The slope of a case's excess fall on its absolute forecast (run length) is above 0.
- Confirm: The mean excess fall is above 0 with t ≥ 2, and the slope check is positive.
- Reject: The mean excess fall is below 0 with t ≤ -2, meaning thin runs are followed by rises above the coin's drift.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with a slope that is not positive. At least 30 independent cases (days) are needed; fewer is inconclusive.
