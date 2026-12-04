---
idea: 105-01_fresh-low-agitated-rebound
brief: 105_falling-agitated-fresh-low-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: bb4aa76eb5fd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market, with the coin's lowest low of the past 30 days set some days ago -> kept: the regime line confines the book; the days since the 30-day low are measured directly.
- Comparison: fewer days since the low against more days since it -> kept: the forecast grows as the low gets fresher.
- Outcome: the coin rises over the next 5 days, more the fresher the low -> kept: long only, held 5 bars.
- Verdict transfer: yes: the forecast is the low's freshness itself, inside the idea's regime, held for its 5-day horizon.
Forecast: The forecast uses one indicator, `BarsSinceLowComponent` (`period` 30, `max_bars` 30, `source` "low"). Its value is 30 minus the bars since the lowest low of the last 30 days. It reads 30 on the day of a fresh low, falls by one each day after, and reads 1 when the low is 29 days old. It is standardised against its own past 60 values (`min_periods` 20), so a low of usual age gives about +10 and a fresh low gives up to +20. The forecast is always zero or above, so the book is long only. It is larger the fresher the low and near zero when the low is old. Outside the falling agitated regime the book is flat (the regime is added by code).
Config: 105-01_fresh-low-agitated-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope t of the coin's 5-bar forward return on the forecast. The return is taken minus the coin's mean 5-bar return over all windows (holding the coin). It is read on the non-overlapping 5-bar grid of each window, using only bars in the regime with a forecast above 0. The cases of one day are pooled.
- Supporting check: On the same cases, the mean excess 5-bar return of the top third of forecasts minus that of the bottom third must be above 0.
- Confirm: The slope t is 2 or more and the top-minus-bottom-third difference is above 0.
- Reject: The slope t is -2 or less, meaning rises grow as the low ages.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with the top-minus-bottom check at or below 0. The test is also inconclusive with fewer than 60 grid cases, or with cases on fewer than 30 distinct days.
