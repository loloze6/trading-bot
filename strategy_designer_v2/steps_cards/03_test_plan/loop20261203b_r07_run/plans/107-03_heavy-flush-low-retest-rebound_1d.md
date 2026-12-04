---
idea: 107-03_heavy-flush-low-retest-rebound
brief: 107_choppy-agitated-light-volume-retest
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 85ae75332ca5
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a light-volume return to the 30-day low's area, not closing well below it -> kept: a regime rule requires today's volume below the low day's, and the close within 2 % of the low (the catalogue's default band).
- Comparison: the low day's volume against its average over the 20 days before it -> kept: volume[j] / mean(volume[j-20..j-1]) grades the position.
- Outcome: price rises over the next 5 days, more after a heavier low -> kept: long only, held 5 bars, sized by the low day's volume ratio.
- Verdict transfer: yes: the book is long only on light retests near the low, inside choppy agitated bars, and sized by the idea's own ratio.
Forecast: The forecast is non-zero only on bars where two conditions hold: - today's volume is below that of the day that made the prior 30-day low (`PriorLowRetestVolumeShrinkComponent` > 0, which also requires the close to be no more than 2 % below that low); - the close is no more than 2 % above that low. The code adds the choppy agitated regime on top of these. On those bars the forecast is `PriorLowBarVolumeRatioComponent` (period 30, volume_period 20): the low day's volume over its mean in the 20 days before it, put on its own past scale by `standardise` (window 61, min_periods 20). It is always positive, about +10 for a usual ratio and up to +20 for a heavy flush. It grows continuously with how heavy the low day traded. It is 0 on every other bar.
Config: 107-03_heavy-flush-low-retest-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The excess return over the next 5 bars, measured on each case (a rise of the forecast of at least 2 points, read once per 5-bar grid cell, inside one window). The excess is the coin's 5-bar return minus the coin's mean 5-bar return over all windows, on non-overlapping stretches. The t of its mean takes each day's cases together.
- Supporting check: Split the cases by their forecast. The mean excess return of cases above the median forecast, minus that of cases below it, must be positive.
- Confirm: Mean excess return > 0 with t ≥ 2, and the supporting check is positive.
- Reject: Mean excess return < 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming main measure whose supporting check is not positive. Fewer than 30 case-days is inconclusive whatever the t.
