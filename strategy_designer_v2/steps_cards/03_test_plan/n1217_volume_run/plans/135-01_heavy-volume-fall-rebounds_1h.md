---
idea: 135-01_heavy-volume-fall-rebounds
brief: 135_total-volume-not-shape-fall-rebound
data-instruments: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 24-hour fall -> kept: the 24-bar return below zero; the forecast is exactly 0 on any bar without a fall.
- Comparison: the fall against the usual daily swing over 30 days, and the 24-hour volume against the average day over 30 days -> kept: the fall is counted in mean absolute 24-bar moves over 720 bars, the volume as the last 24 bars' mean over the 720 bars before them, and the two are multiplied.
- Outcome: price rebounds (rises) over the next two days, more for bigger and heavier falls -> kept: each bet is held 48 bars, long only.
- Verdict transfer: yes: the forecast is the idea's own product of fall size and volume, so its gains measure the idea's claimed rebound and nothing else.
Forecast: The one indicator is `RecentToPriorVolumeScaledReturnComponent` with period 24, window 720 and base_period 720. It multiplies two things. The first is the last 24 hours' return in usual 24-hour moves of the past 30 days. The second is the mean hourly volume of the last 24 hours over the mean of the 720 hours before them, which is the day's volume against the average day of the prior 30 days. The indicator is standardised over its past 500 values, then negated so that a fall reads positive, then clipped at 0 (long only). The forecast is 0 whenever the last 24 hours did not fall. It is positive after a fall, and it grows in proportion to the fall's size in usual daily moves times the day's volume multiple. It is never negative. There is no regime: the clip already keeps the book flat outside falls, and the edge is continuous at a zero fall.
Config: 135-01_heavy-volume-fall-rebounds_1h_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 48 bars
- Main measure: The slope of the coin's 48-bar forward return, less its holding drift (the coin's mean 48-bar return over all windows), regressed on the forecast. It uses cases with forecast > 0 on each window's non-overlapping 48-bar grid. The t is computed with the cases of one day summed together.
- Supporting check: The mean drift-adjusted 48-bar return of the top third of cases by forecast is above 0.
- Confirm: The slope's t is 2 or more and the top-third mean is above 0, with at least 200 cases on at least 100 days.
- Reject: The slope's t is -2 or less, with at least 200 cases on at least 100 days.
- Inconclusive: The result is inconclusive in three situations: - The slope's t lies between -2 and 2. - The t is 2 or more but the top-third mean is at or below 0. - There are fewer than 200 cases with forecast > 0, or they fall on fewer than 100 days.
